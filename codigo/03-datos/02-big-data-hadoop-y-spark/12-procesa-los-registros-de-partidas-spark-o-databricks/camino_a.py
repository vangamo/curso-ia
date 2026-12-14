"""Práctica 12, camino A: procesa los registros de partidas con Spark en tu equipo (Parte III, Módulo 2).

1. Lee los registros que generaste en la lección 05.
2. Los limpia y dice cuántas líneas cortadas y eventos repetidos había.
3. Guarda los eventos limpios en Parquet, una carpeta por mes.
4. Calcula la actividad diaria por región y el historial de cada grupo con cada criatura.
5. Guarda esas dos tablas en proyectos/el-bestiario/datos/, en Parquet y en CSV. En Git solo se guarda
   el Parquet del historial: su CSV pesa unos 24 MB.
6. Compara los totales con la referencia (referencia.json): si coinciden, tu resultado es el esperado.

Dentro del contenedor de Spark (lección 05), desde la carpeta de la lección 05:

    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/camino_a.py

Si generaste los registros con otra escala, por ejemplo 0.1, indícala con --escala 0.1 para comparar
con la referencia de esa escala. Con --salida, las tablas y el Parquet se guardan en otra carpeta.
"""

import argparse
import json
import time
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from pyspark.sql import SparkSession
from registros import clean, daily_activity, differences, group_history, read_raw, reference_totals, write_events

from comun.formato import es
from comun.partidas import LOGS_DIR

DATA_DIR = LOGS_DIR.parent
REFERENCE_PATH = Path(__file__).with_name("referencia.json")


def save_table(table: pd.DataFrame, name: str, data_dir: Path) -> list[Path]:
    """Guarda una tabla en Parquet y en CSV. Con los mismos datos, los mismos bytes en cada ejecución."""
    parquet_path, csv_path = data_dir / f"{name}.parquet", data_dir / f"{name}.csv"
    # zstd comprime más que snappy, el valor por defecto: el historial pasa de 4,1 a 3 MB
    pq.write_table(pa.Table.from_pandas(table, preserve_index=False), parquet_path, compression="zstd")
    table.to_csv(csv_path, index=False, lineterminator="\n")
    return [parquet_path, csv_path]


def compare_with_reference(totals: dict, scale: str, reference_path: Path = REFERENCE_PATH) -> list[str]:
    """Las diferencias con la referencia de esa escala; una lista vacía si todo coincide."""
    reference = json.loads(reference_path.read_text(encoding="utf-8"))["escalas"].get(scale)
    return differences(totals, reference, scale)


def main() -> None:
    parser = argparse.ArgumentParser(description="Práctica 12, camino A: Spark en tu equipo.")
    parser.add_argument("--registros", type=Path, default=LOGS_DIR)
    parser.add_argument("--escala", default="1", help="la escala con la que generaste los registros")
    parser.add_argument("--salida", type=Path, default=DATA_DIR,
                        help="dónde guardar las tablas y, en su carpeta eventos, el Parquet")
    parser.add_argument("--escribir-referencia", action="store_true",
                        help="guarda los totales como referencia de esa escala (solo para el autor del curso)")
    args = parser.parse_args()

    spark = (
        SparkSession.builder.appName("practica-12")
        .config("spark.sql.execution.arrow.pyspark.enabled", "true")  # toPandas más rápido, con Arrow
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")
    start = time.perf_counter()

    events, report = clean(read_raw(spark, str(args.registros)))
    print(f"{es(report['lineas'])} líneas: {es(report['cortadas'])} cortadas, "
          f"{es(report['repetidas'])} repetidas, {es(report['eventos'])} eventos limpios")

    events_dir = args.salida / "eventos"  # con la salida por defecto, la carpeta de la lección 06
    write_events(events, str(events_dir))
    print(f"Eventos limpios en Parquet: {events_dir} ({es(time.perf_counter() - start)} s)")

    # Leer lo escrito es más rápido que recalcular la limpieza. Sin caché: con tres años de eventos, la
    # caché ocuparía la memoria que necesitan las agrupaciones (lección 08)
    clean_events = spark.read.parquet(str(events_dir))
    activity, history = daily_activity(clean_events), group_history(clean_events)
    for name, table in (("actividad_diaria", activity), ("historial_grupos", history)):
        paths = save_table(table.toPandas(), name, args.salida)
        sizes = ", ".join(f"{p.name} {es(p.stat().st_size / 1024 / 1024, 1)} MB" for p in paths)
        print(f"{name}: {sizes}")

    totals = reference_totals(report, activity, history)
    print(f"Hecho en {es(time.perf_counter() - start)} s")
    if args.escribir_referencia:
        reference = json.loads(REFERENCE_PATH.read_text(encoding="utf-8")) if REFERENCE_PATH.exists() else {"escalas": {}}
        reference["escalas"][args.escala] = totals
        REFERENCE_PATH.write_text(json.dumps(reference, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Referencia de la escala {args.escala} guardada en {REFERENCE_PATH.name}")
    else:
        differences = compare_with_reference(totals, args.escala)
        print("Coincide con la referencia." if not differences else "No coincide con la referencia:\n  " + "\n  ".join(differences))
    spark.stop()


if __name__ == "__main__":
    main()
