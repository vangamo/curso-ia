import pytest

pytest.importorskip("confluent_kafka")  # en el contenedor de Spark no está: la prueba es para el equipo

from collections import Counter  # noqa: E402
from datetime import date  # noqa: E402

from comun.flujo import load_day, minute_of, schedule  # noqa: E402
from ventanas import TumblingWindows  # noqa: E402


def start(event_id: str, minute: int) -> dict:
    return {"evento_id": event_id, "tipo_evento": "inicio_partida", "ts": f"2026-07-18T{minute // 60:02d}:{minute % 60:02d}:00"}


def test_a_window_closes_only_when_the_watermark_passes_its_end():
    windows = TumblingWindows(size=60, margin=10)
    assert windows.add(start("a", 9 * 60 + 5)) == []
    assert windows.add(start("b", 10 * 60 + 5)) == []  # marca de agua 9:55: la de las 9 sigue abierta
    assert windows.add(start("c", 10 * 60 + 10)) == [(9 * 60, 1)]  # marca de agua 10:00: se cierra
    assert windows.add(start("d", 9 * 60 + 50)) == []  # llega tarde a una ventana cerrada
    assert windows.late == 1
    assert windows.flush() == [(10 * 60, 2)]


def test_disorder_within_the_margin_gives_the_true_counts(tmp_path):
    events = load_day(date(2024, 1, 6), scale=0.05, cache_dir=tmp_path)
    truth = Counter(minute_of(e) // 60 * 60 for e in events if e["tipo_evento"] == "inicio_partida")
    windows, result = TumblingWindows(), {}
    for delivery in schedule(events, disorder_rate=0.5, repeat_rate=0):
        result.update(windows.add(delivery.event))
    result.update(windows.flush())
    assert windows.late == 0
    assert {k: v for k, v in result.items() if v} == dict(truth)
