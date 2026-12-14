"""Las ventanas de la lección 07, con Spark Structured Streaming (Parte III, Módulo 3, lección 09).

Lee el topic "partidas" y cuenta las partidas que empiezan en cada hora de juego, en ventanas fijas de
una hora por tiempo de evento, con el mismo margen para eventos tardíos que el programa en Python de la
lección 07 (10 minutos). Con --deduplicar, quita además los eventos repetidos por su evento_id.

Dos maneras de ejecutarlo, dentro del contenedor de Spark (lección 04), desde la carpeta de la 04:

1. Mientras el productor envía el día (en otra terminal: uv run python -m comun.flujo --velocidad 720),
   escribe en la consola cada ventana que se cierra:

       docker compose exec spark python 03-datos/03-streaming-con-kafka/09-spark-structured-streaming/ventanas_spark.py

2. Con --hasta-el-final, lee todo lo que hay en el topic, guarda el resultado en Parquet, se para y lo
   compara con la verdad del día:

       docker compose exec spark python 03-datos/03-streaming-con-kafka/09-spark-structured-streaming/ventanas_spark.py --hasta-el-final

Spark guarda por dónde va en una carpeta de puntos de control. Si la borras, empieza de cero.
"""

import argparse
import os
import shutil
from collections import Counter
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from comun.flujo import LATE_MARGIN_MIN, STREAM_DIR, TOPIC, load_day, minute_of, schedule
from comun.formato import es
from comun.partidas import EVENT_SCHEMA

BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "kafka:19092")
CHECKPOINTS = STREAM_DIR / "puntos-de-control"


def read_stream(spark: SparkSession, topic: str = TOPIC) -> DataFrame:
    """Los eventos del topic, desde el principio, como un DataFrame que no termina."""
    return (
        spark.readStream.format("kafka")
        .option("kafka.bootstrap.servers", BOOTSTRAP)
        .option("subscribe", topic)
        .option("startingOffsets", "earliest")
        .load()
        # Cada mensaje es un evento en JSON: lo leemos con el esquema de los registros de partidas
        .select(F.from_json(F.col("value").cast("string"), EVENT_SCHEMA).alias("evento"))
        .select("evento.*")
    )


def games_per_hour(events: DataFrame, margin_min: float = LATE_MARGIN_MIN, deduplicate: bool = False) -> DataFrame:
    """Partidas que empiezan en cada hora, por tiempo de evento.

    La marca de agua le dice a Spark cuánto esperar a los eventos tardíos: la hora más alta vista menos
    el margen. Una ventana se escribe cuando la marca de agua pasa su final, y lo que llegue después para
    ella se descarta.
    """
    events = events.withWatermark("ts", f"{int(margin_min)} minutes")
    if deduplicate:
        # Recuerda cada evento_id solo mientras la marca de agua no lo deje atrás: memoria acotada
        events = events.dropDuplicatesWithinWatermark(["evento_id"])
    # Contamos los inicios de partida con una suma condicional, sin filtrar antes: Spark movería el filtro
    # por delante de la marca de agua, que entonces solo vería los inicios de partida (el último, a las
    # 20:59) y no todos los eventos (el último, a las 23:29). La ventana de las 20:00 no se cerraría.
    return (
        events.groupBy(F.window("ts", "1 hour"))
        .agg(F.sum(F.when(F.col("tipo_evento") == "inicio_partida", 1).otherwise(0)).alias("partidas"))
        .where(F.col("partidas") > 0)
        .select(F.date_format("window.start", "HH:mm").alias("hora"), "partidas")
    )


def run_to_the_end(windows: DataFrame, output: Path, checkpoint: Path) -> dict:
    """Procesa todo lo que hay en el topic, escribe las ventanas cerradas en Parquet y se para."""
    query = (
        windows.writeStream.outputMode("append")
        .format("parquet")
        .option("path", str(output))
        .option("checkpointLocation", str(checkpoint))
        .trigger(availableNow=True)
        .start()
    )
    query.awaitTermination()
    return query.lastProgress or {}


def main() -> None:
    parser = argparse.ArgumentParser(description="Partidas por hora con Spark Structured Streaming.")
    parser.add_argument("--deduplicar", action="store_true", help="quita los eventos repetidos")
    parser.add_argument("--hasta-el-final", action="store_true", help="lee todo el topic, guarda en Parquet y se para")
    args = parser.parse_args()

    spark = SparkSession.builder.appName("ventanas-09").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    windows = games_per_hour(read_stream(spark), deduplicate=args.deduplicar)
    name = "ventanas-deduplicadas" if args.deduplicar else "ventanas"

    if not args.hasta_el_final:
        print("Esperando eventos. Cada ventana aparece cuando la marca de agua pasa su final (Ctrl+C para parar).", flush=True)
        query = (
            windows.writeStream.outputMode("append")
            .format("console")
            .option("truncate", False)
            .option("checkpointLocation", str(CHECKPOINTS / f"{name}-consola"))
            .trigger(processingTime="5 seconds")
            .start()
        )
        query.awaitTermination()
        return

    # Empezamos de cero cada vez: sin puntos de control ni resultados anteriores
    output, checkpoint = STREAM_DIR / f"{name}-spark", CHECKPOINTS / name
    for folder in (output, checkpoint):
        shutil.rmtree(folder, ignore_errors=True)
    progress = run_to_the_end(windows, output, checkpoint)
    result = {row["hora"]: row["partidas"] for row in spark.read.parquet(str(output)).collect()}

    events = load_day()
    truth = Counter(f"{minute_of(e) // 60:02d}:00" for e in events if e["tipo_evento"] == "inicio_partida")
    with_repeats = Counter(
        f"{minute_of(d.event) // 60:02d}:00" for d in schedule(events) if d.event["tipo_evento"] == "inicio_partida"
    )
    print(f"Partidas que empiezan en cada hora ({'sin' if args.deduplicar else 'con'} repetidos):")
    print("  hora   Spark   verdad   con repetidos")
    for hour in sorted(truth):
        spark_count = es(result[hour]) if hour in result else "—"
        print(f"  {hour}  {spark_count:>6}   {es(truth[hour]):>6}   {es(with_repeats[hour]):>13}")
    expected = truth if args.deduplicar else with_repeats
    pending = sorted(set(expected) - set(result))
    same = all(result[h] == expected[h] for h in result)
    print(f"\nLas ventanas cerradas coinciden con lo esperado: {'sí' if same else 'NO'}")
    if pending:
        print(f"Sin cerrar, porque la marca de agua no ha pasado su final: {', '.join(pending)}")
    dropped = sum(op.get("numRowsDroppedByWatermark", 0) for op in progress.get("stateOperators", []))
    print(f"Eventos descartados por tardíos en el último lote: {dropped}")
    spark.stop()


if __name__ == "__main__":
    main()
