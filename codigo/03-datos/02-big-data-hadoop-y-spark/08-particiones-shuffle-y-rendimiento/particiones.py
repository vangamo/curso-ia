"""Particiones, shuffle y rendimiento con los registros de partidas (Parte III, Módulo 2, lección 08).

Seis experimentos, cada uno con su salida: cuántas particiones hay, qué operaciones provocan un
shuffle, el join por difusión, la caché, el sesgo de datos y los ficheros pequeños. Lee los eventos
limpios en Parquet que escribe la lección 06: ejecútala antes.

Dentro del contenedor de Spark (lección 05), desde la carpeta de la lección 05:

    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/08-particiones-shuffle-y-rendimiento/particiones.py

En el clúster opcional (docker compose --profile cluster up -d), con dos ejecutores:

    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/08-particiones-shuffle-y-rendimiento/particiones.py \\
        --master spark://spark-master:7077
"""

import argparse
import io
import shutil
import tempfile
import time
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from comun.eventos_spark import read_catalog, read_clean_events
from comun.formato import es


def plan(df: DataFrame) -> str:
    """El plan físico, como texto: lo que imprime explain()."""
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        df.explain()
    return buffer.getvalue()


def has_shuffle(df: DataFrame) -> bool:
    """Si el plan mueve datos entre particiones. En el plan, cada shuffle es un paso Exchange."""
    return "Exchange" in plan(df)


def join_strategy(df: DataFrame) -> str:
    """Cómo hace Spark el join: por difusión (BroadcastHashJoin) o mezclando los dos lados (SortMergeJoin)."""
    text = plan(df)
    for strategy in ("BroadcastHashJoin", "SortMergeJoin", "ShuffledHashJoin", "BroadcastNestedLoopJoin"):
        if strategy in text:
            return strategy
    return "desconocida"


def rows_per_partition(df: DataFrame) -> list[int]:
    """Cuántas filas tiene cada partición, de la primera a la última (también las vacías)."""
    counts = dict(df.groupBy(F.spark_partition_id().alias("p")).count().collect())
    return [counts.get(p, 0) for p in range(df.rdd.getNumPartitions())]


def creature_encounters(events: DataFrame, catalog: DataFrame) -> DataFrame:
    """Encuentros por criatura, con su nombre del catálogo: un join de una tabla grande con una pequeña."""
    return (
        events.where(F.col("tipo_evento") == "encuentro")
        .join(catalog.select(F.col("id").alias("criatura_id"), "nombre"), "criatura_id")
        .groupBy("nombre")
        .count()
    )


def parquet_files(folder: Path) -> list[Path]:
    """Los ficheros de datos de una carpeta de Parquet (sin los de control, como _SUCCESS o los .crc)."""
    return [p for p in folder.rglob("*.parquet") if not p.name.startswith(".")]


def seconds(action) -> float:
    start = time.perf_counter()
    action()
    return time.perf_counter() - start


def main() -> None:
    parser = argparse.ArgumentParser(description="Particiones, shuffle y rendimiento.")
    parser.add_argument("--master", help="por ejemplo spark://spark-master:7077; si no, el modo local")
    parser.add_argument("--desde", type=date.fromisoformat, default=date(2024, 7, 1))
    parser.add_argument("--hasta", type=date.fromisoformat, default=date(2024, 7, 31))
    args = parser.parse_args()

    builder = SparkSession.builder.appName("particiones")
    if args.master:
        builder = builder.master(args.master)
    spark = builder.getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    print(f"Maestro: {spark.sparkContext.master}, paralelismo por defecto: {spark.sparkContext.defaultParallelism}")

    events = read_clean_events(spark, start=args.desde, end=args.hasta)
    catalog = read_catalog(spark)

    print("\n1. Particiones")
    print(f"  Al leer el Parquet: {events.rdd.getNumPartitions()} particiones")
    by_region = events.groupBy("region").count()
    print(f"  Después de agrupar: spark.sql.shuffle.partitions = {spark.conf.get('spark.sql.shuffle.partitions')}")

    print("\n2. ¿Qué provoca un shuffle?")
    narrow = events.where(F.col("tipo_evento") == "encuentro").select("region", "criatura_id")
    print(f"  where + select: {'sí' if has_shuffle(narrow) else 'no'}")
    print(f"  groupBy:        {'sí' if has_shuffle(by_region) else 'no'}")
    print(f"  orderBy:        {'sí' if has_shuffle(narrow.orderBy('criatura_id')) else 'no'}")

    print("\n3. El join por difusión (cada consulta, dos veces: la primera calienta la máquina virtual de Java)")
    joined = creature_encounters(events, catalog)
    print(f"  Con el catálogo pequeño: {join_strategy(joined)}, "
          f"{es(seconds(joined.collect), 1)} s y {es(seconds(joined.collect), 1)} s")
    spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")  # prohíbe la difusión
    joined = creature_encounters(events, catalog)
    print(f"  Sin difusión:            {join_strategy(joined)}, "
          f"{es(seconds(joined.collect), 1)} s y {es(seconds(joined.collect), 1)} s")
    spark.conf.unset("spark.sql.autoBroadcastJoinThreshold")

    print("\n4. La caché")
    encounters = events.where(F.col("tipo_evento") == "encuentro")
    print(f"  Sin caché, dos recuentos: {es(seconds(encounters.count), 1)} s y {es(seconds(encounters.count), 1)} s")
    encounters.cache()
    print(f"  Con caché, dos recuentos: {es(seconds(encounters.count), 1)} s (la llena) y "
          f"{es(seconds(encounters.count), 1)} s (la usa)")
    encounters.unpersist()

    print("\n5. El sesgo: repartir por una columna con pocos valores")
    skewed = events.repartition(8, "tipo_evento")
    counts = rows_per_partition(skewed)
    print(f"  Filas por partición: {counts}")
    print(f"  La mayor tiene el {es(100 * max(counts) / sum(counts))} % de las filas; {counts.count(0)} están vacías")

    print("\n6. Ficheros pequeños: los mismos eventos, escritos de dos formas")
    if not spark.sparkContext.master.startswith("local"):
        print("  Solo en modo local: en el clúster, cada ejecutor escribiría en el disco de su contenedor.")
        spark.stop()
        return
    work_dir = Path(tempfile.mkdtemp(prefix="ficheros-"))  # en el disco del contenedor, no en el repositorio
    try:
        # Tras un shuffle, cada partición tiene eventos de todos los días: si se escribe una carpeta por
        # día, cada partición deja un fichero en cada carpeta. Una carpeta por mes, con los eventos del
        # mes juntos en una partición, deja un solo fichero.
        for label, data, folder in (("por día, 64 particiones", events.repartition(64), "fecha"),
                                    ("por mes, 1 partición", events.repartition("mes"), "mes")):
            out = work_dir / label.replace(" ", "-").replace(",", "")
            data.write.partitionBy(folder).parquet(str(out))
            files = parquet_files(out)
            size = sum(p.stat().st_size for p in files) / len(files) / 1024
            reread = spark.read.parquet(str(out)).groupBy("region").count()
            print(f"  {label:22} {len(files):>5} {'fichero ' if len(files) == 1 else 'ficheros'} de {es(size):>5} KB; leerlos y agrupar: "
                  f"{es(seconds(reread.collect), 1)} s")
    finally:
        shutil.rmtree(work_dir)

    spark.stop()


if __name__ == "__main__":
    main()
