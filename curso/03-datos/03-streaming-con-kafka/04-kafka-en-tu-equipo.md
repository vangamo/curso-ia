---
id: 03-03-04
titulo: "Kafka en tu equipo"
parte: 03
modulo: 03
nivel: intermedio
tipo: herramienta
esencial: pendiente
prerrequisitos: [03-03-03, 02-04-08]
volatilidad: volatil
revisado: 2026-12
---

# Kafka en tu equipo

## Qué vas a aprender

- Qué versión de Kafka usa el curso, con qué imagen de Docker y qué necesita tu equipo.
- Cómo arrancar Kafka, crear un *topic*, escribir y leer mensajes con las herramientas de consola.
- Cómo se conecta un programa de Python, y cómo se añade Spark con su conector para las lecciones 09 y 12.

## La idea clave

Kafka se ejecuta en un contenedor de Docker con la versión fijada, igual en Windows, macOS y Linux, y
sin instalar Java en tu equipo. Un `compose.yaml` del curso arranca un *broker* que hace también de
controlador; los programas de Python se conectan a `127.0.0.1:9092`, y el contenedor de Spark, por la
red interna de Docker.

## Explicación

Los datos de esta lección se comprobaron el 14 de diciembre de 2026 en la página de descargas de Kafka
(`kafka.apache.org/community/downloads`), en su documentación y en Docker Hub. Kafka saca versiones
cada pocos meses: revísalas antes de empezar.

### Qué versión y qué imagen

La versión estable de Kafka es la **4.4.0**; el proyecto mantiene también la 4.3 y la 4.2. Pide Java 17,
21 o 25. El curso usa la **imagen oficial de Docker** del proyecto Apache, `apache/kafka`, con la
etiqueta `4.4.0`. Fíjala siempre: en esa fecha, la etiqueta `latest` todavía apuntaba a la 4.3.1. Hay
también una imagen `apache/kafka-native`, más ligera, compilada sin la máquina virtual de Java; el curso
usa la normal, que es la que corresponde a la documentación.

Todo está en
[`codigo/03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo/`](../../../codigo/03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo/):

| Fichero | Qué hace |
| --- | --- |
| `compose.yaml` | El servicio `kafka` y los perfiles opcionales: `spark`, `cluster`, `ui` y `rabbitmq` |
| `Dockerfile` | La imagen de Spark del Módulo 2 más el conector de Kafka, para las lecciones 09 y 12 |
| `primer_mensaje.py` | Un programa que escribe un mensaje y lo lee, para comprobar la conexión desde Python |

El cliente de Python es `confluent-kafka`, que ya está en el proyecto de uv del curso (`uv sync
--inexact` desde `codigo/` si aún no lo tienes). Por dentro usa librdkafka, una biblioteca en C muy
rápida, y tiene paquetes listos para Windows, macOS y Linux. Hay otras alternativas, como `kafka-python`
o `aiokafka`; el curso usa la de Confluent porque es la más mantenida y la que más se usa en empresas.

### Qué necesitas

| Recurso | Cuánto |
| --- | --- |
| Docker | Docker Desktop (Windows y macOS) o Docker Engine (Linux), como en la [Parte II](../../02-bases-tecnicas/04-docker-y-entornos-reproducibles/README.md) |
| Disco | 705 MB para la imagen de Kafka (240 MB de descarga). Para las lecciones 09 y 12, la imagen de Spark del Módulo 2 con el conector: 2,8 GB |
| Memoria | Kafka tiene 512 MB para Java y un límite de 1 GB; en reposo usa unos 400 MB. Con Spark trabajando a la vez, entre los dos llegan a unos 2,1 GB |
| Tiempo | Unos 10 segundos para arrancar, más la descarga la primera vez |

Con 8 GB de RAM caben Kafka, Spark, el navegador y el editor, pero no mucho más. Si en la práctica de la
lección 12 tu equipo va justo, cierra lo que no uses: en el equipo de referencia, con varias
aplicaciones abiertas, la primera ejecución se quedó sin memoria.

### Arrancar Kafka

Desde la carpeta de la lección:

```bash
cd codigo/03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo
docker compose up -d
```

