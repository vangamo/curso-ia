import pytest

pytest.importorskip("confluent_kafka")  # en el contenedor de Spark no está: la prueba es para el equipo

from datetime import date  # noqa: E402

from comun.flujo import load_day  # noqa: E402
from comun.kafka import recreate_topic  # noqa: E402
from productores import send  # noqa: E402


@pytest.mark.servicio
def test_with_a_key_each_group_stays_in_one_partition(tmp_path):
    """Necesita Kafka en marcha (lección 04)."""
    events = load_day(date(2024, 1, 6), scale=0.05, cache_dir=tmp_path)
    recreate_topic("prueba-productores", 6)
    _, partitions_of, per_partition = send(events, "prueba-productores", True, acks="all")
    assert sum(per_partition.values()) == len(events)
    assert all(len(partitions) == 1 for partitions in partitions_of.values())
    _, partitions_of, _ = send(events, "prueba-productores", False, acks="all")
    assert any(len(partitions) > 1 for partitions in partitions_of.values())
