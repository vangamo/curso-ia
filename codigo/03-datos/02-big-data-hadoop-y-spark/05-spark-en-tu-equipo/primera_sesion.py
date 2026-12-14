"""Primera sesión de Spark: comprueba la instalación y cuenta los eventos de un día (Parte III, Módulo 2, lección 05).

Se ejecuta dentro del contenedor de Spark. Desde la carpeta de la lección 05, con el contenedor
encendido (docker compose up -d):

    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/primera_sesion.py

Con --esperar, la sesión queda abierta hasta que pulses Intro, para mirar la interfaz web en
http://localhost:4040.
"""

import argparse
import sys
import time
from datetime import date
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from comun.formato import es
from comun.partidas import EVENT_SCHEMA, LOGS_DIR


def day_path(logs_dir: Path, day: date) -> Path:
    return logs_dir / f"fecha={day.isoformat()}" / "eventos.jsonl.gz"


def events_by_type(spark: SparkSession, path: Path) -> DataFrame:
    """Cuántos eventos hay de cada tipo en un fichero de registros."""
    events = spark.read.schema(EVENT_SCHEMA).json(str(path))
    return events.groupBy("tipo_evento").count().orderBy("tipo_evento")


def main() -> None:
    parser = argparse.ArgumentParser(description="Primera sesión de Spark.")
    parser.add_argument("--dia", type=date.fromisoformat, default=date(2024, 7, 13))
    parser.add_argument("--esperar", action="store_true", help="no cerrar la sesión hasta pulsar Intro")
    args = parser.parse_args()

    start = time.perf_counter()
    spark = SparkSession.builder.appName("primera-sesion").getOrCreate()
    print(f"Sesión creada en {es(time.perf_counter() - start, 1)} s")
    print(f"Spark {spark.version}, Python {sys.version.split()[0]}")
    print(f"Maestro: {spark.sparkContext.master}, {spark.sparkContext.defaultParallelism} hilos")

    # Una operación sin datos: la suma de los números del 0 al 999
    print("Suma de 0 a 999:", spark.range(1000).agg(F.sum("id")).first()[0])

    start = time.perf_counter()
    counts = events_by_type(spark, day_path(LOGS_DIR, args.dia))
    print(f"Eventos del {args.dia}:")
    counts.show()
    print(f"Leído y contado en {es(time.perf_counter() - start, 1)} s")

    if args.esperar:
        print("Interfaz web: http://localhost:4040. Pulsa Intro para terminar.")
        input()
    spark.stop()


if __name__ == "__main__":
    main()