Arranca un *broker* en modo KRaft: el mismo proceso es *broker* y controlador, sin ZooKeeper. Los
mensajes se guardan en un volumen de Docker, así que sobreviven si paras el contenedor. Para pararlo:

```bash
docker compose down        # para Kafka; los mensajes se quedan en el volumen
docker compose down -v     # para Kafka y borra los mensajes
```

Si el puerto 9092 está ocupado, elige otro con la variable `KAFKA_PORT`, por ejemplo en un fichero
`.env` de esta carpeta.

### La consola: crear, escribir, leer y describir

Kafka trae herramientas de línea de órdenes, escritas en Java, en `/opt/kafka/bin/` dentro del
contenedor. Las ejecutas con `docker compose exec`. Crea un *topic* de tres particiones:

```bash
docker compose exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 \
    --create --topic prueba --partitions 3
```

```text
Created topic prueba.
```

> **Si usas Git Bash en Windows:** convierte las rutas que empiezan por `/` en rutas de Windows, y la
> orden falla con `no such file or directory`. Ejecuta antes `export MSYS_NO_PATHCONV=1`, o usa
> PowerShell.

Escribe tres mensajes con el productor de consola. Cada línea que escribes es un mensaje; termina con
Ctrl+C:

```bash
docker compose exec kafka /opt/kafka/bin/kafka-console-producer.sh --bootstrap-server localhost:9092 \
    --topic prueba
>hola
>que tal
>adios
```

Léelos con el consumidor de consola, desde el principio, mostrando la partición y el *offset* de cada
uno. También termina con Ctrl+C:

```bash
docker compose exec kafka /opt/kafka/bin/kafka-console-consumer.sh --bootstrap-server localhost:9092 \
    --topic prueba --from-beginning \
    --formatter-property print.partition=true --formatter-property print.offset=true
```

```text
Partition:1	Offset:0	hola
Partition:1	Offset:1	que tal
Partition:1	Offset:2	adios
Processed a total of 3 messages
```

Los tres mensajes cayeron en la misma partición, aunque el *topic* tiene tres: sin clave, el productor
los junta en un lote y manda el lote entero a una partición. En tu equipo puede ser otra. Lo verás con
detalle en la lección 05. Puede que el consumidor te avise de que el nuevo protocolo de reparto de los
grupos (KIP-848) está listo: lo usarás en la lección 06.

Por último, describe el *topic*:

```bash
docker compose exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 \
    --describe --topic prueba
```

```text
Topic: prueba	PartitionCount: 3	ReplicationFactor: 1	Configs: min.insync.replicas=1
	Topic: prueba	Partition: 0	Leader: 1	Replicas: 1	Isr: 1
	Topic: prueba	Partition: 1	Leader: 1	Replicas: 1	Isr: 1
	Topic: prueba	Partition: 2	Leader: 1	Replicas: 1	Isr: 1
```

Tres particiones, todas con el *broker* 1 como líder y una sola réplica: es lo que da un *broker*. El
"Pruébalo" de la [lección 03](03-la-arquitectura-de-kafka.md) arranca tres.

### Desde Python

El programa `primer_mensaje.py` escribe un mensaje con un productor y lo lee con un consumidor. Desde
`codigo/`:

```bash
uv run python 03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo/primer_mensaje.py
```

```text
Conectando con Kafka en 127.0.0.1:9092
Enviado y leído: «Hola desde Confluencia (660212)» (partición 2, offset 0)
```

Los programas del módulo se conectan a `127.0.0.1:9092`, y no a `localhost:9092`. En Windows,
`localhost` puede resolverse primero como la dirección IPv6 `::1`, a la que Kafka no escucha, y el
cliente tarda dos segundos en probar la siguiente. La dirección está en `codigo/comun/kafka.py`, que
usan todos los programas; si cambiaste el puerto, cámbiala con la variable de entorno
`KAFKA_BOOTSTRAP`.

### Spark con el conector de Kafka

