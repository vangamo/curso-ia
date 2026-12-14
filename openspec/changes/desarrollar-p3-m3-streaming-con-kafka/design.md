# Diseño: desarrollar el Módulo 3 de la Parte III, "Streaming con Kafka"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- **Módulos 1 y 2.** Están redactados. Sus changes siguen abiertos con tareas del autor (punto de
  control, ilustraciones, Lector A) y con las pruebas de BigQuery y de Databricks. Este change no
  depende de ellas: modifica otro requisito de `parte-3-datos` y se puede archivar en cualquier orden.
  Del Módulo 2, el alumno ya sabe:
  - generar los registros de partidas (03-02-05) y procesarlos con DataFrames y Spark SQL (03-02-06 y
    07);
  - qué son las particiones y el *shuffle* (03-02-02 y 08);
  - ejecutar Spark en su contenedor, `bestiario-spark:local`, con 3 GB de límite.
- **Lo que reutiliza este módulo:**
  - `codigo/comun/partidas.py`: los eventos `inicio_partida`, `encuentro` y `fin_partida` en JSON, con
    `evento_id`, `ts`, `partida_id`, `grupo_id`, `region` y, en los encuentros, la criatura y el
    resultado. Un día a escala 1 tiene unos 15.700 eventos. `iter_days` simula desde el 1-1-2024 para
    que el estado de los grupos sea el correcto, así que generar un día suelto cuesta casi lo mismo
    que generar los tres años (a medir);
  - los registros ya generados en `proyectos/el-bestiario/datos/registros/`, un fichero por día;
  - `proyectos/el-bestiario/datos/historial_grupos.parquet`, en Git, con los encuentros, victorias,
    derrotas y huidas de cada grupo con cada criatura;
  - la imagen `bestiario-spark:local` del Módulo 2.
- **Términos que ya están en el glosario y se enlazan:** cola, *worker*, idempotencia, latencia y
  procesamiento por lotes (Parte II, Módulo 5, lección 09), y partición y *shuffle* (Módulo 2).
- **Reglas del código**, las de la Parte II, mantenidas en los Módulos 1 y 2:
  - un solo proyecto de uv en `codigo/`, con Python 3.15 en local y `requires-python >=3.12`;
  - el código de cada lección en su ruta, con sus pruebas al lado;
  - pruebas sin red, con los marcadores `real` y `servicio` excluidos por defecto;
  - el código común en `codigo/comun/`;
  - los servicios pesados en contenedores propios, fuera del `compose.yaml` del curso.
- **Comprobaciones previas** (14-12-2026, en búsquedas; se confirman en fuentes oficiales al
  implementar):
  - Apache Kafka 4.4.0 salió el 22-10-2026, y la 4.3.2 el 23-10-2026. Desde la 4.0, Kafka funciona solo
    en modo KRaft, sin ZooKeeper;
  - Aiven tiene un nivel gratuito de Kafka sin tarjeta y sin fecha de fin, para aprender y probar, con
    límites de caudal y de *topics*. Su nivel de pago (*Developer*) sí pide tarjeta;
  - de Confluent Cloud y Redpanda Serverless no hay datos actuales sobre si piden tarjeta.
- **Decisiones del autor** (14-12-2026):
  - Kafka en Docker, como Spark en el Módulo 2;
  - procesar el flujo primero con consumidores en Python y después con Spark Structured Streaming;
  - un camino en la nube solo si algún Kafka gestionado es gratis y sin tarjeta;
  - la práctica calcula características por grupo en tiempo real y lanza alertas de equilibrio.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 13 lecciones del módulo.
- Dejar un productor que reproduce un día de partidas con desorden, repeticiones y un "parche"
  controlados por una semilla, y las funciones de características comunes al flujo y al lote.
- Que el resultado de la práctica se pueda comprobar: las características del flujo, iguales a las del
  lote; la alerta, solo para la criatura desequilibrada.
- Que todo el módulo, salvo el camino en la nube, funcione en un portátil de 8 GB con Docker, con Kafka y
  Spark encendidos a la vez.

**Fuera de alcance:**
- Lo que el apartado "Fuera de alcance" de `proposal.md` asigna a otros módulos.
- Un manual de Kafka: las lecciones dan lo necesario para entenderlo, usarlo con criterio y
  diagnosticar un consumidor que se retrasa, y enlazan la documentación oficial.
