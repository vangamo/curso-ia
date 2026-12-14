---
id: 03-03-10
titulo: "Las plataformas de streaming hoy"
parte: 03
modulo: 03
nivel: intermedio
tipo: herramienta
esencial: pendiente
prerrequisitos: [03-03-04, 03-03-09]
volatilidad: volatil
revisado: 2026-12
---

# Las plataformas de streaming hoy

## Qué vas a aprender

- Qué plataformas de mensajería y qué motores de procesamiento de flujos hay, de código abierto y
  gestionados, con su licencia y su forma de pago.
- Cómo se contratan y cómo se trabaja con los servicios gestionados de Kafka, y cuáles se pueden probar
  gratis.
- Cuándo una cola como RabbitMQ encaja mejor que Kafka, y cómo se han acercado los dos.

## La idea clave

El *streaming* tiene dos piezas: la **plataforma de mensajería**, que guarda y reparte los eventos, y el
**motor de procesamiento**, que calcula con ellos. Kafka domina la primera y casi todos los servicios
gestionados hablan su protocolo, así que lo aprendido en este módulo sirve en cualquiera. En la segunda
hay más variedad: Spark, Flink, Kafka Streams y motores de SQL sobre flujos.

## Explicación

Los datos de esta lección se comprobaron el 14 de diciembre de 2026 en las páginas oficiales de cada
producto, y la demanda, en ITJobsWatch (ofertas fijas en el Reino Unido, seis meses hasta esa fecha).
Las versiones, los precios y los planes gratuitos cambian a menudo: antes de decidir, revisa la fuente.

### Mensajería: código abierto

