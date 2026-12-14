---
id: 03-03-03
titulo: "La arquitectura de Kafka"
parte: 03
modulo: 03
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-03-02]
volatilidad: estable
revisado: 2026-12
---

# La arquitectura de Kafka

## Qué vas a aprender

- Qué son un *broker*, un *topic* y una partición, y cómo se reparten los mensajes entre particiones.
- Cómo las réplicas y el líder de cada partición evitan perder datos cuando falla una máquina.
- Qué hace el controlador, qué es KRaft y cómo decide Kafka cuánto tiempo guarda los mensajes.

## La idea clave

[Kafka](../../glosario.md#k) es un registro de solo anexado repartido entre varias máquinas. Cada
[*topic*](../../glosario.md#t) es un registro con nombre, dividido en
[particiones](../../glosario.md#p) para que quepa en varias máquinas y se pueda leer en paralelo. Cada
partición se copia en varios [*brokers*](../../glosario.md#b), y uno de ellos, el
[líder](../../glosario.md#l), atiende las lecturas y escrituras. Si el líder cae, otra copia toma su
puesto.

## Explicación

### De un registro a muchos

El registro de la lección anterior tiene un problema: vive en una máquina. Si los eventos llegan más
deprisa de lo que ese disco escribe, o ocupan más de lo que cabe, o la máquina se rompe, se acabó.
Kafka nació en LinkedIn en 2010 para resolver eso: mover miles de millones de eventos al día entre
cientos de sistemas. Hoy es un proyecto de la fundación Apache, con licencia Apache 2.0, y el estándar
de facto para guardar y mover eventos.

Su solución es la del Módulo 2: repartir. Los mismos principios que viste en
[Procesamiento distribuido](../02-big-data-hadoop-y-spark/02-procesamiento-distribuido.md) (trocear
los datos, copiar cada trozo y coordinar quién hace qué) aplicados a un registro.

### *Brokers*, *topics* y particiones

- ***Broker*.** Cada servidor de Kafka. Guarda datos en su disco y atiende a
  quienes escriben y leen. Un clúster de Kafka son varios *brokers*: tres en uno pequeño, cientos en
  uno grande.
- ***Topic*.** Un registro con nombre, para un tipo de evento: `partidas`,
  `pagos`, `clics`. Es lo que ven los programas: escriben en un *topic* y leen de un *topic*.
- **Partición.** Cada *topic* se divide en particiones, y cada partición es un registro de solo
  anexado independiente, con sus propios *offsets*, que empiezan en 0. El `partidas` del módulo tiene
  6. Las particiones de un *topic* se reparten entre los *brokers*: así un *topic* puede ser más grande
  que un disco y recibir más escrituras de las que aguanta una máquina.

¿En qué partición cae cada mensaje? Cada mensaje puede llevar una **clave**. Kafka calcula un número a
partir de la clave (un *hash*) y lo usa para elegir la partición: la misma clave va siempre a la misma
partición. En *El Bestiario*, la clave es el `grupo_id`, y todos los eventos de un grupo caen juntos.

Eso importa por una garantía: **Kafka conserva el orden dentro de una partición, no entre
particiones.** Los eventos del grupo G000976 se leen en el orden en que se escribieron, porque están en
la misma partición. Dos grupos distintos pueden estar en particiones distintas, y entre ellos no hay
orden. Elige la clave pensando en qué eventos necesitas en orden: los de cada grupo, los de cada
cliente, los de cada sensor. Un mensaje sin clave puede caer en cualquier partición; lo verás en la
lección 05.

### Réplicas y líderes

Repartir no basta: si un *broker* se rompe, sus particiones se pierden. Por eso cada partición tiene
varias [réplicas](../../glosario.md#r), copias en *brokers* distintos. Lo habitual es tres.

De las réplicas de cada partición, una es el **líder**: recibe todas las escrituras y las lecturas.
Las demás son **seguidoras**: copian del líder lo que se escribe. Las seguidoras que van al día forman
el conjunto de réplicas sincronizadas (ISR, *in-sync replicas*). Si el líder cae, una réplica del ISR
pasa a ser el nuevo líder, y los programas siguen escribiendo y leyendo sin perder nada de lo que ya
estaba confirmado. En la lección 05 verás cómo el productor decide cuántas réplicas deben tener un
mensaje antes de darlo por escrito.

Los líderes de las distintas particiones se reparten entre los *brokers*, para que el trabajo también
se reparta.

![La arquitectura de Kafka. A la izquierda, dos productores escriben eventos de partidas. En el centro, un clúster de tres brokers; el topic partidas tiene tres particiones, y cada partición tiene una réplica líder en un broker y dos seguidoras en los otros dos, de modo que cada broker es líder de una partición. Arriba, el controlador, uno de los brokers, lleva los metadatos del clúster. A la derecha, dos grupos de consumidores, el recomendador y el informe, leen el topic cada uno con sus propios offsets.](img/03-arquitectura-de-kafka.svg)

### El controlador y KRaft

Alguien tiene que saber qué *topics* hay, dónde está cada réplica y quién es el líder de cada
partición, y decidir el nuevo líder cuando uno cae. Ese es el **controlador**. Para que el
controlador no sea a su vez un punto de fallo, son varios (normalmente tres) que votan: uno manda y
los demás tienen una copia de todo, listos para sustituirlo.

Durante años, Kafka necesitaba para eso otro sistema aparte, ZooKeeper. Desde Kafka 4.0 (2025), los
controladores son procesos del propio Kafka que se ponen de acuerdo con un protocolo llamado
[KRaft](../../glosario.md#k) (*Kafka Raft*, por el algoritmo de consenso Raft). En un clúster pequeño,
o en tu equipo, el mismo proceso hace de *broker* y de controlador. Si lees documentación antigua que
pide instalar ZooKeeper, es de antes de ese cambio.

### Retención y compactación

Un *topic* no crece para siempre. Cada uno tiene su política de limpieza:

- **Por tiempo o por tamaño** (`cleanup.policy=delete`, la habitual). Kafka borra los mensajes más
  antiguos que la retención: siete días por defecto, o lo que ocupe un tamaño máximo. Dentro de ese
  plazo, cualquiera puede releerlos.
- **[*Topic* compactado](../../glosario.md#t)** (`cleanup.policy=compact`). Kafka guarda, para cada
  clave, el último mensaje, y con el tiempo borra los anteriores. El *topic* se convierte en "el último
  valor de cada clave": las últimas características de cada grupo, la dirección actual de cada
  cliente. Lo usarás en la práctica de la lección 12.

Un detalle que sorprende: Kafka no borra un mensaje cuando alguien lo lee. Leer no cambia nada en el
*broker*: cada consumidor solo guarda por dónde va.

### Los clientes

Quien escribe es un [productor](../../glosario.md#p); quien lee, un [consumidor](../../glosario.md#c).
Los consumidores se organizan en [grupos de consumidores](../../glosario.md#g): un grupo es un programa
lógico, como el recomendador, que puede tener varias copias que se reparten las particiones. Cada
grupo lleva su posición en cada partición. Los verás en las lecciones 05 y 06.

## Ejemplos

### En el proyecto conductor

El *topic* `partidas` del módulo tiene 6 particiones y la clave `grupo_id`. Los 38.552 envíos del día
se reparten entre ellas: entre 5.614 y 6.815 por partición. Todos los eventos de un grupo están en la
misma, así que el programa que calcula sus rachas los recibe en orden. En tu equipo hay un solo
*broker*, sin réplicas: si quieres ver cómo funcionan, el "Pruébalo" de abajo arranca tres.

### En el mundo real

Una plataforma de pagos usa un *topic* `operaciones` con la clave del número de tarjeta, para que las
operaciones de cada tarjeta lleguen en orden al sistema de fraude. Tiene tres réplicas de cada
partición en tres centros de datos: si uno se cae, los otros dos siguen y no se pierde ningún pago.

### Contraejemplo o caso límite

Un equipo crea un *topic* con una sola partición para que todos los eventos lleguen en orden. Funciona
mientras hay poco tráfico, pero una partición solo la lee un consumidor de cada grupo y vive en un
*broker*: el día que el tráfico se multiplica, no puede repartir el trabajo. Casi nunca hace falta el
orden total; basta el orden por clave.

## Pruébalo

Opcional, cuando hayas hecho la lección 04, y si tu equipo tiene 1 GB de memoria libre: arranca un
clúster de tres *brokers* y mira qué pasa al apagar uno. Desde la carpeta de la lección 04
(`codigo/03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo/`):

```bash
docker compose --profile cluster up -d kafka-1 kafka-2 kafka-3
docker compose exec kafka-1 /opt/kafka/bin/kafka-topics.sh --bootstrap-server kafka-1:19092 \
    --create --topic replicado --partitions 3
docker compose exec kafka-1 /opt/kafka/bin/kafka-topics.sh --bootstrap-server kafka-1:19092 \
    --describe --topic replicado
```

Cada partición tiene tres réplicas, y cada *broker* es líder de una:

```text
Topic: replicado	PartitionCount: 3	ReplicationFactor: 3	Configs: min.insync.replicas=2
	Topic: replicado	Partition: 0	Leader: 1	Replicas: 1,2,3	Isr: 1,2,3
	Topic: replicado	Partition: 1	Leader: 2	Replicas: 2,3,1	Isr: 2,3,1
	Topic: replicado	Partition: 2	Leader: 3	Replicas: 3,1,2	Isr: 3,1,2
```

Para el *broker* 2 con `docker compose stop kafka-2` y vuelve a describir el *topic*. La partición 1
tiene un nuevo líder y el *broker* 2 sale de todos los ISR:

```text
	Topic: replicado	Partition: 0	Leader: 1	Replicas: 1,2,3	Isr: 1,3
	Topic: replicado	Partition: 1	Leader: 3	Replicas: 2,3,1	Isr: 3,1
	Topic: replicado	Partition: 2	Leader: 3	Replicas: 3,1,2	Isr: 3,1
```

Arráncalo con `docker compose start kafka-2`: a los pocos segundos vuelve a todos los ISR, aunque el
líder de la partición 1 sigue siendo el 3. Para terminar, quita solo los tres *brokers* del clúster
con `docker compose rm -sf kafka-1 kafka-2 kafka-3`. No uses `docker compose --profile cluster down -v`:
pararía también el Kafka de la lección 04 y borraría sus mensajes. Los tres *brokers* ocupan unos
950 MB de memoria.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Elige la clave de los mensajes según qué eventos necesitas en orden: los de cada grupo, cliente o
  dispositivo.
- Usa tres réplicas en producción, en *brokers* (y si puedes, zonas) distintos.
- Usa un *topic* compactado cuando lo que importa es el último valor de cada clave.

**Cuándo no:**

- No uses una sola partición para tener orden total: limita el paralelismo para siempre.
- No uses una réplica fuera de un entorno de pruebas: un disco roto pierde los datos.
- No cuentes con que un mensaje leído desaparece: Kafka lo borra por retención, no por lectura.

## Resumen

- Un *broker* es un servidor de Kafka; un *topic*, un registro con nombre; una partición, cada trozo
  del *topic*, con sus propios *offsets*.
- La clave del mensaje elige la partición, y el orden se garantiza solo dentro de cada partición.
- Cada partición tiene réplicas en varios *brokers*; el líder atiende y las seguidoras copian.
- Los controladores llevan los metadatos y eligen líderes; desde Kafka 4.0 lo hacen con KRaft, sin
  ZooKeeper.
- Cada *topic* se limpia por retención o por compactación, nunca porque alguien lo lea.

## Siguiente lección

[Kafka en tu equipo](04-kafka-en-tu-equipo.md)