- Operar Kafka en producción (dimensionado, replicación entre centros de datos, seguridad).
- Hacer obligatoria cualquier cuenta.

## Decisiones

### 1. Trece lecciones en cuatro bloques

| Lección | Título | Tipo | Qué cubre |
| --- | --- | --- | --- |
| 01 | Lotes y flujos | concepto | Datos en reposo y en movimiento; latencia de la decisión; lote, microlote y flujo |
| 02 | Eventos y el registro de solo anexado | concepto | Qué es un evento; el registro como estructura; cola frente a registro, con su criterio (decisión 15; enlaza 02-05-09) |
| 03 | La arquitectura de Kafka | concepto | *Brokers*, *topics*, particiones, réplicas, líderes, KRaft y retención; ilustración |
| 04 | Kafka en tu equipo | herramienta | La versión, la imagen, Docker, la instalación sin Docker explicada, la consola |
| 05 | Productores | concepto con código | Serializar, claves y particiones, `acks`, lotes, el productor idempotente |
| 06 | Consumidores y grupos de consumidores | concepto con código | *Offsets*, confirmaciones, reparto y reequilibrio, retraso |
| 07 | El tiempo, las ventanas y el estado | concepto con código | Tiempo de evento y de proceso; ventanas fijas y deslizantes; estado; marca de agua; en Python a mano |
| 08 | Entregas repetidas y desorden | concepto con código | Como mucho una vez, al menos una vez y exactamente una vez; deduplicar; operaciones idempotentes; eventos tardíos |
| 09 | Spark Structured Streaming | concepto con código | Leer de Kafka, ventanas con marca de agua, modos de salida, puntos de control, escribir en Kafka |
| 10 | Las plataformas de streaming hoy | herramienta | Mensajería y motores de procesamiento, de código abierto y gestionados; el "Pruébalo" opcional con RabbitMQ (decisión 15) |
| 11 | El streaming en los sistemas de IA | concepto | Características en línea, inferencia en tiempo real, vigilancia de datos, índices que se actualizan; el *streaming* de *tokens*; cuándo no hace falta |
| 12 | Características y alertas en tiempo real | práctica | La práctica de la decisión 8 |
| 13 | Repaso | repaso | Preguntas de las 12 lecciones, un reto y las soluciones |

El orden pone los conceptos antes de la herramienta (01 a 03, luego 04) y el procesamiento a mano antes
del motor (07 y 08, luego 09), como pidió el autor. La 11 va después de las técnicas para que los casos
de uso se entiendan con lo aprendido, y antes de la práctica, que es uno de ellos.

### 2. Kafka en Docker

- **Imagen:** la oficial de la Apache Software Foundation, `apache/kafka`, con la versión estable del día
  fijada en la etiqueta. Si existe y está mantenida, se prefiere a otras imágenes. Se comprueba al
  implementar su tamaño, que arranca en modo KRaft con un solo nodo (*broker* y controlador a la vez) y
  la memoria con el *heap* limitado (objetivo: 512 MB de *heap* y menos de 1 GB en total).
- **`compose.yaml` propio** en la carpeta de la lección 04, fuera del `compose.yaml` del curso, con:
  - el servicio `kafka`, con dos *listeners*: uno para el equipo (`localhost:9092`) y otro para los
    contenedores de la misma red (`kafka:19092`). El puerto se puede cambiar con una variable;
  - el servicio `spark` de la decisión 6, en la misma red;
  - un perfil opcional `cluster` con tres *brokers*, para ver en la 03 y la 06 las réplicas, los líderes
    y qué pasa al parar un *broker*. Se mide; si no cabe en 8 GB con margen, se retira y la 03 lo
    explica sin él;
  - un perfil opcional `rabbitmq` con RabbitMQ, para el "Pruébalo" de la 10 (decisión 15);
  - un perfil opcional `ui` con una interfaz web de código abierto para ver *topics*, particiones y
    retraso de los consumidores. Se elige al implementar (por ejemplo, kafbat/kafka-ui) por licencia,
    mantenimiento y memoria. Si ninguna convence, no hay interfaz y se usa la consola.
