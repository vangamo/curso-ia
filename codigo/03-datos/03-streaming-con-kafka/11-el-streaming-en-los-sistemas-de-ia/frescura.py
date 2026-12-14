"""¿Cuánto importa que las características estén frescas? (Parte III, Módulo 3, lección 11)

Antes de cada encuentro, el recomendador de criaturas (Parte IV) mira las características del grupo para
decidir qué dificultad le propone. Aquí lo representa una regla sencilla:

- si el grupo lleva 2 derrotas seguidas o más, una criatura fácil;
- si lleva 3 victorias seguidas o más, una difícil;
- si no, una normal.

1. Con el día por defecto, compara la decisión tomada con las características al día (en flujo) con la
   que se tomaría con las características calculadas por lotes cada hora o cada 15 minutos: cuántos
   minutos de retraso llevan y cuántas decisiones cambian. Sin Kafka: es un cálculo sobre el día.
2. Con --latencia, mide en tu equipo cuánto tarda de verdad el flujo: desde que el productor envía un
   evento hasta que el consumidor tiene las características del grupo. Necesita Kafka en marcha.

Desde codigo/:

    uv run python 03-datos/03-streaming-con-kafka/11-el-streaming-en-los-sistemas-de-ia/frescura.py
    uv run python 03-datos/03-streaming-con-kafka/11-el-streaming-en-los-sistemas-de-ia/frescura.py --latencia
"""

import argparse
import json
import statistics
import threading
import time
import uuid
from collections import Counter

from comun.caracteristicas import NEW, FeatureCalculator, event_key
from comun.flujo import load_day, minute_of, schedule
from comun.formato import es

PERIODS = {"cada hora": 60, "cada 15 minutos": 15}


def difficulty(features: dict | None) -> str:
    """La decisión del recomendador, con la regla de la lección."""
    if features is None:
        return "normal"  # sin datos del grupo, lo que se propone a cualquiera
    if features["racha_derrotas"] >= 2:
        return "fácil"
    if features["racha_victorias"] >= 3:
        return "difícil"
    return "normal"


def compare(events: list[dict]) -> dict:
    """Decide antes de cada encuentro con las características frescas y con las de cada periodo."""
    calculator = FeatureCalculator()
    # Por grupo y periodo: (lote en que se tomó la foto, características en ese momento)
    snapshots = {name: {} for name in PERIODS}
    result = {name: {"retraso": [], "cambian": 0, "sin_datos": 0} for name in PERIODS}
    decisions = Counter()
    for event in sorted(events, key=event_key):
        group, minute = event["grupo_id"], minute_of(event)
        current = calculator.features(group) if group in calculator.groups else None
        for name, period in PERIODS.items():
            batch = minute // period
            if snapshots[name].get(group, (None,))[0] != batch:
                # El primer evento del grupo en este lote: el lote se calculó con lo que había hasta aquí
                snapshots[name][group] = (batch, current)
        if event["tipo_evento"] == "encuentro":
            fresh = difficulty(current)
            decisions[fresh] += 1
            for name, period in PERIODS.items():
                _, stale = snapshots[name][group]
                result[name]["retraso"].append(minute - minute // period * period)
                if difficulty(stale) != fresh:
                    result[name]["cambian"] += 1
                    result[name]["sin_datos"] += stale is None  # el lote se hizo antes de su primer evento
        calculator.add(event)
    return {"encuentros": sum(decisions.values()), "decisiones": dict(decisions), **result}


def measure_latency(speed: float) -> list[float]:
    """Envía el día a Kafka y mide, para cada evento, los milisegundos hasta tener las características."""
    from confluent_kafka import Consumer

    from comun.flujo import PARTITIONS, produce
    from comun.kafka import config, recreate_topic

    topic = "frescura"
    recreate_topic(topic, PARTITIONS)
    consumer = Consumer(config(**{"group.id": f"frescura-{uuid.uuid4().hex[:6]}", "auto.offset.reset": "earliest"}))
    consumer.subscribe([topic])
    deliveries = schedule(load_day())
    sender = threading.Thread(target=produce, args=(deliveries, topic, speed, 10**9))
    sender.start()
    calculator, latencies, received = FeatureCalculator(partitions=PARTITIONS), [], 0
    while received < len(deliveries):
        message = consumer.poll(1.0)
        if message is None or message.error():
            continue
        received += 1
        event = json.loads(message.value())
        if calculator.add(event, message.partition()) == NEW:
            calculator.features(event["grupo_id"])
            # La marca de tiempo del mensaje la pone el productor al enviarlo
            latencies.append(time.time() * 1000 - message.timestamp()[1])
    sender.join()
    consumer.close()
    return latencies


def main() -> None:
    parser = argparse.ArgumentParser(description="Frescura de las características: lotes frente a flujo.")
    parser.add_argument("--latencia", action="store_true", help="mide la latencia real con Kafka")
    parser.add_argument("--velocidad", type=float, default=240, help="velocidad del productor para --latencia")
    args = parser.parse_args()

    result = compare(load_day())
    total = result["encuentros"]
    shares = ", ".join(f"{k} {es(100 * v / total, 0)} %" for k, v in sorted(result["decisiones"].items()))
    print(f"{es(total)} encuentros del día por defecto. Con las características al día: {shares}\n")
    print("Si las características se calculan por lotes:")
    for name in PERIODS:
        r = result[name]
        print(f"  {name}: retraso medio {es(statistics.mean(r['retraso']), 1)} minutos de juego (máximo "
              f"{max(r['retraso'])}); cambian {es(r['cambian'])} decisiones ({es(100 * r['cambian'] / total, 1)} %), "
              f"{es(r['sin_datos'])} de ellas porque el grupo aún no tenía datos")
    print("  en flujo: el retraso es lo que tarda el evento en llegar y procesarse; con --latencia lo mides")

    if args.latencia:
        latencies = sorted(measure_latency(args.velocidad))
        p = lambda q: latencies[min(len(latencies) - 1, int(q * len(latencies)))]  # noqa: E731
        print(f"\nLatencia real del flujo en tu equipo ({es(len(latencies))} eventos, velocidad {es(args.velocidad)}):")
        print(f"  mediana {es(p(0.5), 0)} ms, percentil 99 {es(p(0.99), 0)} ms, máximo {es(latencies[-1], 0)} ms")


if __name__ == "__main__":
    main()
