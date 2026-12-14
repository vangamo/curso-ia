"""Pruebas del trabajo de alertas de la práctica 12. Solo se ejecutan dentro del contenedor de Spark,
con Kafka en marcha:

    docker compose exec spark python -m pytest -m servicio 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real
"""

import json
import uuid

import pytest

pytest.importorskip("pyspark")

from alertas import BOOTSTRAP, MIN_ENCOUNTERS, balance_alerts, read_events, usual_rates  # noqa: E402

pytestmark = pytest.mark.servicio


def encounters(creature, hour, total, wins, tag):
    return [
        {
            "evento_id": f"{tag}-{i}", "tipo_evento": "encuentro", "grupo_id": f"G{i}", "criatura_id": creature,
            "resultado": "victoria" if i < wins else "derrota", "ts": f"2026-07-18T{hour:02d}:{i % 60:02d}:00",
        }
        for i in range(total)
    ]


def test_only_a_creature_that_wins_too_often_raises_an_alert(spark, tmp_path):
    rates = usual_rates(spark)
    usual = {r["criatura_id"]: r["tasa_habitual"] for r in rates.collect()}
    n = 60
    events = (
        encounters("basilisco", 18, n, 3, "b")  # casi siempre pierden: alerta
        + encounters("kappa", 18, n, round(n * usual["kappa"]), "k")  # lo habitual: nada
        + encounters("anzu", 18, MIN_ENCOUNTERS - 1, 0, "a")  # pierden siempre, pero con pocos encuentros
        + [{"evento_id": "cierre", "tipo_evento": "inicio_partida", "grupo_id": "G0", "ts": "2026-07-18T19:30:00"}]
    )
    topic = f"prueba-12-{uuid.uuid4().hex[:6]}"
    (
        spark.createDataFrame([(e["grupo_id"], json.dumps(e)) for e in events], "key string, value string")
        .write.format("kafka").option("kafka.bootstrap.servers", BOOTSTRAP).option("topic", topic).save()
    )
    query = (
        balance_alerts(read_events(spark, topic), rates)
        .writeStream.outputMode("append").format("parquet")
        .option("path", str(tmp_path / "salida")).option("checkpointLocation", str(tmp_path / "control"))
        .trigger(availableNow=True).start()
    )
    query.awaitTermination()
    alerts = spark.read.parquet(str(tmp_path / "salida")).collect()
    assert [(a["criatura_id"], a["hora"], a["encuentros"], a["victorias"]) for a in alerts] == [("basilisco", "18:00", n, 3)]
    assert alerts[0]["z"] <= -4