- **Instalación sin Docker:** la 04 explica la descarga del binario, Java 17 o posterior, el formato del
  almacenamiento con `kafka-storage.sh` y el arranque, y que en Windows se hace en WSL 2. No se guía.

### 3. El cliente de Kafka para Python

- **Elección:** `confluent-kafka`, el cliente más usado, basado en librdkafka, con paquetes binarios
  para Windows, macOS y Linux. Va en las dependencias principales del proyecto de uv: lo usan casi todas
  las lecciones del módulo y no es grande.
- **Comprobación:** que tiene paquetes para Python 3.15 en las tres plataformas. Si no los tiene, se
  usa la última versión de Python con paquetes en un entorno aparte, o un cliente en Python puro
  (`kafka-python`), y se anota. Se decide en la tarea 1.1.
- **Serialización:** JSON, sin registro de esquemas, que se nombra en la 05 y se deja al Módulo 5.

### 4. Dos lecciones de herramientas y el camino en la nube

- **Criterio:** el del Módulo 1. Se comprueba la demanda en ofertas de empleo de Kafka frente a
  RabbitMQ, Pulsar, Kinesis y Pub/Sub, y de Spark Structured Streaming frente a Flink y Kafka Streams.
  Si Flink resulta más pedido que Spark para *streaming*, la 10 lo dice: el módulo usa Spark porque el
  alumno ya lo tiene y no necesita otro contenedor, como decidió el autor.
- **"Kafka en tu equipo" (04):** versión, imagen, requisitos, instalación con Docker y sin él, crear un
  *topic*, escribir y leer con la consola, y describir sus particiones.
- **"Las plataformas de streaming hoy" (10):** dos tablas, con licencia, forma de pago, cómo se instala o
  contrata y cómo se usa:
  - mensajería: Apache Kafka (con sus colas, los *share groups*), Confluent Platform, Redpanda, Apache
    Pulsar, RabbitMQ con sus *streams*,
    y los servicios gestionados (Confluent Cloud, Amazon MSK, Azure Event Hubs con su API de Kafka,
    Google Cloud Managed Service for Apache Kafka, Aiven, Amazon Kinesis, Google Pub/Sub);
  - procesamiento: Spark Structured Streaming, Apache Flink, Kafka Streams, y los motores de SQL sobre
    flujos (por ejemplo ksqlDB, RisingWave o Materialize), con sus servicios gestionados.
  Fecha de comprobación y fuentes oficiales, en la lección y en la ficha.
- **Camino en la nube:** se comprueba en este orden de demanda, en las fuentes oficiales, si se puede
  usar gratis y sin tarjeta, y con qué límites: Confluent Cloud, Aiven y Redpanda. El primero que cumpla
  y en el que quepa la práctica (caudal, número de *topics*, *topics* compactados) se ofrece como camino
  B. Si ninguno cumple, no hay camino B y la 10 los describe sin cuenta. La prueba completa la hace el
  autor, con los pasos que prepara Claude, como en los Módulos 1 y 2.

**Al implementar** (comprobado el 14-12-2026 en las fuentes oficiales):

- **Confluent Cloud** no cumple: su FAQ de facturación (actualizada el 16-11-2026) dice que hace falta
  un medio de pago para crear cualquier recurso, también en la prueba de 400 USD y 30 días.
- **Aiven** cumple: plan gratuito de Kafka sin tarjeta y sin límite de tiempo, uno por organización,
  hasta 5 *topics* de 2 particiones, 250 KiB/s de entrada y de salida según la documentación (125 KiB/s
  según el anuncio del 10-12-2025), retención fija, sin SLA, y se apaga solo si no se usa. No deja
  cambiar algunas opciones de configuración: si no admite *topics* compactados, `preparar.py` crea
  `caracteristicas-grupos` normal y la comprobación sigue valiendo, porque se queda con el último valor
  de cada grupo.
- **Redpanda Serverless** no cumple para un curso: 100 USD de crédito sin tarjeta durante 30 días;
  después suspende los clústeres y, a los 7 días, borra los datos.