Spark no trae de serie lo necesario para leer de Kafka: hace falta su conector,
`spark-sql-kafka-0-10`, y tres bibliotecas de las que depende. El `Dockerfile` de la carpeta parte de
la imagen `bestiario-spark:local` del Módulo 2, descarga esas cuatro piezas de Maven Central al
construir la imagen y comprueba su suma de verificación. Así no hace falta red al ejecutar. Si no
tienes la imagen del Módulo 2, constrúyela antes con `docker compose up -d --build` en la carpeta de
[Spark en tu equipo](../02-big-data-hadoop-y-spark/05-spark-en-tu-equipo.md). Después:

```bash
docker compose --profile spark up -d --build
```

El contenedor `spark` está en la misma red que Kafka y lo encuentra en `kafka:19092`. Igual que en el
Módulo 2, los programas se lanzan con `docker compose exec spark python <programa>`, con rutas desde
`codigo/`.

### Una interfaz web, opcional

Si prefieres ver los *topics*, sus mensajes y los grupos de consumidores en el navegador, el perfil
`ui` arranca Kafka UI (de kafbat, licencia Apache 2.0, unos 275 MB de memoria):

```bash
docker compose --profile ui up -d
```

Queda en [http://localhost:8085](http://localhost:8085). Hay alternativas parecidas, como AKHQ o
Redpanda Console. Para el curso no hace falta: todo se ve con la consola y con los programas.

### Instalar Kafka sin Docker

Se puede, y en un servidor es lo normal. Lo que haría falta:

- **Java** 17 o posterior.
- **El paquete de Kafka**, un `.tgz` de la página de descargas, descomprimido en una carpeta.
- **Preparar el almacenamiento** una vez, con un identificador de clúster:
  `kafka-storage.sh random-uuid` y `kafka-storage.sh format`, que crea la carpeta de datos.
- **Arrancarlo** con `kafka-server-start.sh` y su fichero de configuración.

El curso no lo guía paso a paso porque Kafka está pensado para Linux (en Windows, lo razonable es WSL)
y porque cada sistema tiene su Java. Con Docker, el entorno es el mismo para todos. En producción, además,
hay quien lo despliega en Kubernetes con un operador como Strimzi, o lo contrata como servicio
gestionado: lo verás en la lección 10.

## Ejemplos

### En el proyecto conductor

Todo el módulo usa este Kafka: el productor de partidas escribe en el *topic* `partidas`, los
programas de las lecciones 05 a 08 lo leen desde Python, y en la 09 y la 12 lo lee también Spark desde
su contenedor. Al terminar cada sesión, `docker compose down` libera la memoria, y los *topics* siguen
ahí la próxima vez.

### En el mundo real

Un equipo de desarrollo usa un `compose.yaml` como este para que cada programador tenga su propio Kafka
en el portátil, con la misma versión que producción. Las pruebas automáticas arrancan otro igual en
cada ejecución. En producción, el mismo código se conecta a un clúster de tres o más *brokers*, solo
cambiando la dirección de conexión.

### Contraejemplo o caso límite

Una persona descarga la imagen `apache/kafka:latest` sin fijar la versión. Meses después, la vuelve a
descargar en otro equipo y le llega otra versión, con opciones de consola que han cambiado de nombre:
sus notas ya no funcionan. Fijar la etiqueta evita esa sorpresa.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa Kafka en Docker para aprender, desarrollar y probar: arranca en segundos y no ensucia tu equipo.
- Fija la versión de la imagen, la misma que uses en producción.
- Usa la consola para comprobar rápido qué hay en un *topic*, y la interfaz web si te resulta más cómoda.

**Cuándo no:**

- No uses un *broker* en un contenedor como sistema de producción: no tiene réplicas.
- No lo instales sin Docker en Windows: usa WSL o un contenedor.
- No lo dejes encendido si no lo usas: ocupa unos 400 MB de memoria.

## Resumen

- El curso usa Kafka 4.4.0 con la imagen oficial `apache/kafka:4.4.0`, sin instalar Java.
- `docker compose up -d` arranca un *broker* en modo KRaft; los mensajes se guardan en un volumen.
- Las herramientas de consola crean, escriben, leen y describen *topics*.
- Los programas de Python se conectan a `127.0.0.1:9092` con `confluent-kafka`.
- Spark, con su conector, arranca con el perfil `spark` y encuentra a Kafka en `kafka:19092`.

## Siguiente lección

[Productores](05-productores.md)
