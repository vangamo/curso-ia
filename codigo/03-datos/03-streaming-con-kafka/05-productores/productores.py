"""Productores: claves, particiones, confirmaciones y lotes (Parte III, Módulo 3, lección 05).

1. Envía el día de partidas por defecto dos veces: con la clave grupo_id y sin clave. Con clave, todos
   los eventos de un grupo van a la misma partición; sin clave, se reparten por lotes.
2. Mide cuánto se tarda en enviar el día entero según las confirmaciones (acks), los lotes
   (linger.ms) y el productor idempotente.
3. Comprueba si llegan todos los mensajes a un topic recién creado, con acks=0 y con acks=all.

Con Kafka en marcha (lección 04), desde codigo/:

    uv run python 03-datos/03-streaming-con-kafka/05-productores/productores.py
"""

import json
import time
from collections import Counter, defaultdict

from confluent_kafka import Consumer, Producer, TopicPartition

from comun.flujo import PARTITIONS, load_day, schedule
from comun.formato import es
from comun.kafka import config, recreate_topic

EXAMPLE_GROUPS = ["G000976", "G015192", "G015704"]
SETTINGS = {
    "acks=0, sin lotes": {"acks": "0", "linger.ms": 0},
    "acks=1, sin lotes": {"acks": "1", "linger.ms": 0},
    "acks=all, sin lotes": {"acks": "all", "linger.ms": 0},
    "acks=all, lotes de 20 ms": {"acks": "all", "linger.ms": 20},
    "idempotente, lotes de 20 ms": {"enable.idempotence": True, "linger.ms": 20},
}


def send(events: list[dict], topic: str, use_key: bool, **settings) -> tuple[float, dict[str, set[int]], Counter]:
    """Envía los eventos y devuelve los segundos, las particiones de cada grupo y los mensajes por partición."""
    partitions_of = defaultdict(set)
    per_partition = Counter()

    def delivered(error, message):  # Kafka confirma cada mensaje: aquí sabemos su partición
        if error is None:
            group = json.loads(message.value())["grupo_id"]
            partitions_of[group].add(message.partition())
            per_partition[message.partition()] += 1

    producer = Producer(config(**settings))
    began = time.perf_counter()
    for event in events:
        value = json.dumps(event, separators=(",", ":")).encode()
        key = event["grupo_id"].encode() if use_key else None
        while True:
            try:
                producer.produce(topic, value=value, key=key, on_delivery=delivered)
                break
            except BufferError:  # la cola interna del productor está llena: esperamos a que se vacíe
                producer.poll(0.1)
        producer.poll(0)
    producer.flush()
    return time.perf_counter() - began, partitions_of, per_partition


def stored(topic: str) -> int:
    """Cuántos mensajes tiene el topic: la suma de los offsets finales de sus particiones."""
    consumer = Consumer(config(**{"group.id": "recuento"}))
    total = sum(consumer.get_watermark_offsets(TopicPartition(topic, p), timeout=10)[1] for p in range(PARTITIONS))
    consumer.close()
    return total


def main() -> None:
    events = [d.event for d in schedule(load_day())]
    print(f"{es(len(events))} envíos del día por defecto, a un topic de {PARTITIONS} particiones\n")

    for use_key in (True, False):
        recreate_topic("productores", PARTITIONS)
        _, partitions_of, per_partition = send(events, "productores", use_key, **{"linger.ms": 20})
        print("Con la clave grupo_id:" if use_key else "Sin clave:")
        print("  mensajes por partición: " + ", ".join(es(per_partition[p]) for p in range(PARTITIONS)))
        for group in EXAMPLE_GROUPS:
            print(f"  {group} está en las particiones {sorted(partitions_of[group])}")
        spread = sum(len(p) > 1 for p in partitions_of.values())
        print(f"  grupos repartidos en más de una partición: {es(spread)} de {es(len(partitions_of))}\n")

    print("Tiempo de enviar el día entero (con clave, a un topic que ya existe):")
    for name, settings in SETTINGS.items():
        seconds, _, _ = send(events, "productores", True, **settings)
        print(f"  {name:30} {es(seconds, 2)} s")

    print("\n¿Llegan todos a un topic recién creado?")
    for acks in ("0", "all"):
        recreate_topic("productores", PARTITIONS)
        _, _, per_partition = send(events, "productores", True, acks=acks, **{"linger.ms": 0})
        time.sleep(5)  # con acks=0, el productor termina antes de que Kafka los haya guardado
        print(f"  acks={acks:3}: el productor da por enviados {es(sum(per_partition.values()))}; "
              f"en el topic hay {es(stored('productores'))}")


if __name__ == "__main__":
    main()