- **Camino B con Aiven:** el productor y el consumidor de características en Python, con 2 particiones
  y a velocidad 120: unos 45 KiB/s de media y 96 KiB/s en la hora más cargada (a 240 serían 191 KiB/s
  en esa hora). Las alertas de Spark quedan en local, en el camino A. La conexión va en `codigo/.env`
  con el prefijo `KAFKA_NUBE_`, y solo se usa en la terminal donde se define `KAFKA_USAR_NUBE=1`, para
  que el camino A no cambie por tener esos datos en el `.env`. Simulado contra el Kafka local con 2
  particiones: «Todo bien». La prueba real la hace el autor.

### 5. El productor que reproduce las partidas

En `codigo/comun/flujo.py`, porque lo usan las lecciones 05 a 09 y 12:

- **Origen de los eventos:** el simulador del Módulo 2 genera el día y se guarda en una caché en
  `proyectos/el-bestiario/datos/flujo/`, ignorada por Git. **Al implementar** se vio que leerlo de los
  registros daba 20 eventos menos (las líneas cortadas a propósito) que generarlo, así que el día
  dependería de si el alumno tiene los registros. Generarlo tarda unos 46 s en el equipo de
  referencia, y así no depende de los registros del Módulo 2. El desorden y las repeticiones los pone
  el productor, controlados.
- **Día por defecto:** el sábado 18-07-2026, con 38.160 eventos (27.314 encuentros), elegido al
  implementar entre los sábados de verano. Supera el objetivo inicial de unos 20.000, pero son unos 9 MB
  y a velocidad 240 salen unos 100 mensajes por segundo.
- **Velocidad:** un factor que comprime el tiempo del juego (por ejemplo, 240: una hora de juego en 15
  segundos, un día en 6 minutos). Se puede elegir; con `--velocidad 0` envía todo de golpe.
- **Clave:** `grupo_id`, para que los eventos de un grupo vayan siempre a la misma partición y lleguen
  en orden. La 05 lo muestra con varias particiones.
- **Desorden:** una fracción de eventos se retrasa hasta un máximo de minutos de juego, con semilla.
  El máximo es menor que el margen de los eventos tardíos de la 07, la 09 y la 12, para que el
  resultado sea determinista. Una opción aparte envía algunos eventos muy tardíos, para ver en la 08 y
  la 09 que se descartan.
- **Repeticiones:** una fracción de eventos se envía dos veces, con semilla, como un productor que
  reintenta.
- **Parche:** a partir de una hora fija, los encuentros con una criatura acaban en derrota del grupo
  con mucha más frecuencia. El cambio se decide por el `evento_id` con la semilla, no por el momento del
  envío, así que es el mismo en cada ejecución.
- **El día "verdadero":** el productor puede escribir el día con el parche aplicado, sin desorden ni
  repeticiones, en JSON Lines. Es la entrada del cálculo por lotes con el que se comparan los
  resultados del flujo.
- **No cambia `partidas.py`** ni la referencia de la práctica del Módulo 2.

### 6. Spark Structured Streaming

- **Imagen:** un `Dockerfile` en la carpeta de la lección 04 que parte de `bestiario-spark:local` y
  añade el conector de Kafka para Spark (`spark-sql-kafka-0-10` de la versión de Spark de la imagen y
  sus dependencias), descargado al construir y comprobado con su suma. Así no hace falta red al
  ejecutar. Si el alumno no tiene la imagen del Módulo 2, la lección 04 dice cómo construirla.
- **Memoria:** Kafka y Spark encendidos a la vez deben caber en un portátil de 8 GB. Se mide con
  `docker stats`; el *driver* de los trabajos de *streaming* baja a 1 GB si hace falta.
- **Puntos de control** en una carpeta ignorada por Git; la 09 explica que borrarla hace que el trabajo
  empiece de cero.
- **Salidas:** la consola (para ver los resultados en la 09), Parquet (para comprobarlos) y un *topic*
  de Kafka (las alertas de la 12).
- **Margen para eventos tardíos:** el mismo en Python (07) y en Spark (09 y 12), mayor que el desorden
  máximo del productor.

**Al implementar:**

- **Memoria medida** con el trabajo de la 09 escribiendo en la consola mientras el productor envía el
  día a velocidad 720: Kafka llega a 545 MiB y Spark a 1,14 GiB, unos 1,7 GB entre los dos. Cabe en 8 GB
  con el *driver* de 1,5 GB del Módulo 2, sin bajarlo.
