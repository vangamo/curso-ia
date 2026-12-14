"""Tu primer mensaje en Kafka desde Python (Parte III, Módulo 3, lección 04).

Escribe un mensaje en el topic "saludos" y lo lee de vuelta. Sirve para comprobar que el cliente de
Python llega a Kafka. Con Kafka en marcha (docker compose up -d en esta carpeta), desde codigo/:

    uv run python 03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo/primer_mensaje.py
"""

import uuid

from confluent_kafka import Consumer, Producer

from comun.kafka import BOOTSTRAP, config


def send_and_read(topic: str = "saludos") -> tuple[str, int, int]:
    """Envía un mensaje y lo lee. Devuelve el texto leído, su partición y su offset."""
    text = f"Hola desde Confluencia ({uuid.uuid4().hex[:6]})"
    producer = Producer(config())
    producer.produce(topic, text.encode())
    producer.flush()

    # Un grupo nuevo, que empieza a leer desde el principio del topic
    consumer = Consumer(config(**{"group.id": f"primer-{uuid.uuid4().hex[:6]}", "auto.offset.reset": "earliest"}))
    consumer.subscribe([topic])
    try:
        while True:
            message = consumer.poll(10.0)
            if message is None:
                raise TimeoutError("No llegó el mensaje: ¿está Kafka en marcha?")
            if not message.error() and message.value().decode() == text:
                return text, message.partition(), message.offset()
    finally:
        consumer.close()


def main() -> None:
    print(f"Conectando con Kafka en {BOOTSTRAP}")
    text, partition, offset = send_and_read()
    print(f"Enviado y leído: «{text}» (partición {partition}, offset {offset})")


if __name__ == "__main__":
    main()
