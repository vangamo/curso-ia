"""Las funciones de la práctica 12 (Parte III, Módulo 2): procesar los registros de partidas con Spark.

Las usan los dos caminos de la práctica, sin cambiar nada:

- el camino A (camino_a.py), en el contenedor de Spark del equipo;
- el camino B (camino_b_databricks.py), en un cuaderno de Databricks.

Por eso las rutas son texto y no Path: en Databricks son rutas de un volume, como
"/Volumes/workspace/bestiario/datos/registros".
"""

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from comun.partidas import EVENT_SCHEMA

RESULTS = ("victoria", "derrota", "huida")


def read_raw(spark: SparkSession, logs_dir: str) -> DataFrame:
    """Los registros en bruto: una fila por línea, con la columna `fecha` de cada carpeta."""
    return spark.read.schema(EVENT_SCHEMA).json(logs_dir)


def clean(raw: DataFrame) -> tuple[DataFrame, dict[str, int]]:
    """Descarta las líneas cortadas y los eventos repetidos, y dice cuántos de cada.

    Una línea cortada no es JSON válido: Spark la lee como una fila con todos los campos nulos.
    """
    lines = raw.count()
    valid = raw.dropna(subset=["evento_id", "tipo_evento", "ts"])
    valid_count = valid.count()
    events = valid.dropDuplicates(["evento_id"])
    events_count = events.count()
    report = {
        "lineas": lines,
        "cortadas": lines - valid_count,
        "repetidas": valid_count - events_count,
        "eventos": events_count,
    }
    return events, report


def write_events(events: DataFrame, out_dir: str) -> None:
    """Guarda los eventos limpios en Parquet, una carpeta por mes ("mes=2024-07") y un fichero por carpeta.

    Por mes y no por día: un día de eventos pesa unos 240 KB en Parquet, y miles de ficheros pequeños
    son lentos de escribir y de leer (lección 08).
    """
    events = events.withColumn("mes", F.date_format("fecha", "yyyy-MM"))
    events.repartition("mes").write.mode("overwrite").partitionBy("mes").parquet(out_dir)


def _result_counts() -> list:
    """Una columna por resultado: victorias, derrotas y huidas."""
    return [F.sum((F.col("resultado") == result).cast("int")).alias(f"{result}s") for result in RESULTS]


def daily_activity(events: DataFrame) -> DataFrame:
    """Una fila por fecha y región: partidas, grupos activos, encuentros y cómo acabaron."""
    return (
        events.groupBy("fecha", "region")
        .agg(
            F.sum((F.col("tipo_evento") == "inicio_partida").cast("int")).alias("partidas"),
            F.countDistinct("grupo_id").alias("grupos_activos"),
            F.sum((F.col("tipo_evento") == "encuentro").cast("int")).alias("encuentros"),
            *_result_counts(),
        )
        .orderBy("fecha", "region")
    )


def group_history(events: DataFrame) -> DataFrame:
    """Una fila por grupo y criatura con la que se ha encontrado: cuántas veces, cómo acabó y cuándo fue la última."""
    return (
        events.where(F.col("tipo_evento") == "encuentro")
        .groupBy("grupo_id", "criatura_id")
        .agg(F.count("*").alias("encuentros"), *_result_counts(), F.max("fecha").alias("ultima_fecha"))
        .orderBy("grupo_id", "criatura_id")
    )


def reference_totals(report: dict[str, int], activity: DataFrame, history: DataFrame) -> dict:
    """Los totales que identifican el resultado, para comparar los dos caminos sin comparar ficheros."""
    by_region = {row["region"]: row["partidas"] for row in activity.groupBy("region").agg(F.sum("partidas").alias("partidas")).collect()}
    by_year = {
        str(row["anio"]): row["partidas"]
        for row in activity.groupBy(F.year("fecha").alias("anio")).agg(F.sum("partidas").alias("partidas")).collect()
    }
    top = (
        history.groupBy("criatura_id").agg(F.sum("encuentros").alias("encuentros"))
        .orderBy(F.desc("encuentros"), "criatura_id").limit(5).collect()
    )
    return {
        **report,
        "partidas_por_region": dict(sorted(by_region.items())),
        "partidas_por_anio": dict(sorted(by_year.items())),
        "criaturas_mas_vistas": {row["criatura_id"]: row["encuentros"] for row in top},
    }


def differences(totals: dict, reference: dict | None, scale: str) -> list[str]:
    """Las diferencias entre los totales y la referencia de esa escala; una lista vacía si todo coincide."""
    if reference is None:
        return [f"La referencia no tiene la escala {scale}"]
    return [f"{key}: esperado {reference.get(key)}, obtenido {totals.get(key)}"
            for key in sorted(set(reference) | set(totals)) if reference.get(key) != totals.get(key)]