- **No filtrar antes de la marca de agua.** Con `where(tipo_evento == "inicio_partida")` antes de agrupar,
  el optimizador de Spark mueve el filtro por delante de `withWatermark`, y la marca de agua solo ve los
  inicios de partida (el último, a las 20:59) y no todos los eventos (el último, a las 23:29): la ventana
  de las 20:00 no se cierra nunca. Con la deduplicación en medio no pasa. Se cuenta con una suma
  condicional y se filtra después de agrupar. La 09 lo cuenta.
- **Spark coincide con Python:** sin deduplicar, las mismas cifras que la 07 (con las 57 partidas
  repetidas); con `dropDuplicatesWithinWatermark`, la verdad, hora a hora. Leer el día entero con
  `availableNow` tarda unos 30 s.
- **La marca de agua de Spark es global**, la más alta de todas las particiones, y se calcula al final
  de cada lote. Leyendo un atraso en un solo lote, no descarta nada; con lotes pequeños
  (`maxOffsetsPerTrigger`) podría descartar lo que la 07 y `comun/caracteristicas.py` aceptan con la
  marca de agua por partición. La 09 lo menciona como diferencia.

### 7. El procesamiento en Python (lecciones 05 a 08)

Programas cortos con `confluent-kafka`:

- **05:** un productor que envía el día con clave y muestra qué partición recibe cada grupo; el efecto
  de `acks` y de los lotes en el tiempo de envío, medido.
- **06:** un consumidor con *offsets* confirmados a mano; dos o tres consumidores del mismo grupo
  repartiéndose 6 particiones, con el reequilibrio al parar uno; el retraso de cada uno.
- **07:** las partidas por región en ventanas fijas de una hora de juego, por tiempo de evento, con el
  estado en memoria y una marca de agua sencilla. Se compara con el resultado por tiempo de proceso,
  que cambia con la velocidad y el desorden.
- **08:** un consumidor que se reinicia sin confirmar procesa dos veces los mismos eventos; se
  deduplica por `evento_id` con memoria acotada a la ventana; escribir el resultado con una clave hace
  la operación idempotente.

Las funciones de ventana y deduplicación son puras y se prueban sin Kafka. Las pruebas que necesitan
un *broker* se marcan `servicio`.

**Al implementar:**

- **07** cuenta las partidas que empiezan en cada hora, sin región: con una sola columna por manera de
  contar, la diferencia entre tiempo de evento y de proceso se lee mejor. Para que se note, el
  consumidor se para 10 segundos a las 17:00 de juego.
- **La marca de agua va por partición**, y la del flujo es la de la más atrasada. Con una sola marca
  global, un consumidor que lee un atraso recibe las particiones por tandas, y descartaba como tardíos
  32.038 de 38.552 eventos. Lo mismo vale para `comun/caracteristicas.py`.
- **08** guarda los encuentros en SQLite y no en DuckDB: DuckDB tarda unos 100 s en escribir el día fila
  a fila, y SQLite menos de 1 s. La deduplicación con memoria acotada quita las repeticiones del
  productor, pero no todas las relecturas tras la caída, que pueden venir de más atrás que el margen
  (se escapan unas 280). La escritura idempotente las quita todas; la lección lo cuenta así.
- **05** muestra además que, con `acks=0`, se pierden mensajes al escribir en un topic recién creado:
  unos cientos de 38.552.

### 8. Práctica 12: características y alertas en tiempo real

- ***Topics*:** `partidas` (6 particiones, clave `grupo_id`), `caracteristicas-grupos` (compactado,
  clave `grupo_id`) y `alertas`.
- **Características de cada grupo**, calculadas por un consumidor en Python con las funciones de
  `codigo/comun/caracteristicas.py`:
  - encuentros en la última hora de juego;
  - racha actual de victorias y de derrotas;
  - victorias y derrotas del día;
  - última criatura, última región y hora del último evento.
  Se publican en `caracteristicas-grupos` cada vez que cambian. El *topic* compactado guarda el último
  valor de cada grupo: la 11 lo explica como un almacén de características mínimo.
