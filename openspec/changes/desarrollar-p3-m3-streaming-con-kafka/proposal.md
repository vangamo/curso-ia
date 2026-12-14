# Propuesta: desarrollar el Módulo 3 de la Parte III, "Streaming con Kafka"

## Por qué

Los Módulos 1 y 2 están redactados. El alumno ya sabe:

- construir un *pipeline* y orquestarlo;
- procesar con Spark los registros de partidas de *El Bestiario*, tres años de eventos guardados en
  ficheros.

Todo lo que ha hecho hasta ahora es por lotes: los datos ya están escritos cuando empieza a
procesarlos. Lo que el curso aún no le ha dado es el procesamiento de los datos según llegan, ni el
criterio para saber cuándo un sistema de IA lo necesita y cuándo basta con un lote cada hora o cada
noche.

Este módulo enseña ese criterio y Kafka, la plataforma de *streaming* de código abierto más pedida.
Reutiliza el generador de partidas y el contenedor de Spark del Módulo 2. Además, deja preparadas dos
ideas que retoman otros módulos:

- **las características calculadas en tiempo real**, que la Parte IV usará en el recomendador, y la
  consistencia entre las que se calculan en línea y las que se calculan por lotes;
- **las alertas sobre datos que cambian**, la base de la detección de deriva de la Parte VII.

El autor ha elegido un change por módulo para la Parte III.

## Qué cambia

- **El módulo pasa a tener 13 lecciones en un orden fijo**, en cuatro bloques:
  - el problema (01 y 02): lotes frente a flujos, y los eventos y el registro de solo anexado;
  - Kafka (03 a 06): su arquitectura, Kafka en el equipo, los productores, y los consumidores y sus
    grupos;
  - procesar el flujo (07 a 11): el tiempo, las ventanas y el estado; las entregas repetidas y el
    desorden; Spark Structured Streaming; las plataformas de *streaming* de hoy; y el *streaming* en
    los sistemas de IA, con el criterio de cuándo no hace falta;
  - la práctica y el repaso (12 y 13).
- **Kafka en Docker**, como Spark en el Módulo 2: un *broker* en modo KRaft, sin ZooKeeper, con la
  versión fijada y la memoria limitada para un portátil de 8 GB. La lección de instalación usa las
  herramientas de consola de Kafka y explica cómo instalarlo sin Docker, sin guiarlo paso a paso.
- **El flujo se procesa de dos formas, en este orden**, como decidió el autor:
  - primero, consumidores en Python, que llevan a mano las ventanas y el estado, para entender qué
    hacen los motores de *streaming*;
  - después, Spark Structured Streaming, reutilizando el contenedor de Spark del Módulo 2, para las
    ventanas por tiempo de evento con eventos tardíos.
  Flink, Kafka Streams y los demás motores se presentan en la lección de herramientas, sin guiarlos.
- **Cola frente a registro, con RabbitMQ como contraste**, a propuesta del autor:
  - la lección 02 explica cuándo conviene una cola (repartir trabajos, con reintentos, prioridades y
    mensajes apartados) y cuándo un registro (releer eventos, consumidores independientes, historial);
  - la lección 10 incluye RabbitMQ, con sus *streams*, en la tabla de mensajería, y las colas de Kafka
    como punto en que los dos se acercan;
  - un "Pruébalo" opcional de la 10 levanta RabbitMQ en Docker y muestra que un mensaje confirmado
    desaparece de la cola, mientras que en Kafka sigue disponible para otro grupo de consumidores.
  RabbitMQ no es un camino de la práctica.
- **Dos lecciones de herramientas** (`herramienta`, `volatil`):
  - **"Kafka en tu equipo"**: la versión, la imagen, la instalación con Docker y sin él, los *topics*
    y la consola;
  - **"Las plataformas de *streaming* hoy"**: las plataformas de mensajería (Kafka y sus
    distribuciones, Redpanda, Pulsar, RabbitMQ, y los servicios de las nubes) y los motores de procesamiento
    (Spark, Flink, Kafka Streams y los motores de SQL sobre flujos), con su licencia y su forma de
    pago. Aplica el criterio del Módulo 1: Kafka se explica a fondo.
- **Un camino en la nube solo si es gratis y sin tarjeta**, como decidió el autor. Al implementar se
  comprueba si algún Kafka gestionado se puede usar así. Si alguno cumple, la práctica lo ofrece como
  camino paralelo para la parte en Python. Si ninguno cumple, la lección de herramientas los describe
  sin cuenta y la práctica es solo local.