| Plataforma | Licencia | Cómo se instala | Cómo se usa |
| --- | --- | --- | --- |
| Apache Kafka 4.4 | Apache 2.0 | Contenedor, como en la lección 04, o paquete con Java | Clientes en Java, Python, Go y casi cualquier lenguaje |
| Confluent Platform | Kafka más piezas propias (registro de esquemas, conectores, ksqlDB) con la Confluent Community License; las de empresa, con suscripción | Paquete o Kubernetes; gratis con un *broker*, o 30 días con los que quieras | El protocolo de Kafka |
| Redpanda 26.3 | Licencia propia de la edición comunitaria: gratis hasta 50 núcleos, sin poder venderlo como servicio | Un solo binario en C++, sin Java; contenedor | El protocolo de Kafka: los mismos clientes |
| Apache Pulsar 5.0 | Apache 2.0 | Varios procesos: *brokers* y almacenamiento aparte (BookKeeper) | Su propio protocolo y clientes |
| [RabbitMQ](../../glosario.md#r) 4.4 | MPL 2.0 | Contenedor o paquete | AMQP 0-9-1 y 1.0, MQTT; sus *streams*, con su propio protocolo |

Confluent es la empresa que fundaron los creadores de Kafka, y desde marzo de 2026 pertenece a IBM.
Redpanda y Pulsar se presentan como alternativas a Kafka: el primero, más sencillo de operar y
compatible con sus clientes; el segundo, con el almacenamiento separado de los *brokers* y muchos
inquilinos en un clúster.

### Mensajería: servicios gestionados

| Servicio | Qué es | Cómo se paga | Uso gratuito |
| --- | --- | --- | --- |
| Confluent Cloud | Kafka de Confluent, en AWS, Azure o Google Cloud | Por tipo de clúster (Basic, Standard, Enterprise, Freight, Dedicated) y por uso | Prueba con créditos, pero pide un medio de pago |
| Amazon MSK | Kafka en AWS | Por hora de *broker* y almacenamiento; en *serverless*, por hora de clúster, partición y GB | Nivel gratuito general de AWS |
| Azure Event Hubs | Servicio propio de Azure que acepta el protocolo de Kafka desde el nivel Standard | Por unidades de capacidad y hora | Crédito de bienvenida de Azure |
| Google Cloud Managed Service for Apache Kafka | Kafka en Google Cloud | Por vCPU y memoria, desde 3 vCPU, más almacenamiento | Crédito de bienvenida de Google Cloud |
| Aiven for Apache Kafka | Kafka en la nube que elijas | Por plan mensual: desde 35 $ el de desarrollo | Plan gratuito sin tarjeta, con límites |
| Redpanda Cloud | Redpanda gestionado | *Serverless* por uso; o compromiso anual | Prueba con créditos |
| Amazon Kinesis Data Streams | Servicio propio de AWS, con su propia API | Por GB escrito y leído, o por *shard* y hora | No |
| Google Cloud Pub/Sub | Servicio propio de Google, más cerca de una cola | 40 $ por TiB transferido | 10 GiB al mes |

Kinesis y Pub/Sub no hablan el protocolo de Kafka: un programa escrito para Kafka hay que adaptarlo.
Los demás, sí: el código de este módulo funciona cambiando la dirección y las credenciales en
`codigo/comun/kafka.py`.

### Motores de procesamiento

| Motor | Licencia | Cómo funciona | Cómo se usa |
| --- | --- | --- | --- |
| Spark Structured Streaming (Spark 4.3) | Apache 2.0 | Microlotes; desde Spark 4.3, un modo en tiempo real que baja a unos 100 ms | Python, SQL, Scala y Java |
| Apache Flink 2.3 | Apache 2.0 | Evento a evento, con estado grande y tiempo de evento muy fino | Java, SQL y Python |
| Kafka Streams | Apache 2.0, viene con Kafka | Una biblioteca dentro de tu programa, sin clúster aparte; lee y escribe en Kafka | Java (no tiene API oficial en Python) |
| ksqlDB | Confluent Community License | SQL sobre *topics* de Kafka, sobre Kafka Streams | SQL |
| RisingWave 3.1 | Apache 2.0 | Base de datos de *streaming*: vistas en SQL que se actualizan solas | SQL, con el protocolo de PostgreSQL |
| Materialize | BSL 1.1 (pasa a Apache 2.0 a los 4 años); gratis en un nodo | Como RisingWave | SQL, con el protocolo de PostgreSQL |

Los servicios gestionados son los de siempre: Databricks para Spark (sus *pipelines* declarativos
cubren lotes y flujos), Amazon Managed Service for Apache Flink (0,11 $ por KPU y hora en Virginia; una
KPU es 1 vCPU y 4 GB), Confluent Cloud para Flink (0,21 $ por CFU y hora, solo lo que usa cada consulta),
y RisingWave y Materialize con su propia nube.

### Cómo se contratan y cómo se trabaja con ellos

Como los almacenes de datos del Módulo 1: se crea una cuenta, se elige la nube y la región, y se paga
por uso o con un compromiso anual. El trabajo diario cambia menos de lo que parece:

- **Creas el clúster y los *topics*** en la consola web del servicio, con su herramienta de línea de
  órdenes o con Terraform. Cuántas particiones, cuánta retención y cuánto caudal se eligen al crear,
  y de eso depende el precio.
- **Tus programas se conectan con TLS y credenciales.** En lugar de `127.0.0.1:9092`, una dirección del
  servicio, más un usuario y contraseña (SASL) o certificados. Es lo que añade `comun/kafka.py` cuando
  activas la nube, como verás en la práctica.
- **Vigilas el retraso de los grupos y el caudal** en los paneles del servicio, y pones alertas de gasto.
  En Kafka gestionado, lo caro suele ser la red (los GB que entran y salen) y la retención.

### Cola y registro se acercan

En la [lección 02](02-eventos-y-el-registro-de-solo-anexado.md) viste la diferencia: en una
[cola de mensajes](../../glosario.md#c), el mensaje confirmado desaparece; en un registro, se queda, y
cada grupo lleva su posición. Los productos llevan años acercándose:

- **RabbitMQ añadió los *streams***, un registro de solo anexado que se puede leer muchas veces, para
  los casos en que hace falta releer.
- **Kafka añadió las colas.** Los ***share groups*** (grupos compartidos), listos para producción desde
  Kafka 4.2, dejan que varios consumidores lean a la vez de la misma partición y confirmen cada mensaje
  por separado, con reintentos y un recuento de entregas, como en una cola. A cambio, se pierde el orden
  dentro de la partición.

Aun así, cada uno sigue siendo mejor en lo suyo. RabbitMQ, para repartir trabajos entre *workers*, con
prioridades, rutas por tipo de mensaje y mensajes apartados tras varios fallos. Kafka, para guardar
eventos, releerlos y tener muchos consumidores independientes.

### Pruébalo: una cola y un registro (opcional, unos 10 minutos)

El perfil `rabbitmq` del `compose.yaml` de la lección 04 arranca RabbitMQ 4.4.1 con su consola web, una
imagen de 291 MB que usa unos 106 MB de memoria. Desde la carpeta de la lección 04:

```bash
docker compose --profile rabbitmq up -d rabbitmq
docker compose logs -f rabbitmq     # espera a ver "Server startup complete", y sal con Ctrl+C
```

Tarda unos 30 segundos en aceptar conexiones. Después, con Kafka encendido, desde `codigo/`:

```bash
uv run python 03-datos/03-streaming-con-kafka/10-las-plataformas-de-streaming-hoy/cola_y_registro.py
```

```text
Enviados 5 trabajos a la cola de RabbitMQ y al topic de Kafka

Lector A:
  cola:     5 mensajes
  registro: 5 mensajes
Lector B:
  cola:     0 mensajes
  registro: 5 mensajes

Quedan en la cola: 0. En el topic siguen los 5, para quien quiera leerlos.
```

El programa,
[`cola_y_registro.py`](../../../codigo/03-datos/03-streaming-con-kafka/10-las-plataformas-de-streaming-hoy/cola_y_registro.py),
envía cinco trabajos a los dos y los lee con dos lectores. En la cola, el lector A confirma los cinco y
el B no encuentra nada. En Kafka, cada lector es un grupo de consumidores, y los dos leen los cinco. En
la consola web de RabbitMQ ([http://localhost:15672](http://localhost:15672), usuario y contraseña
`guest`) verás la cola `trabajos` vacía. Para quitar RabbitMQ:

```bash
docker compose rm -sf rabbitmq
```

### Probar Kafka en la nube sin pagar

Se comprobó qué servicio de Kafka se puede usar gratis y sin dar una tarjeta:

- **Confluent Cloud** no: pide un medio de pago para crear cualquier cosa, también en la prueba.
- **Aiven** sí: un plan gratuito sin tarjeta y sin límite de tiempo, uno por organización, con hasta 5
  *topics* de 2 particiones, 250 KiB/s, 3 días de retención y sin garantía de servicio. Se apaga solo si
  no se usa.
- **Redpanda Cloud** da una prueba de 30 días sin tarjeta; después, el clúster se suspende.

La práctica de la lección 12 cabe en el plan gratuito de Aiven (a velocidad 120 necesita unos 45 KiB/s
de media), y lo ofrece como camino opcional.

### Cómo elegir

En las ofertas, Kafka gana con claridad: 591 ofertas lo citaban, frente a 166 de RabbitMQ, 58 de
Kinesis, 20 de Amazon MSK y 2 de Pulsar. Y en el 63 % de las de RabbitMQ también se pedía Kafka. En
procesamiento, Spark aparece en 246 y Flink en 32: Flink es el motor de referencia para *streaming*
con mucho estado, pero se pide mucho menos, y casi siempre junto a Kafka y a Spark. Por eso el módulo
usa Kafka y Spark, que ya tenías del Módulo 2. Para elegir en un proyecto:

- **¿Hace falta releer, o varios consumidores independientes?** Un registro: Kafka o un compatible.
  ¿Solo repartir trabajos? Una cola: RabbitMQ, o los *share groups* si ya tienes Kafka.
- **¿Tu equipo opera servidores?** Si no, un servicio gestionado. Si ya estás en una nube, el suyo
  (MSK, Event Hubs, el de Google) simplifica la red y la factura.
- **¿Qué latencia y cuánto estado?** Segundos y equipo que ya usa Spark: Spark. Milisegundos o estado
  enorme: Flink. Kafka a Kafka, en Java, sin clúster: Kafka Streams. Vistas en SQL: RisingWave o
  Materialize.

## Ejemplos

### En el proyecto conductor

Si un día *El Bestiario* pasara a producción, lo natural sería Kafka gestionado en la misma nube que el
almacén de datos del Módulo 1, y Spark en Databricks, el que probaste en el Módulo 2. El código del
módulo no cambiaría: solo la dirección, las credenciales y las rutas.

### En el mundo real

Una empresa de logística usa RabbitMQ para repartir entre *workers* el cálculo de rutas, con prioridad
para los envíos urgentes, y Kafka para el historial de posiciones de sus camiones, que leen el panel en
vivo, el sistema de alertas y el equipo de datos. Cada uno hace lo suyo.

### Contraejemplo o caso límite

Un equipo pequeño monta un clúster de Pulsar porque leyó que escala mejor que Kafka. Necesita sus
*brokers*, BookKeeper y su coordinación, y nadie en la empresa lo conoce: no encuentra a quién
contratar, y sus clientes en Python están menos cuidados. Para su volumen, un Kafka gestionado
habría bastado.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Elige Kafka, o un servicio que hable su protocolo, para guardar y repartir eventos: es lo más pedido
  y lo más portable.
- Elige un servicio gestionado si nadie en tu equipo va a operar el clúster.
- Usa una cola como RabbitMQ para repartir trabajos con prioridades y reintentos.

**Cuándo no:**

- No elijas un servicio con API propia (Kinesis, Pub/Sub) si quieres poder cambiar de nube sin
  reescribir.
- No montes Flink para lo que resuelve Spark, si ya usas Spark y unos segundos bastan.
- No te fíes de una prueba gratuita para algo que debe seguir funcionando: lee qué pasa al terminar.

## Resumen

- Mensajería: Kafka y sus compatibles (Confluent, Redpanda, MSK, Event Hubs, Aiven), Pulsar, RabbitMQ, y
  servicios con API propia como Kinesis y Pub/Sub.
- Procesamiento: Spark, Flink, Kafka Streams y motores de SQL sobre flujos como RisingWave o Materialize.
- Kafka es con diferencia lo más pedido; Flink, mucho menos que Spark, y casi siempre junto a ellos.
- Las colas y los registros se acercan: RabbitMQ tiene *streams*, y Kafka, *share groups*.
- Aiven tiene un plan gratuito sin tarjeta en el que cabe la práctica de la lección 12.

## Siguiente lección

[El streaming en los sistemas de IA](11-el-streaming-en-los-sistemas-de-ia.md)