- **Alertas de equilibrio**, calculadas por un trabajo de Spark Structured Streaming: la tasa de
  victorias de cada criatura por ventanas de una hora de juego, frente a su tasa habitual, que sale de
  `historial_grupos.parquet` (Módulo 2). Salta una alerta cuando la tasa de la ventana se aleja de la
  habitual más de lo que explica el azar, con un mínimo de encuentros. El umbral se fija al implementar
  para que el día por defecto, sin parche, no dé alertas, y con el parche dé alertas solo para la
  criatura desequilibrada.
- **Comprobación** (`comprueba.py`):
  - lee `caracteristicas-grupos` hasta el final y calcula las mismas características por lotes, con las
    mismas funciones, sobre el día "verdadero"; deben coincidir grupo a grupo;
  - lee `alertas` y comprueba que solo nombran la criatura del parche, desde la hora del parche;
  - compara los totales con `referencia.json`, para que el alumno sepa que su resultado es el esperado.
- **Camino B**, si existe (decisión 4): el productor y el consumidor en Python contra el Kafka
  gestionado, con la conexión en variables de entorno que el alumno pone en su `.env`; el trabajo de
  Spark y la comprobación de las alertas quedan en local. Con escala o velocidad menor si los límites
  del servicio lo piden.
- **Tiempo de actividad:** unos 60 minutos, con unos 10 de ejecución.

**Al implementar:**

- **La alerta es de un solo lado:** salta cuando los grupos pierden contra una criatura mucho más de lo
  habitual (z ≤ -4, con al menos 30 encuentros en la hora). La tasa habitual resume 2024 a 2026, y los
  grupos mejoran con el tiempo: en julio de 2026 ganan más que en el historial. Sin parche, en el día
  por defecto, el 10-03-2026 y el 22-11-2025, las desviaciones hacia arriba llegan a z = 4,75, y hacia
  abajo no pasan de -2,83. Con el parche (60 % de las victorias contra el basilisco pasan a derrota
  desde las 18:00), el basilisco da z de -4,11 a -7,44 de 18:00 a 22:00: 4 alertas. La de las 22:00
  (46 encuentros, z = -3,6) no salta: con pocos encuentros no hay pruebas suficientes, y la lección lo
  usa de ejemplo. Una alerta de dos lados necesitaría una tasa habitual ajustada al nivel de los grupos.
- **`preparar.py`** crea los tres *topics* vacíos y borra los puntos de control de las alertas antes de
  cada ejecución; el productor se lanza con `--no-recrear`. El consumidor y el trabajo de alertas se
  paran solos tras 60 s sin eventos.
- **Las alertas se escriben con `foreachBatch`**: una sola consulta las manda al *topic* y las muestra en
  castellano. Con dos consultas, Spark leía Kafka dos veces.
- **Resultado:** a velocidad 0 y a 240 (el día en unos 4 minutos, 5 en total), las características
  coinciden grupo a grupo (4.412) y las alertas son las mismas; `comprueba.py` dice "Todo bien". Picos
  de memoria a 240: Kafka 578 MiB y Spark 1,5 GiB.
- **Si el equipo se suspende** a mitad de la práctica, el trabajo de Spark puede quedarse ocupado sin
  pararse y el consumidor pararse antes de tiempo: la lección dice que se repita desde `preparar.py`.

### 9. La lección 11 con números de la práctica

La 11 mide la frescura: con los eventos del día por defecto, cuántos minutos de retraso tendrían las
características de un grupo si se calcularan por lotes cada hora, cada 15 minutos o en flujo, y cuántas
decisiones del recomendador cambiarían. Las cifras salen de una ejecución real y se dicen con su equipo.
Las reglas para decidir combinan la latencia que necesita la decisión, el volumen y el coste de operar
un flujo.

### 10. Dependencias y contenedores

- **Proyecto de uv:** `confluent-kafka` (decisión 3) y el cliente de RabbitMQ (decisión 15). Se comprueba con `uv lock` y `uv run pytest`.
- **Contenedores:** el `compose.yaml` de la lección 04 (Kafka, Spark con el conector, y los perfiles
  `cluster`, `rabbitmq` y `ui`). Se mide el tamaño de las imágenes y la memoria con `docker stats`.
- **`.gitignore`:** los puntos de control y las salidas de los trabajos de *streaming*, y el día
  "verdadero" que escribe el productor.

