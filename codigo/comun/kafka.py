"""Conexión a Kafka para los programas del Módulo 3 de la Parte III.

Desde tu equipo, Kafka está en 127.0.0.1:9092 (lección 03-03-04). Desde el contenedor de Spark, en
kafka:19092: el compose.yaml lo pone en la variable de entorno KAFKA_BOOTSTRAP. Si cambiaste el
puerto, cambia esa variable.

Para usar un Kafka en la nube (el camino B de la práctica 03-03-12), pon sus datos de conexión en
codigo/.env con el prefijo KAFKA_NUBE_ y, en la terminal donde lo quieras usar, define
KAFKA_USAR_NUBE=1. Sin esa variable, los programas siguen usando el Kafka de tu equipo, aunque el
.env tenga los datos de la nube:

    KAFKA_NUBE_BOOTSTRAP=servidor:puerto
    KAFKA_NUBE_SECURITY_PROTOCOL=SSL             # o SASL_SSL, con usuario y contraseña
    KAFKA_NUBE_SSL_CA=ruta/a/ca.pem
    KAFKA_NUBE_SSL_CERT=ruta/a/service.cert      # con SSL: el certificado del cliente
    KAFKA_NUBE_SSL_KEY=ruta/a/service.key        # y su clave
    KAFKA_NUBE_SASL_MECHANISM=SCRAM-SHA-256      # con SASL_SSL
    KAFKA_NUBE_SASL_USERNAME=...
    KAFKA_NUBE_SASL_PASSWORD=...
"""

import os
import time
from pathlib import Path

from confluent_kafka.admin import AdminClient, NewTopic
from dotenv import load_dotenv

# Carga codigo/.env si existe. Las variables ya definidas en el entorno mandan.
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

USE_CLOUD = os.environ.get("KAFKA_USAR_NUBE") == "1"
BOOTSTRAP = os.environ["KAFKA_NUBE_BOOTSTRAP"] if USE_CLOUD else os.environ.get("KAFKA_BOOTSTRAP") or "127.0.0.1:9092"

# Variable de entorno (sin el prefijo KAFKA_NUBE_) -> opción del cliente de Kafka (librdkafka)
CLOUD_SETTINGS = {
    "SECURITY_PROTOCOL": "security.protocol",
    "SSL_CA": "ssl.ca.location",
    "SSL_CERT": "ssl.certificate.location",
    "SSL_KEY": "ssl.key.location",
    "SASL_MECHANISM": "sasl.mechanism",
    "SASL_USERNAME": "sasl.username",
    "SASL_PASSWORD": "sasl.password",
}


def config(**extra) -> dict:
    """La configuración de un productor, un consumidor o un cliente de administración."""
    settings = {"bootstrap.servers": BOOTSTRAP}
    if USE_CLOUD:
        for variable, option in CLOUD_SETTINGS.items():
            if value := os.environ.get(f"KAFKA_NUBE_{variable}"):
                settings[option] = value
    return {**settings, **extra}


def recreate_topic(name: str, partitions: int = 3, **topic_config: str) -> None:
    """Borra el topic si existe y lo crea vacío, para que cada ejecución empiece de cero."""
    # Solo los errores en el registro: al borrar un topic, el broker cierra conexiones y librdkafka
    # lo cuenta con avisos que no indican ningún problema
    admin = AdminClient(config(log_level=3))
    if name in admin.list_topics(timeout=10).topics:
        admin.delete_topics([name])[name].result()
        # El borrado termina en segundo plano: esperamos a que desaparezca
        while name in admin.list_topics(timeout=10).topics:
            time.sleep(0.2)
    while True:
        try:
            # Réplicas: las que el broker tenga por defecto (1 en tu equipo; más en un clúster o en la nube)
            topic = NewTopic(name, num_partitions=partitions, replication_factor=-1, config=topic_config)
            admin.create_topics([topic])[name].result()
            return
        except Exception as error:  # el broker aún está terminando de borrarlo
            if "TOPIC_ALREADY_EXISTS" not in str(error) and "marked for deletion" not in str(error):
                raise
            time.sleep(0.5)
