"""Prepara la práctica 12: los topics vacíos y sin puntos de control de ejecuciones anteriores.

Desde codigo/, con Kafka en marcha (lección 04):

    uv run python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/preparar.py

En el camino B, con un Kafka en la nube que admite pocas particiones, indica cuántas (--particiones 2).
"""

import argparse
import shutil

from confluent_kafka import KafkaException

from comun.flujo import PARTITIONS, STREAM_DIR, TOPIC
from comun.kafka import recreate_topic

FEATURES_TOPIC = "caracteristicas-grupos"
ALERTS_TOPIC = "alertas"


def prepare(partitions: int = PARTITIONS, alerts: bool = True) -> None:
    recreate_topic(TOPIC, partitions)
    # Compactado: Kafka acaba guardando solo el último mensaje de cada clave, el último valor de cada grupo
    try:
        recreate_topic(FEATURES_TOPIC, partitions, **{"cleanup.policy": "compact"})
    except KafkaException as error:
        # Algún servicio en la nube no deja elegir la política de limpieza en su plan gratuito
        print(f"No se pudo crear {FEATURES_TOPIC} compactado ({error}); se crea normal")
        recreate_topic(FEATURES_TOPIC, partitions)
    if alerts:
        recreate_topic(ALERTS_TOPIC, 1)
    # Sin los puntos de control, el trabajo de alertas empieza a leer desde el principio
    shutil.rmtree(STREAM_DIR / "puntos-de-control" / "alertas", ignore_errors=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepara los topics de la práctica 12.")
    parser.add_argument("--particiones", type=int, default=PARTITIONS)
    parser.add_argument("--sin-alertas", action="store_true", help="sin el topic de alertas (camino B)")
    args = parser.parse_args()
    prepare(args.particiones, alerts=not args.sin_alertas)
    alerts = "" if args.sin_alertas else f" y {ALERTS_TOPIC} (1)"
    print(f"Topics listos, vacíos: {TOPIC} y {FEATURES_TOPIC} ({args.particiones} particiones){alerts}")


if __name__ == "__main__":
    main()