### 11. Diagramas e ilustraciones

- **Mermaid:**
  - lote frente a flujo en una línea de tiempo (01);
  - el registro de solo anexado con los *offsets* de dos consumidores (02);
  - un grupo de consumidores repartiéndose las particiones (06);
  - ventanas fijas con un evento tardío y la marca de agua (07);
  - el flujo de la práctica (12).
- **Excalidraw:** una ilustración, la arquitectura de Kafka: productores, *brokers* con particiones y
  réplicas, el controlador y los grupos de consumidores (03). Claude escribe su ficha y el autor la
  dibuja.
- **Esquemas de pantalla:** como mucho uno, de la interfaz web del perfil `ui` (04) o del servicio del
  camino B (12), solo si el texto no basta.

### 12. Ejemplos de las lecciones

"En el proyecto conductor" usa *El Bestiario*: el flujo de partidas, las características de los grupos
y las alertas. "En el mundo real" usa casos de trabajo: los pagos con tarjeta y el fraude, los clics de
una tienda en línea y sus recomendaciones, los sensores de una fábrica y el mantenimiento, la posición
de los repartidores de una aplicación de comida.

### 13. Piloto ligero

Se repite el piloto de los Módulos 1 y 2, en un `piloto.md` para este módulo:

- **Ficha por lección**, con la plantilla del Módulo 2.
- **Lectores.** Solo el Lector A. El formulario añade:
  - "Memoria de tu equipo y si Kafka y Spark funcionaron a la vez";
  - "Camino elegido en la 12, y por qué", si hay camino B;
  - en la 04 y la 10: "¿Sabrías elegir una plataforma para tu caso con esta lección?".
- **Reglas de decisión.** Las del Módulo 2 que aplican, y tres nuevas:

  | Señal | Decisión |
  | --- | --- |
  | Un lector no consigue tener Kafka y Spark a la vez por memoria | Bajar la memoria del *driver* y el *heap* de Kafka, o separar la parte de Spark de la 12 |
  | Un lector no entiende por qué el resultado por tiempo de proceso cambia | Revisar la 07 y añadir un ejemplo con dos ejecuciones |
  | Un lector no sabe decir cuándo no usaría *streaming* | Revisar la 11 y añadir un caso resuelto |

- **Tareas del autor** en `manual-tasks.md`, con el identificador `03-03-LL`: una por lección para el
  Lector A y otra para su revisión, la ilustración, la práctica 12 (y su camino B, si existe) y la
  revisión de las tablas de la 10.

### 14. Glosario

Términos previstos:

- *streaming* (procesamiento de flujos) y evento;
- registro de solo anexado;
- Kafka, *broker*, *topic*, productor, consumidor, grupo de consumidores y *offset*;
- réplica, líder y KRaft;
- tiempo de evento, tiempo de proceso, ventana y marca de agua;
- reequilibrio y retraso del consumidor;
- garantías de entrega: como mucho una vez, al menos una vez y exactamente una vez;
- *topic* compactado y característica (*feature*), si no existe;
- cola de mensajes y RabbitMQ, si no existen ("Cola" ya existe: se amplía si hace falta).

"Partición" ya existe con el sentido de Spark: se amplía su definición para Kafka en lugar de crear
otra entrada. Se enlazan sin duplicarlos los que ya existen (cola, *worker*, idempotencia, latencia,
procesamiento por lotes, *shuffle*).

### 15. Cola frente a registro, con RabbitMQ

A propuesta del autor (14-12-2026), RabbitMQ entra como contraste, no como camino de la práctica:

- **Lección 02 (concepto):** la diferencia entre una cola y un registro, sin productos: en una cola, el
  mensaje se entrega a un consumidor y desaparece al confirmarlo; en un registro, se queda y cada grupo
  lleva su propia posición. Criterio para elegir:
  - cola: repartir trabajos entre *workers*, con reintentos, prioridades, mensajes apartados tras
    varios fallos y enrutado por tipo de mensaje;
  - registro: releer eventos, varios consumidores independientes, orden por clave e historial.
  Enlaza 02-05-09, que ya explicó la cola con la biblioteca estándar.
