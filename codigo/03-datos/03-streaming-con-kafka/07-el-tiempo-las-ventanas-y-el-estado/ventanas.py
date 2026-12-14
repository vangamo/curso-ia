"""El tiempo, las ventanas y el estado, a mano (Parte III, Módulo 3, lección 07).

Cuenta las partidas que empiezan en cada hora del día de juego, en ventanas fijas de una hora, de dos
maneras a la vez:

- por tiempo de evento: la hora que dice el propio evento (su campo ts). Una ventana se cierra, y se
  publica su resultado, cuando la marca de agua (la hora más alta vista menos el margen) la deja
  atrás;
- por tiempo de proceso: la hora del juego a la que el evento llega al consumidor.

El programa lanza el productor en un hilo y lee el topic a la vez. A mitad del día, el consumidor se
para unos segundos, como si se hubiera caído: los eventos se acumulan en Kafka y llegan de golpe al
volver. Las ventanas por tiempo de evento no cambian; las de tiempo de proceso, sí.

Con Kafka en marcha (lección 04), desde codigo/:

    uv run python 03-datos/03-streaming-con-kafka/07-el-tiempo-las-ventanas-y-el-estado/ventanas.py
"""

import argparse
import json
import threading
import time
import uuid
from collections import Counter

from confluent_kafka import Consumer

from comun.flujo import LATE_MARGIN_MIN, TOPIC, load_day, minute_of, produce, schedule
from comun.formato import es
from comun.kafka import config, recreate_topic


class TumblingWindows:
    """Ventanas fijas por tiempo de evento, con su estado y su marca de agua.

    El estado son los recuentos de las ventanas aún abiertas. Cuando la marca de agua pasa el final de
    una ventana, se cierra: se devuelve su resultado y se olvida. Un evento de una ventana ya cerrada
    llega tarde y se descarta.

    La marca de agua es la hora más alta vista en cada partición, menos el margen; la del flujo, la de
    la partición más atrasada. Hasta que no llega algo de todas las particiones, no cierra nada.
    """

    def __init__(self, size: int = 60, margin: float = LATE_MARGIN_MIN, partitions: int = 1):
        self.size, self.margin, self.partitions = size, margin, partitions
        self.open: Counter = Counter()  # inicio de la ventana (minuto del día) -> partidas
        self.max_by_partition: dict[int, int] = {}
        self.closed_until = float("-inf")  # las ventanas que empiezan antes de este minuto, cerradas
        self.late = 0

    @property
    def watermark(self) -> float:
        if len(self.max_by_partition) < self.partitions:
            return float("-inf")
        return min(self.max_by_partition.values()) - self.margin

    @property
    def max_minute(self) -> float:
        return max(self.max_by_partition.values(), default=float("-inf"))

    def add(self, event: dict, partition: int = 0) -> list[tuple[int, int]]:
        """Procesa un evento y devuelve las ventanas que se cierran: (inicio, partidas)."""
        minute = minute_of(event)
        start = minute // self.size * self.size
        if start < self.closed_until:
            self.late += 1
            return []
        if event["tipo_evento"] == "inicio_partida":
            self.open[start] += 1
        self.max_by_partition[partition] = max(self.max_by_partition.get(partition, minute), minute)
        return self._close(lambda window_start: window_start + self.size <= self.watermark)

    def flush(self) -> list[tuple[int, int]]:
        """Al terminar el flujo, cierra todas las ventanas abiertas."""
        return self._close(lambda _: True)

    def _close(self, ready) -> list[tuple[int, int]]:
        done = sorted(start for start in self.open if ready(start))
        if done:
            self.closed_until = max(self.closed_until, done[-1] + self.size)
        return [(start, self.open.pop(start)) for start in done]


def hour(minute: float) -> str:
    return f"{int(minute) // 60:02d}:00"


def main() -> None:
    parser = argparse.ArgumentParser(description="Ventanas por tiempo de evento y por tiempo de proceso.")
    parser.add_argument("--velocidad", type=float, default=720, help="minutos de juego por minuto real")
    parser.add_argument("--pausa", type=float, default=10, help="segundos que el consumidor se para a las 17:00")
    args = parser.parse_args()

    events = load_day()
    deliveries = schedule(events)
    # La verdad: las partidas del día, sin repeticiones, por la hora en que empiezan
    truth = Counter(minute_of(e) // 60 * 60 for e in events if e["tipo_evento"] == "inicio_partida")
    recreate_topic(TOPIC, 6)
    consumer = Consumer(config(**{"group.id": f"ventanas-{uuid.uuid4().hex[:6]}", "auto.offset.reset": "earliest"}))
    consumer.subscribe([TOPIC])
    producer = threading.Thread(target=produce, args=(deliveries, TOPIC, args.velocidad, 10**9))
    first = deliveries[0].minute
    print(f"Enviando el día a velocidad {es(args.velocidad)}: unos {es((deliveries[-1].minute - first) / args.velocidad, 1)} minutos")

    windows, by_event, by_processing = TumblingWindows(partitions=6), {}, Counter()
    started, paused, received = None, False, 0
    producer.start()
    while producer.is_alive() or received < len(deliveries):
        message = consumer.poll(1.0)
        if message is None or message.error():
            continue
        if started is None:
            started = time.perf_counter()
        received += 1
        event = json.loads(message.value())
        # Tiempo de proceso: la hora del juego en el momento en que el evento llega aquí
        arrival = first + (time.perf_counter() - started) * args.velocidad / 60
        by_processing[int(arrival) // 60 * 60] += event["tipo_evento"] == "inicio_partida"
        for start, games in windows.add(event, message.partition()):
            by_event[start] = games
            mark = int(windows.watermark)
            print(f"  ventana de las {hour(start)} cerrada con la marca de agua en las {mark // 60:02d}:{mark % 60:02d}: {es(games)} partidas")
        if not paused and arrival >= 17 * 60 and args.pausa:
            paused = True
            print(f"  ... el consumidor se para {es(args.pausa)} segundos ...")
            time.sleep(args.pausa)
    for start, games in windows.flush():
        by_event[start] = games
    consumer.close()

    print("\nPartidas que empiezan en cada hora:")
    print("  hora   verdad   tiempo de evento   tiempo de proceso")
    for start in sorted(s for s in set(truth) | set(by_processing) if truth[s] or by_processing[s]):
        print(f"  {hour(start)}  {es(truth[start]):>6}   {es(by_event.get(start, 0)):>16}   {es(by_processing[start]):>17}")
    extra = sum(by_event.values()) - sum(truth.values())
    print(f"\nPor tiempo de evento sobran {es(extra)} partidas: las repetidas, que arregla la lección 08.")
    print(f"Eventos descartados por llegar tarde: {windows.late}")


if __name__ == "__main__":
    main()
