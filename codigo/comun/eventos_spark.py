"""Leer y limpiar con Spark los registros de partidas de El Bestiario (Parte III, Módulo 2).

Lo usan los programas de las lecciones 06 a 08 y 11, dentro del contenedor de Spark. Necesita PySpark,
que no está en el proyecto de uv: no lo importes desde allí.
"""

from datetime import date
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from comun.partidas import CATALOG_PATH, EVENT_SCHEMA, EVENTS_DIR, LOGS_DIR


def read_events(
    spark: SparkSession, logs_dir: Path = LOGS_DIR, start: date | None = None, end: date | None = None
) -> DataFrame:
    """Lee los registros: una fila por línea, con la columna `fecha` que sale del nombre de cada carpeta.

    Se lee la carpeta entera y se filtra por `fecha`: Spark solo abre las carpetas de las fechas que
    pasan el filtro (poda de particiones). Con un comodín en la ruta, en cambio, Spark se queja de las
    carpetas que no existen.
    """
    events = spark.read.schema(EVENT_SCHEMA).json(str(logs_dir))
    if start:
        events = events.where(F.col("fecha") >= F.lit(start))
    if end:
        events = events.where(F.col("fecha") <= F.lit(end))
    return events


def clean_events(events: DataFrame) -> DataFrame:
    """Quita las líneas cortadas (les falta el tipo o la hora) y las repetidas (mismo `evento_id`)."""
    return events.dropna(subset=["evento_id", "tipo_evento", "ts"]).dropDuplicates(["evento_id"])


def with_month(events: DataFrame) -> DataFrame:
    """Añade la columna `mes` ("2024-07"), por la que se guardan los eventos limpios en Parquet."""
    return events.withColumn("mes", F.date_format("fecha", "yyyy-MM"))


def read_clean_events(
    spark: SparkSession, events_dir: Path = EVENTS_DIR, start: date | None = None, end: date | None = None
) -> DataFrame:
    """Lee los eventos limpios que la lección 06 guardó en Parquet, una carpeta por mes.

    Es mucho más rápido que leer los JSON comprimidos: Parquet guarda los tipos y se lee por columnas.
    El filtro por `mes` deja fuera las carpetas de los meses que no hacen falta; el de `fecha`, los
    días sobrantes dentro de cada mes.
    """
    if not events_dir.exists():
        raise FileNotFoundError(
            f"No existe {events_dir}. Ejecuta antes el programa de la lección 06, que escribe los eventos en Parquet."
        )
    events = spark.read.parquet(str(events_dir))
    if start:
        events = events.where((F.col("mes") >= start.strftime("%Y-%m")) & (F.col("fecha") >= F.lit(start)))
    if end:
        events = events.where((F.col("mes") <= end.strftime("%Y-%m")) & (F.col("fecha") <= F.lit(end)))
    return events


def read_catalog(spark: SparkSession, path: Path = CATALOG_PATH) -> DataFrame:
    """El catálogo de criaturas, del Módulo 1: 22 filas."""
    return spark.read.parquet(str(path))
