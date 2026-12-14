"""Alertas de equilibrio con Spark Structured Streaming (Parte III, Módulo 3, práctica 12).

Lee el topic "partidas" y, para cada criatura y cada hora de juego, cuenta sus encuentros y las
victorias de los grupos. Compara esa tasa de victorias con la habitual de la criatura, que sale del
historial de grupos del Módulo 2 (historial_grupos.parquet). Si los grupos pierden contra ella mucho
más de lo que explica el azar, escribe una alerta en el topic "alertas".

"Mucho más de lo que explica el azar" se mide con la puntuación z: cuántas desviaciones típicas se
aleja el número de victorias de lo esperado con la tasa habitual. Salta con z <= -4 y al menos 30
encuentros en la hora. Solo se alerta cuando los grupos pierden más de lo normal: la tasa habitual
resume dos años y medio de partidas, y los grupos mejoran con el tiempo, así que ganar algo más de lo
habitual es lo esperable y no dice nada de la criatura.

Dentro del contenedor de Spark (lección 04), desde la carpeta de la 04, después de preparar.py:

    docker compose exec spark python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/alertas.py

Se para solo cuando lleva un rato sin recibir eventos (--parar-tras).
"""

import argparse
import os
import time

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from comun.flujo import LATE_MARGIN_MIN, STREAM_DIR, TOPIC
from comun.formato import es
from comun.partidas import EVENT_SCHEMA, REPO_DIR

BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "kafka:19092")
ALERTS_TOPIC = "alertas"
HISTORY_PATH = REPO_DIR / "proyectos" / "el-bestiario" / "datos" / "historial_grupos.parquet"
CHECKPOINT = STREAM_DIR / "puntos-de-control" / "alertas"
ALERT_Z = -4.0
MIN_ENCOUNTERS = 30


def usual_rates(spark: SparkSession, path=HISTORY_PATH) -> DataFrame:
    """La tasa de victorias habitual de cada criatura, de todo el historial de grupos."""
    return (
        spark.read.parquet(str(path))
        .groupBy("criatura_id")
        .agg((F.sum("victorias") / F.sum("encuentros")).alias("tasa_habitual"))
    )


def read_events(spark: SparkSession, topic: str = TOPIC) -> DataFrame:
    return (
        spark.readStream.format("kafka")
        .option("kafka.bootstrap.servers", BOOTSTRAP)
        .option("subscribe", topic)
        .option("startingOffsets", "earliest")
        .load()
        .select(F.from_json(F.col("value").cast("string"), EVENT_SCHEMA).alias("evento"))
        .select("evento.*")
    )


def balance_alerts(events: DataFrame, rates: DataFrame, margin_min: float = LATE_MARGIN_MIN) -> DataFrame:
    """Las alertas: criaturas y horas en que los grupos pierden mucho más de lo habitual."""
    encounter = F.col("tipo_evento") == "encuentro"
    hourly = (
        events.withWatermark("ts", f"{int(margin_min)} minutes")
        .dropDuplicatesWithinWatermark(["evento_id"])
        # Sin filtrar antes de agrupar: la marca de agua tiene que ver todos los eventos (lección 09)
        .groupBy(F.window("ts", "1 hour"), "criatura_id")
        .agg(
            F.sum(F.when(encounter, 1).otherwise(0)).alias("encuentros"),
            F.sum(F.when(encounter & (F.col("resultado") == "victoria"), 1).otherwise(0)).alias("victorias"),
        )
        .where(F.col("encuentros") >= MIN_ENCOUNTERS)
    )
    n, p = F.col("encuentros"), F.col("tasa_habitual")
    return (
        hourly.join(F.broadcast(rates), "criatura_id")
        .withColumn("z", (F.col("victorias") - n * p) / F.sqrt(n * p * (1 - p)))
        .where(F.col("z") <= ALERT_Z)
        .select(
            "criatura_id",
            F.date_format("window.start", "HH:mm").alias("hora"),
            "encuentros",
            "victorias",
            F.round(F.col("victorias") / n, 3).alias("tasa"),
            F.round(p, 3).alias("tasa_habitual"),
            F.round("z", 2).alias("z"),
        )
    )


def to_kafka(alerts: DataFrame) -> DataFrame:
    """Cada alerta como un mensaje: la clave es la criatura y el valor, la alerta en JSON."""
    return alerts.select(
        F.col("criatura_id").alias("key"), F.to_json(F.struct(*alerts.columns)).alias("value")
    )


def publish(batch: DataFrame, batch_id: int) -> None:
    """Lo que se hace con las alertas de cada lote: escribirlas en el topic y mostrarlas."""
    rows = batch.collect()
    if not rows:
        return
    (
        to_kafka(batch).write.format("kafka")
        .option("kafka.bootstrap.servers", BOOTSTRAP)
        .option("topic", ALERTS_TOPIC)
        .save()
    )
    for r in sorted(rows, key=lambda r: (r["hora"], r["criatura_id"])):
        print(
            f"ALERTA {r['criatura_id']}, de {r['hora']} a {int(r['hora'][:2]) + 1:02d}:00: "
            f"{es(r['victorias'])} victorias de {es(r['encuentros'])} ({es(100 * r['tasa'], 0)} %), "
            f"la habitual es {es(100 * r['tasa_habitual'], 0)} %; z = {es(r['z'], 2)}",
            flush=True,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Alertas de equilibrio de las criaturas, en flujo.")
    parser.add_argument("--parar-tras", type=float, default=60, help="segundos sin eventos para pararse")
    args = parser.parse_args()

    spark = SparkSession.builder.appName("alertas-12").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    alerts = balance_alerts(read_events(spark), usual_rates(spark))
    query = (
        alerts.writeStream.outputMode("append")
        .foreachBatch(publish)  # a mano: al topic de alertas y a la consola
        .option("checkpointLocation", str(CHECKPOINT))
        .trigger(processingTime="5 seconds")
        .start()
    )
    print(f"Esperando eventos. Se para tras {args.parar_tras:.0f} s sin recibir ninguno.", flush=True)
    idle_since, last_batch = time.monotonic(), -1
    while query.isActive:
        time.sleep(1)
        for progress in query.recentProgress:
            if progress["batchId"] > last_batch:
                last_batch = progress["batchId"]
                if progress["numInputRows"] > 0:
                    idle_since = time.monotonic()
        if query.status["isTriggerActive"]:
            continue  # un lote en marcha: no cuenta como espera
        if time.monotonic() - idle_since > args.parar_tras:
            break
    query.stop()
    print(f"Hecho: {last_batch + 1} lotes.", flush=True)
    spark.stop()


if __name__ == "__main__":
    main()
