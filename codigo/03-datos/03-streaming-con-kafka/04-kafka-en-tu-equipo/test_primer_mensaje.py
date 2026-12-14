import pytest

pytest.importorskip("confluent_kafka")  # en el contenedor de Spark no está: la prueba es para el equipo

from primer_mensaje import send_and_read  # noqa: E402


@pytest.mark.servicio
def test_a_message_goes_and_comes_back():
    """Necesita Kafka en marcha: docker compose up -d en la carpeta de esta lección."""
    text, partition, offset = send_and_read("prueba-primer-mensaje")
    assert text.startswith("Hola desde Confluencia") and partition >= 0 and offset >= 0
