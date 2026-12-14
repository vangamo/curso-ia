import pytest

pytest.importorskip("confluent_kafka")  # en el contenedor de Spark no está: la prueba es para el equipo

from datetime import date  # noqa: E402

from comun.flujo import load_day, schedule  # noqa: E402
from repetidos import Deduplicator  # noqa: E402


def test_repeats_are_removed_with_a_bounded_memory(tmp_path):
    events = load_day(date(2024, 1, 6), scale=0.05, cache_dir=tmp_path)
    deliveries = schedule(events, repeat_rate=0.2)
    assert len(deliveries) > len(events)
    deduplicator = Deduplicator()
    unique = [d.event for d in deliveries if deduplicator.is_new(d.event, hash(d.event["grupo_id"]) % 3)]
    assert sorted(e["evento_id"] for e in unique) == sorted(e["evento_id"] for e in events)
    assert deduplicator.largest < len(events) / 2


def test_a_repeat_from_long_ago_is_not_recognised():
    deduplicator = Deduplicator(margin=10)
    old = {"evento_id": "e1", "ts": "2026-07-18T10:00:00"}
    assert deduplicator.is_new(old)
    assert deduplicator.is_new({"evento_id": "e2", "ts": "2026-07-18T11:00:00"})
    # Pasado el margen, e1 ya se olvidó: si se repitiera ahora, contaría dos veces
    assert deduplicator.is_new(old)
