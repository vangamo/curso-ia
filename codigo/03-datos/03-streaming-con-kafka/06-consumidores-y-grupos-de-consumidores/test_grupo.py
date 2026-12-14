import pytest

pytest.importorskip("confluent_kafka")  # en el contenedor de Spark no está: la prueba es para el equipo

import threading  # noqa: E402
import time  # noqa: E402
import uuid  # noqa: E402

from grupo import lag, run_consumer  # noqa: E402


@pytest.mark.servicio
def test_two_consumers_of_a_group_read_and_commit():
    """Necesita Kafka en marcha y el día enviado al topic partidas (python -m comun.flujo --velocidad 0)."""
    group = f"prueba-{uuid.uuid4().hex[:6]}"
    stop = threading.Event()
    counts = {"a": 0, "b": 0}
    threads = [threading.Thread(target=run_consumer, args=(n, group, stop, 1000, counts, "classic")) for n in counts]
    for thread in threads:
        thread.start()
    time.sleep(8)
    stop.set()
    for thread in threads:
        thread.join()
    assert counts["a"] > 0 and counts["b"] > 0
    committed = lag(group)
    assert len(committed) == 6
    assert 0 < sum(c for c, _ in committed.values()) <= sum(counts.values())
