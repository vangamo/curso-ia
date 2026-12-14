"""Las características de cada grupo, en vivo (Parte III, Módulo 3, práctica 12).

Lee el topic "partidas" y, con las funciones de comun/caracteristicas.py, mantiene las características
de cada grupo: encuentros y resultados del día, rachas, encuentros en la última hora de juego y lo
último que ha hecho. Cada vez que cambian las de un grupo, las publica en el topic
"caracteristicas-grupos", con el grupo como clave. Ese topic es compactado: Kafka acaba guardando solo
el último valor de cada grupo, y quien lo lea tiene las características al día de todos.

Desde codigo/, con Kafka en marcha (lección 04), después de preparar.py:

    uv run python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/caracteristicas_en_vivo.py

Se para solo cuando lleva un rato sin recibir eventos (--parar-tras).
"""

import argparse
import json
import time
import uuid

from confluent_kafka import Consumer, Producer

from comun.caracteristicas import NEW, FeatureCalculator
from comun.flujo import TOPIC, minute_of
from comun.formato import es
from comun.kafka import config

FEATURES_TOPIC = "caracteristicas-grupos"


def run(stop_after: float = 60, group: str = "caracteristicas", topic: str = TOPIC,
        features_topic: str = FEATURES_TOPIC) -> FeatureCalculator:
    """Lee eventos hasta que dejan de llegar, publica las características y devuelve el calculador."""
    consumer = Consumer(config(**{"group.id": group, "auto.offset.reset": "earliest"}))
    # La marca de agua va por partición: hace falta saber cuántas tiene el topic
    partitions = len(consumer.list_topics(topic, timeout=10).topics[topic].partitions)
    consumer.subscribe([topic])
    producer = Producer(config(**{"linger.ms": 20}))
    calculator = FeatureCalculator(partitions=partitions)
    last_message, hour, published = time.monotonic(), -1, 0
    while time.monotonic() - last_message < stop_after:
        message = consumer.poll(1.0)
        if message is None or message.error():
            continue
        last_message = time.monotonic()
        event = json.loads(message.value())
        if calculator.add(event, message.partition()) == NEW:
            features = calculator.features(event["grupo_id"])
            producer.produce(features_topic, key=event["grupo_id"].encode(), value=json.dumps(features).encode())
            producer.poll(0)
            published += 1
        if minute_of(event) // 60 > hour:  # una línea por cada hora de juego nueva
            hour = minute_of(event) // 60
            print(f"  {hour:02d}:00 de juego: {es(len(calculator.groups))} grupos, "
                  f"{es(published)} publicaciones, {es(calculator.counts['repetido'])} repetidos, "
                  f"{es(calculator.counts['tardio'])} tardíos", flush=True)
    producer.flush()
    consumer.close()  # confirma lo leído: otro arranque con el mismo grupo seguiría desde aquí
    return calculator


def main() -> None:
    parser = argparse.ArgumentParser(description="Características de los grupos, en vivo.")
    parser.add_argument("--parar-tras", type=float, default=60, help="segundos sin eventos para pararse")
    args = parser.parse_args()
    print(f"Leyendo {TOPIC}. Se para tras {args.parar_tras:.0f} s sin recibir eventos.", flush=True)
    # Un grupo de consumidores nuevo en cada ejecución: siempre lee el topic desde el principio
    calculator = run(args.parar_tras, group=f"caracteristicas-{uuid.uuid4().hex[:6]}")
    counts = calculator.counts
    print(f"Hecho: {es(sum(counts.values()))} eventos leídos ({es(counts['nuevo'])} nuevos, "
          f"{es(counts['repetido'])} repetidos, {es(counts['tardio'])} tardíos) de {es(len(calculator.groups))} grupos")


if __name__ == "__main__":
    main()
