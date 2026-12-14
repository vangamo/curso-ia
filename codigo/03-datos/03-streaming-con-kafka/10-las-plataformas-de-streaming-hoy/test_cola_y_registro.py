import pytest

pytest.importorskip("confluent_kafka")
pytest.importorskip("pika")  # en el contenedor de Spark no está: la prueba es para el equipo

import uuid  # noqa: E402

import pika  # noqa: E402
from cola_y_registro import JOBS, NAME, RABBITMQ_HOST, read_queue, read_topic, send_to_queue, send_to_topic  # noqa: E402


@pytest.mark.servicio
def test_the_queue_empties_and_the_log_keeps_the_messages():
    """Necesita Kafka y RabbitMQ en marcha: mira el docstring de cola_y_registro.py."""
    connection = pika.Connection(pika.ConnectionParameters(RABBITMQ_HOST))
    channel = connection.channel()
    send_to_queue(channel)
    send_to_topic()
    run = uuid.uuid4().hex[:6]
    assert read_queue(channel) == JOBS
    assert read_queue(channel) == []
    assert read_topic(f"a-{run}") == JOBS
    assert read_topic(f"b-{run}") == JOBS
    assert channel.queue_declare(queue=NAME, durable=True, passive=True).method.message_count == 0
    connection.close()
