"""La actividad diaria por región con Spark, en modo local (Parte III, Módulo 2, lección 11).

La misma consulta que medida_duckdb.py. Mide el arranque de la sesión, el tiempo de la consulta y la
memoria máxima de la máquina virtual de Java y de Python. Dentro del contenedor de Spark (lección 05),
desde la carpeta de la lección 05:

    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/11-cuando-no-usar-spark/medida_spark.py
    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/11-cuando-no-usar-spark/medida_spark.py --formato parquet

Cada formato en una ejecución aparte, para que la memoria máxima sea solo la de esa lectura.
"""

import argparse
import resource
import time
from pathlib import Path

from actividad import DAILY_ACTIVITY_SQL, fingerprint, machine
from pyspark.sql import DataFrame, SparkSession

from comun.eventos_spark import read_events
from comun.formato import es
from comun.partidas import EVENTS_DIR


def daily_activity(spark: SparkSession, events: DataFrame) -> list[tuple]:
    events.createOrReplaceTempView("eventos")
    return [tuple(row) for row in spark.sql(DAILY_ACTIVITY_SQL).collect()]


def jvm_peak_memory_mb() -> float:
    """La memoria máxima de la máquina virtual de Java de Spark (VmHWM en /proc), en MB. Solo en Linux."""
    for status in Path("/proc").glob("[0-9]*/status"):
        try:
            cmdline = (status.parent / "cmdline").read_bytes()
            if b"java" in cmdline and b"org.apache.spark" in cmdline:
                for line in status.read_text().splitlines():
                    if line.startswith("VmHWM:"):
                        return int(line.split()[1]) / 1024
        except OSError:
            continue
    return 0.0


def main() -> None:
    parser = argparse.ArgumentParser(description="La actividad diaria por región con Spark.")
    parser.add_argument("--formato", choices=["json", "parquet"], default="json")
    args = parser.parse_args()

    start = time.perf_counter()
    spark = SparkSession.builder.appName("medida-spark").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    print(f"Spark {spark.version}, {spark.sparkContext.master}; {machine()}")
    print(f"Arranque de la sesión: {es(time.perf_counter() - start, 1)} s")

    events = read_events(spark) if args.formato == "json" else spark.read.parquet(str(EVENTS_DIR))
    start = time.perf_counter()
    rows = daily_activity(spark, events)
    seconds = time.perf_counter() - start
    python_mb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    print(f"{args.formato}: {es(seconds, 1)} s, memoria máxima: Java {es(jvm_peak_memory_mb())} MB y Python {es(python_mb)} MB")
    print(fingerprint(rows))
    spark.stop()


if __name__ == "__main__":
    main()
