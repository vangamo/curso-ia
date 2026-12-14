"""Entregas repetidas: contarlas, quitarlas y que no hagan daño (Parte III, Módulo 3, lección 08).

Cuenta los encuentros del día que llegan por el topic "partidas" de tres maneras:

1. Sumando uno por mensaje. El consumidor confirma (commit) cada 1.000 mensajes y "se cae" a mitad
   sin confirmar los últimos: al volver, los lee otra vez. Kafka entrega cada mensaje al menos una
   vez, y además el productor repitió algunos.
2. Quitando los repetidos por su evento_id, con una memoria acotada: en cada partición, solo se
   recuerdan los identificadores de los últimos minutos, los únicos que aún pueden repetirse (un
   evento repetido lleva la misma clave, así que llega a la misma partición).
3. Con una escritura idempotente: cada encuentro se guarda en una tabla de SQLite con su evento_id
   como clave. Escribirlo dos veces deja la tabla igual. (SQLite, y no DuckDB, porque aquí se escribe
   fila a fila, que es lo suyo; DuckDB está hecho para leer y agregar mucho de una vez.)

Con Kafka en marcha (lección 04), desde codigo/:

    uv run python 03-datos/03-streaming-con-kafka/08-entregas-repetidas-y-desorden/repetidos.py
"""

import json
import sqlite3
import uuid

from confluent_kafka import Consumer

from comun.flujo import LATE_MARGIN_MIN, TOPIC, load_day, minute_of, produce, schedule
from comun.formato import es
from comun.kafka import config, recreate_topic

COMMIT_EVERY = 1000


class Deduplicator:
    """Recuerda, por partición, los evento_id de los últimos minutos y dice si un evento ya se vio."""

    def __init__(self, margin: float = LATE_MARGIN_MIN):
        self.margin = margin
        self.seen: dict[int, dict[str, int]] = {}  # partición -> evento_id -> minuto
        self.max_minute: dict[int, int] = {}
        self.largest = 0  # cuántos identificadores llegó a recordar a la vez

    def is_new(self, event: dict, partition: int = 0) -> bool:
        seen = self.seen.setdefault(partition, {})
        if event["evento_id"] in seen:
            return False
        minute = minute_of(event)
        seen[event["evento_id"]] = minute
        if minute > self.max_minute.get(partition, -1):
            self.max_minute[partition] = minute
            # Un repetido llega, como mucho, dentro del margen: lo anterior ya se puede olvidar
            self.seen[partition] = {k: m for k, m in seen.items() if m >= minute - self.margin}
        self.largest = max(self.largest, sum(len(s) for s in self.seen.values()))
        return True


def read(group: str, crash_after: int | None = None) -> list[tuple[int, dict]]:
    """Lee el topic con un grupo: (partición, evento). Con crash_after, se para sin confirmar."""
    consumer = Consumer(config(**{"group.id": group, "auto.offset.reset": "earliest", "enable.auto.commit": False}))
    consumer.subscribe([TOPIC])
    events, empty = [], 0
    while empty < 3:
        message = consumer.poll(1.0)
        if message is None:
            empty += 1
            continue
        if message.error():
            continue
        empty = 0
        events.append((message.partition(), json.loads(message.value())))
        if crash_after and len(events) == crash_after:
            consumer.close()  # sin commit: lo leído desde el último commit se perderá... y se repetirá
            return events
        if len(events) % COMMIT_EVERY == 0:
            consumer.commit(asynchronous=False)
    consumer.commit(asynchronous=False)
    consumer.close()
    return events


def main() -> None:
    events = load_day()
    truth = sum(e["tipo_evento"] == "encuentro" for e in events)
    deliveries = schedule(events)
    recreate_topic(TOPIC, 6)
    produce(deliveries, TOPIC, speed=0, report_every=10**9)
    print(f"Encuentros del día: {es(truth)}. El productor envió {es(len(deliveries) - len(events))} eventos dos veces.\n")

    group = f"repetidos-{uuid.uuid4().hex[:6]}"
    crash = 15_500
    received = read(group, crash_after=crash)
    print(f"El consumidor lee {es(len(received))} mensajes y se cae: había confirmado {es(crash // COMMIT_EVERY * COMMIT_EVERY)}")
    received += read(group)
    print(f"Al volver, sigue desde lo confirmado: en total recibe {es(len(received))} mensajes\n")

    naive = sum(e["tipo_evento"] == "encuentro" for _, e in received)
    deduplicator = Deduplicator()
    unique = [e for partition, e in received if deduplicator.is_new(e, partition)]
    deduplicated = sum(e["tipo_evento"] == "encuentro" for e in unique)

    table = sqlite3.connect(":memory:")
    table.execute("CREATE TABLE encuentros (evento_id VARCHAR PRIMARY KEY, criatura_id VARCHAR, resultado VARCHAR)")
    for _, event in received:
        if event["tipo_evento"] == "encuentro":
            table.execute(
                "INSERT OR REPLACE INTO encuentros VALUES (?, ?, ?)",
                [event["evento_id"], event["criatura_id"], event["resultado"]],
            )
    idempotent = table.execute("SELECT count(*) FROM encuentros").fetchone()[0]

    print("Encuentros contados:")
    print(f"  1. sumando uno por mensaje:        {es(naive):>7}  ({es(naive - truth)} de más)")
    print(f"  2. quitando los repetidos:         {es(deduplicated):>7}  (recordando como mucho {es(deduplicator.largest)} identificadores)")
    print(f"  3. con una escritura idempotente:  {es(idempotent):>7}")
    print(f"  la verdad:                         {es(truth):>7}")
    if deduplicated != truth:
        print(f"\nA la memoria acotada se le escapan {es(deduplicated - truth)}: tras la caída, el consumidor relee mensajes")
        print("de más de diez minutos de juego atrás, que ya había olvidado. Las repeticiones del productor")
        print("llegan en pocos minutos y sí las quita; las relecturas dependen de cada cuánto se confirma.")


if __name__ == "__main__":
    main()
