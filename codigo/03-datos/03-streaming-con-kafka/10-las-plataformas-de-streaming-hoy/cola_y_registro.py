"""Una cola frente a un registro: RabbitMQ y Kafka con los mismos mensajes (Parte III, Módulo 3).

Envía cinco trabajos a una cola de RabbitMQ y a un topic de Kafka, y los lee dos veces con dos
lectores distintos. En la cola, el primer lector se los lleva y el segundo no encuentra nada. En el
registro, cada lector (cada grupo de consumidores) lleva su propia posición y los dos leen los cinco.

Necesita Kafka y RabbitMQ en marcha. Desde codigo/03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo/:

    docker compose up -d
    docker compose --profile rabbitmq up -d rabbitmq

Y desde codigo/:

    uv run python 03-datos/03-streaming-con-kafka/10-las-plataformas-de-streaming-hoy/cola_y_registro.py
"""

import os
import uuid

import pika
from confluent_kafka import Consumer, Producer

from comun.kafka import config, recreate_topic

RABBITMQ_HOST = os.environ.get("RABBITMQ_HOST", "127.0.0.1")
NAME = "trabajos"
JOBS = [f"describir-criatura-{n}" for n in range(1, 6)]


def send_to_queue(channel) -> None:
    # Duradera: RabbitMQ 4 ya no admite colas temporales compartidas
    channel.queue_declare(queue=NAME, durable=True)
    channel.queue_purge(queue=NAME)  # cada ejecución empieza con la cola vacía
    for job in JOBS:
        channel.basic_publish(exchange="", routing_key=NAME, body=job.encode())


def read_queue(channel) -> list[str]:
    """Saca mensajes de la cola hasta vaciarla, confirmando cada uno (ack)."""
    read = []
    while True:
        method, _, body = channel.basic_get(queue=NAME)
        if method is None:
            return read
        read.append(body.decode())
        channel.basic_ack(method.delivery_tag)  # confirmado: RabbitMQ lo borra de la cola


def send_to_topic() -> None:
    recreate_topic(NAME, partitions=1)
    producer = Producer(config())
    for job in JOBS:
        producer.produce(NAME, job.encode())
    producer.flush()


def read_topic(group: str) -> list[str]:
    """Lee el topic desde el principio con un grupo de consumidores, y confirma su posición."""
    consumer = Consumer(config(**{"group.id": group, "auto.offset.reset": "earliest"}))
    consumer.subscribe([NAME])
    read = []
    while len(read) < len(JOBS):
        message = consumer.poll(5.0)
        if message is None:
            break
        if not message.error():
            read.append(message.value().decode())
    consumer.commit(asynchronous=False)
    consumer.close()
    return read


def main() -> None:
    connection = pika.Connection(pika.ConnectionParameters(RABBITMQ_HOST))
    channel = connection.channel()
    send_to_queue(channel)
    send_to_topic()
    print(f"Enviados {len(JOBS)} trabajos a la cola de RabbitMQ y al topic de Kafka\n")

    run = uuid.uuid4().hex[:6]  # grupos nuevos en cada ejecución
    for reader in ("A", "B"):
        print(f"Lector {reader}:")
        print(f"  cola:     {len(read_queue(channel))} mensajes")
        print(f"  registro: {len(read_topic(f'lector-{reader}-{run}'))} mensajes")

    left = channel.queue_declare(queue=NAME, durable=True, passive=True).method.message_count
    print(f"\nQuedan en la cola: {left}. En el topic siguen los {len(JOBS)}, para quien quiera leerlos.")
    connection.close()


if __name__ == "__main__":
    main()
