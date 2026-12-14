"""Comprueba la práctica 12 (Parte III, Módulo 3).

1. Lee el topic "caracteristicas-grupos" hasta el final y se queda con el último valor de cada grupo.
   Calcula las mismas características por lotes, con las mismas funciones, sobre el día "verdadero"
   que escribió el productor (--escribir-verdad). Deben coincidir grupo a grupo.
2. Lee el topic "alertas": solo deben nombrar la criatura del parche, desde la hora del parche.
3. Compara los totales con referencia.json.

Desde codigo/, cuando el productor, el consumidor y el trabajo de alertas han terminado:

    uv run python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/comprueba.py
"""

import argparse
import json
import uuid
from pathlib import Path

from confluent_kafka import Consumer, TopicPartition

from comun.caracteristicas import batch_features
from comun.flujo import PATCH_CREATURE, PATCH_HOUR, read_truth, truth_path
from comun.formato import es
from comun.kafka import config

FEATURES_TOPIC = "caracteristicas-grupos"
ALERTS_TOPIC = "alertas"
REFERENCE_PATH = Path(__file__).with_name("referencia.json")


def read_topic(topic: str) -> list[tuple[str, dict]]:
    """Todos los mensajes del topic, de principio a fin: (clave, valor)."""
    consumer = Consumer(config(**{"group.id": f"comprueba-{uuid.uuid4().hex[:6]}", "auto.offset.reset": "earliest"}))
    partitions = consumer.list_topics(topic, timeout=10).topics[topic].partitions
    ends = {p: consumer.get_watermark_offsets(TopicPartition(topic, p), timeout=10)[1] for p in partitions}
    consumer.assign([TopicPartition(topic, p, 0) for p in partitions])
    messages, done = [], {p for p, end in ends.items() if end == 0}
    while len(done) < len(ends):
        message = consumer.poll(5.0)
        if message is None:
            break
        if message.error():
            continue
        messages.append((message.key().decode(), json.loads(message.value())))
        if message.offset() + 1 >= ends[message.partition()]:
            done.add(message.partition())
    consumer.close()
    return messages


def summary(features: dict[str, dict], alerts: list[dict]) -> dict:
    """Los totales que se comparan con la referencia."""
    return {
        "grupos": len(features),
        "encuentros": sum(f["encuentros"] for f in features.values()),
        "victorias": sum(f["victorias"] for f in features.values()),
        "grupos_con_racha_de_derrotas_de_5_o_mas": sum(f["racha_derrotas"] >= 5 for f in features.values()),
        "alertas": [f"{a['criatura_id']} {a['hora']}" for a in alerts],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Comprueba la práctica 12.")
    parser.add_argument("--sin-parche", action="store_true", help="el productor se ejecutó sin --parche")
    parser.add_argument("--sin-alertas", action="store_true", help="no comprueba las alertas (camino B)")
    parser.add_argument("--criatura", default=PATCH_CREATURE, help="la criatura del parche (con tu propio catálogo)")
    parser.add_argument("--escribir-referencia", action="store_true",
                        help="guarda estos totales como referencia (con tu propio catálogo)")
    args = parser.parse_args()
    patch = not args.sin_parche
    ok = True

    live = {key: value for key, value in read_topic(FEATURES_TOPIC)}  # el último valor de cada grupo gana
    batch = batch_features(read_truth(truth_path(patch=patch)))
    different = sorted(g for g in set(live) | set(batch) if live.get(g) != batch.get(g))
    print(f"Características: {es(len(live))} grupos en el topic, {es(len(batch))} por lotes")
    if different:
        ok = False
        print(f"  NO coinciden {es(len(different))} grupos; el primero, {different[0]}:")
        print(f"    en vivo:   {live.get(different[0])}\n    por lotes: {batch.get(different[0])}")
    else:
        print("  Coinciden grupo a grupo.")

    # Una alerta podría llegar dos veces si el trabajo se reinicia: nos quedamos con una de cada
    alerts = [] if args.sin_alertas else sorted(
        {(a["hora"], a["criatura_id"]): a for _, a in read_topic(ALERTS_TOPIC)}.values(),
        key=lambda a: (a["hora"], a["criatura_id"]),
    )
    if not args.sin_alertas:
        print(f"Alertas: {len(alerts)}")
    for a in alerts:
        print(f"  {a['criatura_id']}, {a['hora']}: {es(a['victorias'])} victorias de {es(a['encuentros'])}; z = {es(a['z'], 2)}")
    wrong = [a for a in alerts if a["criatura_id"] != args.criatura or int(a["hora"][:2]) < PATCH_HOUR]
    if args.sin_alertas:
        pass
    elif wrong or (patch and not alerts):
        ok = False
        print(f"  NO: las alertas deben ser solo de {args.criatura}, desde las {PATCH_HOUR}:00")
    elif patch:
        print(f"  Solo de {args.criatura}, desde las {PATCH_HOUR}:00.")

    totals = summary(live, alerts)
    key = "con_parche" if patch else "sin_parche"
    if args.escribir_referencia:
        if not ok:
            raise SystemExit("No se guarda la referencia: antes tiene que salir todo bien.")
        if args.sin_alertas:
            raise SystemExit("La referencia se escribe con las alertas: hazlo en el camino A.")
        stored = json.loads(REFERENCE_PATH.read_text(encoding="utf-8"))
        stored[key] = totals
        REFERENCE_PATH.write_text(json.dumps(stored, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Referencia guardada en {REFERENCE_PATH.name} ({key}).")
        raise SystemExit(0)
    reference = json.loads(REFERENCE_PATH.read_text(encoding="utf-8"))[key]
    if args.sin_alertas:
        reference = {k: v for k, v in reference.items() if k != "alertas"}
        totals.pop("alertas")
    differences = [f"{k}: esperado {reference.get(k)}, obtenido {totals.get(k)}"
                   for k in sorted(set(reference) | set(totals)) if reference.get(k) != totals.get(k)]
    if differences:
        ok = False
        print("No coincide con la referencia:\n  " + "\n  ".join(differences))
    else:
        print("Coincide con la referencia.")
    print("Todo bien." if ok else "Algo no cuadra: revisa los pasos de la práctica.")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
