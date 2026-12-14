"""DataFrames con PySpark sobre los registros de partidas (Parte III, Módulo 2, lección 06).

Lee un mes de registros, los limpia y los guarda en Parquet, en una carpeta por mes. Después lee ese
Parquet, calcula cómo le va a cada criatura, lo une con el catálogo y compara una función de Python
(UDF) con la misma operación escrita con las funciones de Spark.

Dentro del contenedor de Spark (lección 05), desde la carpeta de la lección 05:

    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/06-dataframes-con-pyspark/dataframes.py

Para convertir a Parquet todos los registros (lo usa la lección 11), indica el periodo entero:

    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/06-dataframes-con-pyspark/dataframes.py \\
        --desde 2024-01-01 --hasta 2026-12-31
"""

import argparse
import time
from datetime import date
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import IntegerType

from comun.eventos_spark import clean_events, read_catalog, read_clean_events, read_events, with_month
from comun.formato import es
from comun.partidas import EVENTS_DIR


def encounters(events: DataFrame) -> DataFrame:
    """Los encuentros, con dos columnas calculadas: si el grupo ganó y la diferencia de daño."""
    return (
        events.where(F.col("tipo_evento") == "encuentro")
        .select("fecha", "ts", "grupo_id", "region", "criatura_id", "resultado", "dano_infligido", "dano_recibido")
        .withColumn("victoria", F.col("resultado") == "victoria")
        .withColumn("balance_dano", F.col("dano_infligido") - F.col("dano_recibido"))
    )


def creature_stats(encounters: DataFrame, catalog: DataFrame) -> DataFrame:
    """Cuántos encuentros tiene cada criatura y qué parte ganan los grupos, con su nombre y su nivel."""
    stats = encounters.groupBy("criatura_id").agg(
        F.count("*").alias("encuentros"),
        F.round(F.avg(F.col("victoria").cast("int")), 3).alias("tasa_victoria"),
        F.round(F.avg("balance_dano"), 1).alias("balance_medio"),
    )
    return (
        stats.join(catalog.select(F.col("id").alias("criatura_id"), "nombre", "nivel_desafio"), "criatura_id")
        .select("nombre", "nivel_desafio", "encuentros", "tasa_victoria", "balance_medio")
        .orderBy(F.desc("tasa_victoria"), "nombre")
    )


def write_parquet(events: DataFrame, out_dir: Path) -> None:
    """Guarda los eventos en Parquet, una carpeta por mes. Solo sustituye los meses que escribe.

    Una carpeta por mes, y no por día: un día de eventos pesa unos 240 KB en Parquet, y miles de
    ficheros tan pequeños son lentos de escribir y de leer. Antes de escribir, junta en una misma
    partición los eventos de cada mes; si no, cada partición escribiría un fichero en cada carpeta.
    """
    with_month(events).repartition("mes").write.mode("overwrite").partitionBy("mes").parquet(str(out_dir))


@F.udf(returnType=IntegerType())
def balance_udf(dealt, received):
    """La diferencia de daño con una función de Python: cada fila viaja de Java a Python y vuelve.

    Sin anotaciones de tipo: con ellas, PySpark intentaría tratarla como una UDF de pandas.
    """
    if dealt is None or received is None:
        return None
    return dealt - received


def timed(label: str, action) -> float:
    start = time.perf_counter()
    action()
    seconds = time.perf_counter() - start
    print(f"  {label}: {es(seconds, 1)} s")
    return seconds


def main() -> None:
    parser = argparse.ArgumentParser(description="DataFrames con PySpark sobre los registros de partidas.")
    parser.add_argument("--desde", type=date.fromisoformat, default=date(2024, 7, 1))
    parser.add_argument("--hasta", type=date.fromisoformat, default=date(2024, 7, 31))
    args = parser.parse_args()

    spark = (
        SparkSession.builder.appName("dataframes")
        # Al escribir con partitionBy, sustituir solo las carpetas de los meses escritos, no todas
        .config("spark.sql.sources.partitionOverwriteMode", "dynamic")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")

    events = read_events(spark, start=args.desde, end=args.hasta)
    print("Esquema:")
    events.printSchema()

    raw_count = events.count()
    start = time.perf_counter()
    write_parquet(clean_events(events), EVENTS_DIR)
    files = len(list(EVENTS_DIR.glob("mes=*/*.parquet")))
    print(f"Limpios y escritos en Parquet en {es(time.perf_counter() - start, 1)} s: {files} "
          f"{'fichero' if files == 1 else 'ficheros'} en {EVENTS_DIR}")

    # A partir de aquí, se lee el Parquet: es más rápido que volver a leer y limpiar los JSON, y no
    # hace falta guardar los eventos limpios en la caché, que con tres años no cabrían en la memoria
    clean = read_clean_events(spark, start=args.desde, end=args.hasta)
    clean_count = clean.count()
    print(f"Del {args.desde} al {args.hasta}: {es(raw_count)} líneas, {es(clean_count)} eventos "
          f"limpios ({es(raw_count - clean_count)} cortadas o repetidas)")

    print("Cómo le va a cada criatura:")
    creature_stats(encounters(clean), read_catalog(spark)).show(22, truncate=False)

    print("La misma columna, con las funciones de Spark y con una UDF de Python (suma de 'balance_dano'):")
    data = encounters(clean)
    timed("funciones de Spark", lambda: data.agg(F.sum("balance_dano")).collect())
    timed("UDF de Python", lambda: data.agg(F.sum(balance_udf("dano_infligido", "dano_recibido"))).collect())

    spark.stop()


if __name__ == "__main__":
    main()
