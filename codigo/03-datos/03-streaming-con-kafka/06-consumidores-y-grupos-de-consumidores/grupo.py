"""Un grupo de consumidores se reparte las particiones (Parte III, Módulo 3, lección 06).

Tres consumidores del mismo grupo leen el topic "partidas" (6 particiones), cada uno en su hilo.
Kafka les reparte las particiones. A los pocos segundos, uno se va: el grupo se reequilibra y los
otros dos se quedan con sus particiones. Cada consumidor confirma a mano (commit) lo que ha
procesado, y al final se ve cuánto le falta por leer a cada partición: el retraso (lag).

Con Kafka en marcha (lección 04) y el día enviado al topic (uv run python -m comun.flujo
--velocidad 0), desde codigo/:

    uv run python 03-datos/03-streaming-con-kafka/06-consumidores-y-grupos-de-consumidores/grupo.py
    uv run python 03-datos/03-streaming-con-kafka/06-consumidores-y-grupos-de-consumidores/grupo.py --protocolo consumer
"""

import argparse
import threading
import time
import uuid

from confluent_kafka import Consumer, TopicPartition

from comun.flujo import TOPIC
from comun.formato import es
from comun.kafka import config

BEGAN = time.perf_counter()
PRINT_LOCK = threading.Lock()


def say(text: str) -> None:
    with PRINT_LOCK:
        print(f"[{es(time.perf_counter() - BEGAN, 1):>5} s] {text}")


def run_consumer(name: str, group: str, stop: threading.Event, per_second: int, counts: dict, protocol: str) -> None:
    """Lee mensajes a un ritmo fijo, como si procesar cada uno llevara un rato, y confirma cada 100."""
    settings = {"group.id": group, "auto.offset.reset": "earliest", "enable.auto.commit": False}
    if protocol == "consumer":
        settings["group.protocol"] = "consumer"  # el protocolo nuevo de reparto (KIP-848)
    consumer = Consumer(config(**settings))

    def assigned(_, partitions):
        # Con el protocolo "consumer", el reparto llega por partes: solo lo que cambia
        if partitions:
            say(f"{name} recibe las particiones {sorted(p.partition for p in partitions)}")

    def revoked(_, partitions):
        if partitions:
            say(f"{name} devuelve las particiones {sorted(p.partition for p in partitions)}")
        consumer.commit(asynchronous=False) if counts[name] else None

    consumer.subscribe([TOPIC], on_assign=assigned, on_revoke=revoked)
    try:
        while not stop.is_set():
            message = consumer.poll(0.5)
            if message is None or message.error():
                continue
            counts[name] += 1
            if counts[name] % 100 == 0:
                consumer.commit(asynchronous=False)  # "he procesado hasta aquí"
            time.sleep(1 / per_second)
    finally:
        consumer.close()  # avisa al grupo de que se va: se reequilibra enseguida
        say(f"{name} se va del grupo tras procesar {es(counts[name])} mensajes")


def lag(group: str) -> dict[int, tuple[int, int]]:
    """Para cada partición: el último offset confirmado por el grupo y el final del topic."""
    consumer = Consumer(config(**{"group.id": group}))
    partitions = consumer.list_topics(TOPIC, timeout=10).topics[TOPIC].partitions
    committed = consumer.committed([TopicPartition(TOPIC, p) for p in partitions], timeout=10)
    result = {}
    for tp in committed:
        _, end = consumer.get_watermark_offsets(TopicPartition(TOPIC, tp.partition), timeout=10)
        result[tp.partition] = (max(tp.offset, 0), end)
    consumer.close()
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Tres consumidores de un grupo se reparten las particiones.")
    parser.add_argument("--segundos", type=float, default=12, help="cuánto dura la prueba")
    parser.add_argument("--ritmo", type=int, default=200, help="mensajes por segundo de cada consumidor")
    parser.add_argument("--protocolo", choices=["classic", "consumer"], default="classic",
                        help="classic: todos devuelven todo en cada reparto; consumer: solo se mueve lo necesario")
    args = parser.parse_args()

    group = f"grupo-{uuid.uuid4().hex[:6]}"
    say(f"Grupo {group}: tres consumidores leen {TOPIC}")
    stops = {name: threading.Event() for name in ("consumidor-1", "consumidor-2", "consumidor-3")}
    counts = {name: 0 for name in stops}
    threads = [
        threading.Thread(target=run_consumer, args=(name, group, stop, args.ritmo, counts, args.protocolo))
        for name, stop in stops.items()
    ]
    for thread in threads:
        thread.start()
        time.sleep(1)  # llegan de uno en uno, como cuando arrancas varios procesos

    time.sleep(args.segundos / 2)
    say("consumidor-3 se va")
    stops["consumidor-3"].set()
    time.sleep(args.segundos / 2)
    for stop in stops.values():
        stop.set()
    for thread in threads:
        thread.join()

    print("\nRetraso por partición (lo que le falta al grupo por leer):")
    for partition, (committed, end) in lag(group).items():
        print(f"  partición {partition}: confirmado hasta {es(committed):>6} de {es(end):>6}; retraso {es(end - committed):>6}")


if __name__ == "__main__":
    main()