- **Un productor que reproduce las partidas**: lee los eventos de un día de los registros del Módulo 2
  y los envía a Kafka a velocidad acelerada, con desorden y repeticiones controlados. Puede introducir
  un "parche" que desequilibra una criatura a una hora fija. No cambia el generador del Módulo 2 ni su
  referencia.
- **La práctica calcula características y alertas en tiempo real**, como decidió el autor:
  - un consumidor en Python calcula las características de cada grupo (encuentros recientes, rachas
    de victorias y derrotas, última criatura y región) y las publica en un *topic* compactado;
  - un trabajo de Spark Structured Streaming calcula la tasa de victorias de cada criatura por
    ventanas y lanza una alerta cuando se desvía de su valor habitual, que sale del historial del
    Módulo 2;
  - al terminar, las características del flujo se comparan con las mismas calculadas por lotes sobre
    el mismo día, y deben coincidir aunque los eventos lleguen desordenados o repetidos.
- **Piloto ligero**, como en los Módulos 1 y 2: fichas por lección, Lector A, revisión final y "Para
  el siguiente change". Las tareas del autor van a `manual-tasks.md`.

## Capacidades

### Nuevas capacidades

Ninguna.

### Capacidades modificadas

- `parte-3-datos`: el requisito "Módulo Streaming con Kafka" pasa a nivel de lección. Fija:
  - la lista ordenada de lecciones;
  - Kafka en Docker, con la instalación sin Docker explicada;
  - el procesamiento en Python y con Spark Structured Streaming;
  - las dos lecciones de herramientas, el criterio de elección y el camino en la nube condicionado;
  - el productor que reproduce las partidas con desorden y repeticiones;
  - la práctica de características y alertas, comprobable frente al cálculo por lotes;
  - el criterio de cuándo un sistema de IA necesita *streaming*;
  - el contraste entre una cola y un registro, con RabbitMQ;
  - los límites con los Módulos 1, 2, 4 y 5 de la parte, y con las Partes II, IV y VII.

## Impacto

- `curso/03-datos/03-streaming-con-kafka/`: las 13 lecciones y el `README.md` del módulo, con su lista,
  sus términos clave y su sección "Código".
- `codigo/03-datos/03-streaming-con-kafka/`: el código y las pruebas de cada lección que lo necesita, en
  su ruta. Incluye:
  - el `compose.yaml` de Kafka, con un perfil opcional para RabbitMQ, y la imagen de Spark con el
    conector de Kafka;
  - el productor que reproduce las partidas;
  - los consumidores en Python;
  - los trabajos de Spark Structured Streaming;
  - la comprobación frente al cálculo por lotes y su referencia.
- `codigo/comun/`: las funciones que leen y reproducen los eventos de un día y las que calculan las
  características de los grupos, porque las usan varias lecciones y la Parte IV.
- `codigo/pyproject.toml`: el cliente de Kafka para Python y el de RabbitMQ, para el "Pruébalo" de la
  10. Se comprueba que tiene paquetes para la
  versión de Python del curso en Windows, macOS y Linux.
- `.gitignore`: los datos que escriben los trabajos de *streaming* (puntos de control y salidas).
- `curso/glosario.md`: los términos nuevos del módulo.
- `piloto.md`, en la carpeta de este change, y `manual-tasks.md`, en la raíz, con las tareas del autor.

**Fuera de alcance:**

- El *streaming* de *tokens* de los LLM, que es otra cosa con el mismo nombre (Parte V y Parte VII,
  Módulo 4). El módulo solo lo distingue.
- Las cuentas de la nube y los Kafka gestionados de pago (Módulo 4). La única cuenta posible del módulo
  es la del camino en la nube, si alguno resulta gratis y sin tarjeta.
- El registro de esquemas y la evolución de esquemas, más allá de nombrarlos (Módulo 5, gobierno del
  dato).
- Los almacenes de características (*feature stores*) como producto, el entrenamiento y el servicio de
  modelos (Parte IV y Parte VII).
- La detección de deriva y las alertas en producción como disciplina (Parte VII, Módulo 3). El módulo
  hace una alerta sencilla sobre una tasa.
- Instalar Kafka en un clúster de varios *brokers* con replicación real, la seguridad de Kafka (TLS,
  SASL, ACL) más allá de la conexión del camino en la nube, y Kafka Connect.
- Escribir trabajos en Flink, Kafka Streams o ksqlDB.
- Una práctica con una cola de mensajes real (RabbitMQ, Redis o la cola de una nube) para repartir
  trabajos a *workers*. Queda pendiente para la Parte VI, cuando una aplicación encole llamadas a un
  LLM: se anota en "Para el siguiente change" y en `piloto.md`.
- Las tareas pendientes de los Módulos 1 y 2, que siguen en sus changes y en `manual-tasks.md`.
