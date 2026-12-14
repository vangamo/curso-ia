"""Pruebas de la lección 09. Solo se ejecutan dentro del contenedor de Spark, con Kafka en marcha:

    docker compose exec spark python -m pytest -m servicio 03-datos/03-streaming-con-kafka/09-spark-structured-streaming
"""

import json
import uuid
from collections import Counter
from datetime import date

import pytest

pytest.importorskip("pyspark")

from ventanas_spark import BOOTSTRAP, games_per_hour, read_stream, run_to_the_end  # noqa: E402

from comun.flujo import load_day, minute_of, schedule  # noqa: E402

pytestmark = pytest.mark.servicio


def send(spark, topic, events):
    """Escribe eventos en un topic con un trabajo de Spark por lotes (en el contenedor no hay otro cliente)."""
    rows = [(e["grupo_id"], json.dumps(e)) for e in events]
    (
        spark.createDataFrame(rows, "key string, value string")
        .write.format("kafka")
        .option("kafka.bootstrap.servers", BOOTSTRAP)
        .option("topic", topic)
        .save()
    )


def start(event_id, hour, minute):
    return {"evento_id": event_id, "tipo_evento": "inicio_partida", "grupo_id": "G1", "ts": f"2026-07-18T{hour:02d}:{minute:02d}:00"}


def run(spark, topic, tmp_path, deduplicate=False):
    progress = run_to_the_end(
        games_per_hour(read_stream(spark, topic), deduplicate=deduplicate), tmp_path / "salida", tmp_path / "control"
    )
    result = {r["hora"]: r["partidas"] for r in spark.read.parquet(str(tmp_path / "salida")).collect()}
    return result, progress


def test_spark_counts_like_python_with_disorder_and_repeats(spark, tmp_path):
    events = load_day(date(2024, 1, 6), scale=0.05, cache_dir=tmp_path)
    deliveries = schedule(events, disorder_rate=0.3, repeat_rate=0.05)
    topic = f"prueba-09-{uuid.uuid4().hex[:6]}"
    send(spark, topic, [d.event for d in deliveries])

    def per_hour(items):
        return Counter(f"{minute_of(e) // 60:02d}:00" for e in items if e["tipo_evento"] == "inicio_partida")

    result, _ = run(spark, topic, tmp_path / "a")
    assert result == per_hour(d.event for d in deliveries)  # lo mismo que la 07: con los repetidos
    result, _ = run(spark, topic, tmp_path / "b", deduplicate=True)
    assert result == per_hour(events)  # sin repetidos: la verdad


def test_an_event_later_than_the_margin_is_dropped(spark, tmp_path):
    topic = f"prueba-09-{uuid.uuid4().hex[:6]}"
    send(spark, topic, [start("a", 10, 5), start("b", 11, 30)])
    result, _ = run(spark, topic, tmp_path)
    assert result == {"10:00": 1}  # marca de agua 11:20: la ventana de las 10:00 se cierra

    # Llega uno de las 10:30, más de 10 minutos por detrás de la marca de agua, y otro de las 12:40
    send(spark, topic, [start("c", 10, 30), start("d", 12, 40)])
    result, progress = run(spark, topic, tmp_path)
    assert result == {"10:00": 1, "11:00": 1}