- **Lección 10 (herramienta):** RabbitMQ en la tabla de mensajería, con su licencia, sus *streams* y su
  forma de uso; y las colas de Kafka (*share groups*) como el punto en que los dos se acercan. Se
  comprueba la demanda de RabbitMQ en ofertas, junto a la de Kafka.
- **"Pruébalo" opcional de la 10**, de unos 10 minutos: con el perfil `rabbitmq`, un programa envía los
  mismos mensajes a una cola de RabbitMQ y a un *topic* de Kafka, los lee dos veces con dos
  consumidores distintos y muestra que la cola queda vacía tras el primero y el *topic* no. Imagen
  oficial de RabbitMQ con la versión fijada; se mide su memoria. El cliente de Python se elige al
  implementar (por ejemplo, `pika`), con paquetes para Python 3.15.
- **Pendiente para la Parte VI:** una práctica con una cola de mensajes real para repartir trabajos a
  *workers* (por ejemplo, encolar llamadas a un LLM). Se anota en "Para el siguiente change" de este
  módulo y en su `piloto.md`, para que el change de la Parte VI lo recoja.

## Riesgos / Compromisos

- [`confluent-kafka` no tiene paquetes para Python 3.15 en alguna plataforma] → La decisión 3 da la
  alternativa; se decide en la tarea 1.1 y se anota.
- [La imagen `apache/kafka` no cumple (tamaño, memoria, versión)] → Otra imagen mantenida con la misma
  versión, anotando por qué.
- [Kafka y Spark no caben juntos en 8 GB] → Bajar el *heap* de Kafka y el *driver*; si no basta, la
  parte de Spark de la 12 se hace con el productor parado y el flujo ya escrito en el *topic*, que
  Spark lee desde el principio.
- [Generar un día suelto tarda casi como los tres años] → Medido: 46 s para el día por defecto, y se
  guarda en caché.
- [El resultado del flujo no es determinista por el desorden o la velocidad] → El margen de los tardíos
  es mayor que el desorden máximo, las características dependen del tiempo de evento y no del de
  proceso, y el parche depende del `evento_id`. Una prueba ejecuta el flujo dos veces con velocidades
  distintas y compara.
- [El umbral de la alerta da falsos positivos o no detecta el parche] → Se ajusta con la tasa habitual
  de cada criatura y un mínimo de encuentros, se comprueba con varios días y se dice en la lección que
  todo umbral es un compromiso.
- [Ningún Kafka gestionado cumple "gratis y sin tarjeta", o el que cumple cambia sus condiciones] → La
  práctica es solo local, como decidió el autor. Se revisa al revisar la 10.
- [Parecer publicidad de un proveedor] → Varias plataformas con los mismos campos y la razón de la
  elección.
- [RabbitMQ se convierte en un segundo tema que alarga el módulo] → Solo el contraste de la 02, la fila
  de la 10 y un "Pruébalo" opcional; la práctica no lo usa.
- [Confundir el *streaming* de datos con el de los LLM] → La 11 los distingue de forma explícita.
- [Los changes de los Módulos 1 y 2 no están archivados] → Este change solo modifica el requisito del
  Módulo 3 de `parte-3-datos`. Se pueden archivar en cualquier orden.

## Plan de migración

1. La base:
   - el `compose.yaml` de Kafka y la imagen de Spark con el conector, con la memoria medida y los
     perfiles opcionales;
   - el cliente de Python, con `uv lock`;
   - el productor y las funciones de características en `codigo/comun/`, con sus pruebas.
2. El código de las lecciones 04 a 09, con sus pruebas.
3. La práctica 12 en local, con su comprobación y su referencia; la medida de la 11; después, el camino
   B si algún servicio cumple, con los pasos para la prueba del autor.
4. `piloto.md` y la sección del módulo en `manual-tasks.md`.
5. Las lecciones en orden, con el punto de control al final.
6. El `README.md` del módulo, el de `codigo/` y el glosario.
7. Revisión final, cuando lleguen los formularios, y "Para el siguiente change".
8. Archivar el change.

## Preguntas abiertas

- La versión exacta de Kafka y la etiqueta de su imagen, que se fijan al implementar con la estable de
  ese día.
- Si hay camino B y con qué servicio, que depende de la comprobación de la decisión 4.
