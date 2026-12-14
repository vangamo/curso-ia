import uuid
from datetime import date

import pytest

pytest.importorskip("confluent_kafka")  # en el contenedor de Spark no está: la prueba es para el equipo

from caracteristicas_en_vivo import run  # noqa: E402
from comprueba import read_topic  # noqa: E402

from comun.caracteristicas import batch_features  # noqa: E402
from comun.flujo import load_day, produce, schedule  # noqa: E402
from comun.kafka import recreate_topic  # noqa: E402


@pytest.mark.servicio
def test_live_features_match_the_batch_ones(tmp_path):
    """Necesita Kafka en marcha (lección 04)."""
    events = load_day(date(2024, 1, 6), scale=0.05, cache_dir=tmp_path)
    name = uuid.uuid4().hex[:6]
    topic, features_topic = f"prueba-12-{name}", f"prueba-12-caracteristicas-{name}"
    recreate_topic(topic, 6)
    recreate_topic(features_topic, 6, **{"cleanup.policy": "compact"})
    produce(schedule(events, disorder_rate=0.3, repeat_rate=0.05), topic, speed=0, report_every=10**9)

    calculator = run(5, group=f"prueba-{name}", topic=topic, features_topic=features_topic)
    assert calculator.counts["tardio"] == 0
    live = dict(read_topic(features_topic))
    assert live == batch_features(events)
