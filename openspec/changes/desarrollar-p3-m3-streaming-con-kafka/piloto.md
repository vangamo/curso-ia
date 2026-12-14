# Piloto de la Parte III, Módulo 3: medición y revisión

Este fichero recoge los datos del piloto ligero del Módulo 3 de la Parte III, "Streaming con Kafka"
(decisión 13 de `design.md`):

- los datos de producto comprobados;
- una ficha por lección;
- la ficha de la ilustración;
- los formularios del lector;
- el punto de control del autor;
- la revisión final;
- la sección "Para el siguiente change".

No hay revisión temprana: el módulo se redacta completo, pasa su punto de control con el autor y se
revisa al final con los formularios.

## Cómo se usa

1. Al terminar de redactar una lección, copia la [plantilla de ficha](#plantilla-de-ficha) en
   [Fichas por lección](#fichas-por-lección) y rellena todo salvo los campos del lector.
2. Si la lección tiene una ilustración o un esquema de pantalla, copia su
   [plantilla](#plantilla-de-ficha-de-la-ilustración-o-del-esquema) en
   [Fichas de la ilustración y los esquemas](#fichas-de-la-ilustración-y-los-esquemas). El autor la
   dibuja.
3. Al terminar el módulo, anota lo que decida el autor en el [punto de control](#punto-de-control).
4. Cuando el lector termine una lección, copia el [formulario](#formulario-del-lector) en
   [Formularios recibidos](#formularios-recibidos). Las tareas de entrega y recogida están en
   `manual-tasks.md`, en la raíz del repositorio.
5. En la revisión final, pasa a cada ficha la media de los tiempos y las dificultades, aplica las
   [reglas de decisión](#reglas-de-decisión) y anota lo decidido.

## Lectores

Los lectores se identifican con una letra y su perfil, **nunca con su nombre**.

| Lector   | Perfil                                                          | Qué lee        |
| -------- | --------------------------------------------------------------- | -------------- |
| Autor    | Técnico                                                         | Todo el módulo |
| Lector A | Técnico júnior: poca experiencia con IA, agentes y programación | Todo el módulo |

El Lector E no lee este módulo: la Parte III supone que el alumno ya programa. Las prácticas se hacen
en el equipo de cada lector, que anota su sistema operativo, su memoria, si Kafka y Spark le
funcionaron a la vez y el camino que elige en la lección 12.

## Plantilla de ficha

Recuento de palabras sin _frontmatter_, sin bloques de código y sin las URL de los enlaces. Minutos
de lectura = palabras / 150. Para las lecciones con código, el recuento de palabras no incluye los
bloques de código, pero la ficha anota cuántos tiene.

- "Datos de producto comprobados" solo aplica a las lecciones de herramienta (04 y 10) y a las que
  citan versiones, precios o medidas (05, 09, 11 y 12). Las de herramienta anotan también las fuentes
  de demanda de empleo y su fecha.
- "Código y pruebas" solo aplica a las lecciones con código en `codigo/`.

```markdown
#### LL. Título de la lección

| Métrica                               | Valor                                                       |
| ------------------------------------- | ----------------------------------------------------------- |
| Palabras y minutos de lectura         |                                                             |
| Bloques de código                     |                                                             |
| Minutos de actividad (solo prácticas) |                                                             |
| ¿Un solo concepto?                    | Sí / No: segunda idea que apareció                          |
| Secciones forzadas                    | Ninguna / cuáles                                            |
| Ejemplos que cupieron                 | Proyecto conductor / mundo real / contraejemplo             |
| Dudas de metadatos                    | Ninguna / campo y motivo                                    |
| Fugas de volatilidad                  | Ninguna / nombres o cifras que caducan                      |
| ¿Pedía movimiento o interacción?      | No / Sí: por qué                                            |
| Solapes con otros módulos             | Ninguno / módulo y cómo se resuelve                         |
| Datos de producto comprobados         | No aplica / fecha y fuentes                                 |
| Código y pruebas                      | No aplica / ruta, número de pruebas y si pasan              |
| Ilustración o esquema                 | No aplica / fichero y minutos de dibujo (autor)             |
| Términos nuevos del glosario          |                                                             |
| Rondas de revisión con el autor       |                                                             |
| Tiempo medido por los lectores        | Lectura: media / Actividad: media                           |
| Dificultades de los lectores          |                                                             |
```

## Plantilla de ficha de la ilustración o del esquema

Claude la prepara al redactar la lección. El autor dibuja con ella, siguiendo la guía de estilo, y
anota el tiempo. Los esquemas de pantalla llevan además el producto y la fecha de referencia.

```markdown
### Lección MM-LL: ilustración / esquema de pantalla

- **Fichero:** `img/LL-slug.excalidraw` e `img/LL-slug.svg`
- **Producto y fecha de referencia (solo esquemas):** _Producto_, mes de año
- **Pie:**
- **Qué muestra:**
- **Elementos:** formas, de arriba abajo o de izquierda a derecha, con su color
- **Etiquetas:** textos exactos
- **Elemento destacado (violeta):**
- **Texto alternativo:**
- **Coincide con el texto de la lección:** Sí / No: qué difiere
- **Tiempo de dibujo (autor):**
```

## Reglas de decisión

Las del Módulo 2 que aplican a este módulo y tres nuevas, al final. Una regla solo se activa con
señales que se repiten o son claras, porque la muestra de lectores es pequeña.

| Señal                                                                                      | Decisión en la revisión                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| Más de 2.250 palabras o dos ideas principales                                              | Dividir la lección                                                       |
| Menos de 750 palabras                                                                      | Fusionar la lección o revisar el mínimo de 5 minutos                     |
| Sección forzada en la mitad o más de las lecciones de un tipo                              | Hacerla opcional para ese tipo en la plantilla                           |
| Fuga de volatilidad                                                                        | Mover el contenido a la lección de herramienta                           |
| La misma duda de metadatos repetida                                                        | Aclarar la regla en la guía de estilo                                    |
| Un término aparece como "no entendido" en dos o más lecciones                              | Explicarlo antes o en otro lugar del módulo                              |
| El tiempo medido por los lectores difiere claramente de la estimación                      | Corregir la velocidad de lectura de referencia                           |
| Una lección de herramienta repite su lección de concepto o la de concepto nombra productos | Mover el contenido a la lección que le corresponde                       |
| Un lector no consigue ejecutar el código de una lección siguiendo solo el texto            | Revisar los pasos de esa lección                                         |
| Un lector responde "no" a la pregunta de elegir plataforma en la 04 o la 10                | Revisar la sección "Cómo elegir" de la 10 y añadir un caso resuelto      |
| Un lector no consigue tener Kafka y Spark a la vez por memoria                             | Bajar la memoria del *driver* y el *heap* de Kafka, o separar la parte de Spark de la 12 |
| Un lector no entiende por qué el resultado por tiempo de proceso cambia                    | Revisar la 07 y añadir un ejemplo con dos ejecuciones                    |
| Un lector no sabe decir cuándo no usaría *streaming*                                       | Revisar la 11 y añadir un caso resuelto                                  |

## Formulario del lector

```markdown
#### Lección 03-03-LL, Lector X

- **Sistema operativo:**
- **Memoria de tu equipo y si Kafka y Spark funcionaron a la vez:**
- **Tiempo de lectura (minutos):**
- **Tiempo de actividad (minutos, solo prácticas o "Pruébalo"):**
- **Dónde me perdí:**
- **Términos que no entendí:**
- **Qué me sobró o se me hizo largo:**
- **¿El código funcionó siguiendo solo el texto? Si no, en qué paso te atascaste (solo si hay código):**
- **Camino elegido en la 12, y por qué (solo lección 12):**
- **¿Sabrías elegir una plataforma para tu caso con esta lección? (solo lecciones 04 y 10):**
- **La ilustración, ¿me ayudó? (solo la lección que la tenga):**
```

## Datos de producto

Comprobaciones de las tareas 1.1 a 1.12, del 14-12-2026, en el equipo de referencia: un portátil con
un Intel Core i7-10510U (4 núcleos y 8 hilos), 16 GB de RAM y Windows 10, con Python 3.15, uv y
Docker Desktop (WSL 2, 8 CPU y 7,7 GB para Docker).

### Kafka, los clientes y RabbitMQ (tarea 1.1)

- **Kafka:** kafka.apache.org/community/downloads da como estable la 4.4.0 (22-10-2026); también
  mantienen la 4.3.2 y la 4.2.2. La documentación de la 4.4 pide Java 17, 21 o 25 (11 solo para
  clientes y Kafka Streams).
- **Imagen:** `apache/kafka:4.4.0`, 240 MB comprimida y 705 MB en disco. La etiqueta `latest` apunta a
  la 4.3.1: hay que fijar la versión.
- **Cliente de Python:** `confluent-kafka` 2.16.2 (librdkafka 2.16.0), con paquetes para Python 3.15 en
  Windows, macOS y Linux. `pika` 1.5.1 para RabbitMQ: marca `BlockingConnection` como obsoleta y
  recomienda `pika.Connection`, que es la que se usa.
- **Proyecto de uv:** `confluent-kafka>=2.16` y `pika>=1.5` en las dependencias principales; el lock
  queda en 243 paquetes. Ojo: `uv sync` sin más desinstala los grupos opcionales instalados (pasó con
  `dbt` y `bigquery`); se restauraron con `uv sync --group dbt --group bigquery`. Las instrucciones del
  curso usan `uv sync --inexact`.

### Kafka en Docker (tarea 1.2)

- Arranca en unos 10 s. En reposo, con 512 MB de *heap*, ocupa 405 MiB (límite del contenedor, 1 GB).
- Con la consola: crear un *topic* de 3 particiones, escribir 3 mensajes, leerlos desde el principio y
  describirlo (líder 1, réplicas 1, ISR 1). El *topic* sobrevive a recrear el contenedor (volumen).
- El consumidor de consola avisa de que el protocolo nuevo de reparto (KIP-848) está listo para
  producción: lo cuenta la 06.
- En Windows, con `localhost`, el cliente de Python prueba antes IPv6 y tarda 2 s en conectar. Kafka
  anuncia `127.0.0.1` y los programas se conectan a `127.0.0.1:9092`: 0,5 s.

### Spark con el conector de Kafka (tarea 1.3)

- `spark-sql-kafka-0-10_2.13` 4.3.0 necesita `spark-token-provider-kafka-0-10` 4.3.0, `kafka-clients`
  3.9.2 y `commons-pool2` 2.13.1. El `Dockerfile` los descarga de Maven Central y comprueba su SHA-256.
- Imagen `bestiario-spark-kafka:local`: 2,8 GB, unos 10 MB más que la del Módulo 2. Se construye en 5 s.
- El servicio `spark` lleva `init: true`: sin él, cada `docker compose exec` dejaba un proceso `java`
  zombi, porque `sleep` no recoge a sus hijos.
- **Memoria** (`docker stats`):
  - en reposo: Kafka 408 MiB y Spark 67 MiB;
  - trabajo de la 09 escribiendo en la consola mientras el productor envía el día a velocidad 720:
    Kafka 545 MiB y Spark 1,14 GiB;
  - práctica 12 a velocidad 240, con el consumidor de Python a la vez: Kafka 578 MiB y Spark 1,51 GiB.
  Unos 2,1 GB entre los dos contenedores: caben en 8 GB con el *driver* de 1,5 GB del Módulo 2. En el
  equipo de referencia, con otras aplicaciones abiertas, la primera ejecución de la práctica se quedó
  sin memoria: la 04 aconseja cerrar lo que no haga falta.

### Los perfiles opcionales (tarea 1.4)

- **`cluster`:** tres *brokers* que son también controladores (384 MB de *heap* y 768 MB de límite):
  330, 313 y 306 MiB, unos 950 MiB. Un *topic* con 3 réplicas y `min.insync.replicas` 2 reparte los
  líderes entre los tres. Al parar `kafka-2`, su partición pasa a otro líder y la ISR baja a 2; al
  arrancarlo, la ISR vuelve a 3 y el líder no cambia.
- **`ui`:** `kafbat/kafka-ui:v1.5.1` (20-11-2026, Apache 2.0): imagen de 619 MB, 275 MiB con 256 MB de
  *heap*, en el puerto 8085. Muestra los *topics* y el retraso de los grupos, que actualiza cada unos
  30 s. Un grupo solo tiene retraso en las particiones donde ya confirmó una posición.

### RabbitMQ (tarea 1.5)

- `rabbitmq:4.4.1-management-alpine`: 291 MB en disco y 106 MiB en reposo, con los puertos 5672 y
  15672. Tarda unos 30 s en aceptar conexiones ("Server startup complete"): antes, el programa falla.
- RabbitMQ 4.4 ya no admite colas temporales que no sean exclusivas: la cola del ejemplo es duradera.
- `cola_y_registro.py`: el consumidor A lee 5 trabajos de la cola y 5 mensajes del registro; el B, 0 de
  la cola y 5 del registro. En la cola no queda nada.

### El productor y las características (tareas 1.6 y 1.7)

- **Día por defecto:** sábado 18-07-2026, 38.160 eventos y 27.290 encuentros, de 4.412 grupos; se juega
  de 9:00 a 23:30, con el máximo de 18:00 a 21:00. Generarlo tarda unos 46 s y queda en caché en
  `datos/flujo/` (ignorado por Git). Leerlo de los registros daba 20 eventos menos (las líneas cortadas):
  por eso se genera.
- **Envíos:** 38.552, con 392 eventos repetidos y un 5 % desordenado hasta 5 minutos. A velocidad 0 se
  envían en 0,6 a 1,2 s; a 240, en unos 4 minutos; a 720, en 72 s.
- **Parche:** desde las 18:00, el 60 % de las victorias contra el basilisco pasan a derrota (el
  basilisco ganaba el 51 % ese día, con 1.234 encuentros, 689 desde las 18:00).
- **Características:** en flujo, con desorden y repeticiones, salen iguales que por lotes, grupo a
  grupo; el día entero se procesa en 0,7 s.
- **Marca de agua por partición:** con una sola para todo el flujo, un consumidor que leía un atraso
  descartaba como tardíos 32.038 de 38.552 eventos, porque Kafka le entrega las particiones por tandas.

### Los programas de las lecciones 04 a 08 (tarea 1.8)

- **05:** con la clave `grupo_id`, ningún grupo queda repartido en más de una partición; sin clave,
  4.294 de 4.412. Enviar el día entero a un *topic* existente: `acks=0` 1,1 a 1,4 s; `acks=1` 1,5 a
  2,0 s; `acks=all` 1,5 a 2,7 s; `acks=all` con lotes de 20 ms, 0,8 a 0,95 s; idempotente con lotes,
  0,85 a 1,4 s. Con `acks=0` a un *topic* recién creado se pierden cientos de mensajes (de 38.552
  llegaron 37.474 a 38.254 en cinco pruebas); con `acks=all`, ninguno.
- **06:** con el protocolo clásico, en cada reparto todos los consumidores devuelven todas sus
  particiones; con el nuevo (`group.protocol=consumer`), solo se mueven las necesarias.
- **07:** a velocidad 720, con el consumidor parado 10 s a las 17:00, las ventanas por tiempo de evento
  dan la verdad más las repetidas (57 partidas de más); por tiempo de proceso, las 17:00 y las 18:00 se
  quedan casi a cero y las 19:00 suben a unas 2.070.
- **08:** el consumidor se cae tras 15.500 mensajes con 15.000 confirmados y recibe 39.052. Encuentros:
  sumando uno por mensaje, unos 640 de más; quitando repetidos con memoria acotada (unos 800
  identificadores), se escapan unos 280 releídos de más atrás que el margen; con una escritura
  idempotente en SQLite, los 27.290 exactos. DuckDB tardaba unos 100 s en escribir fila a fila; SQLite,
  menos de 1 s.

### Spark Structured Streaming (tarea 1.9)

- Leer el día entero con `availableNow` tarda unos 30 s. Sin deduplicar, las ventanas dan lo mismo que
  la 07; con `dropDuplicatesWithinWatermark`, la verdad hora a hora. No descarta ningún evento.
- **Trampa:** con el filtro de los inicios de partida antes de agrupar, Spark lo adelanta por delante de
  la marca de agua, que solo ve los inicios (el último, a las 20:59) y no todos los eventos (el último,
  a las 23:29): la ventana de las 20:00 no se cierra nunca. Se cuenta con una suma condicional.
- La marca de agua de Spark es una para todo el flujo y se calcula al final de cada lote.

### La práctica 12 (tarea 1.10)

- **Umbral de la alerta:** z ≤ -4 con al menos 30 encuentros en la hora, solo cuando los grupos pierden
  más de lo habitual. Sin parche, en el día por defecto, el 10-03-2026 y el 22-11-2025, las desviaciones
  hacia arriba llegan a z = 4,75 (los grupos mejoran con el tiempo y la tasa del historial es más baja)
  y hacia abajo no pasan de -2,83. Con el parche, el basilisco da z = -6,77, -4,11, -5,87 y -7,44 de
  18:00 a 22:00; a las 22:00, con 46 encuentros, -3,60, y no salta.
- **Resultado:** a velocidad 0 y a 240, con parche, 4.412 grupos que coinciden con los de lotes, 4
  alertas del basilisco (18:00 a 21:00) y «Todo bien». Sin parche, ninguna alerta.
- **Tiempo de ejecución a 240:** el productor, 235 s; todo, unos 5 minutos.
- **Incidencias:** con dos consultas en el trabajo de alertas, el temporizador de espera paraba la
  primera a mitad de lote; se cambió a una consulta con `foreachBatch`. Con el portátil suspendido a
  mitad de la práctica, el trabajo de Spark no se paró después y el consumidor se paró antes de tiempo:
  la lección dice que se repita desde `preparar.py`.

### La medida de la lección 11 (tarea 1.11)

Con la regla del recomendador de la lección (2 derrotas seguidas o más: criatura fácil; 3 victorias
seguidas o más: difícil; si no, normal), sobre los 27.290 encuentros del día por defecto:

| Características         | Retraso medio (minutos de juego) | Decisiones que cambian       |
| ----------------------- | -------------------------------- | ---------------------------- |
| Por lotes cada hora     | 29,6 (máximo 59)                 | 5.291 (19,4 %); 827 sin datos |
| Por lotes cada 15 min   | 7,0 (máximo 14)                  | 2.028 (7,4 %); 16 sin datos   |
| En flujo                | 33 ms de mediana, 45 ms el percentil 99 y 625 ms el máximo | Ninguna |

La latencia del flujo es real: el productor a velocidad 240 y el consumidor de características en el
equipo de referencia, con Kafka en Docker.

### El camino en la nube (tarea 1.12)

Comprobado el 14-12-2026 en las fuentes oficiales, sin crear ninguna cuenta:

- **Confluent Cloud:** no cumple. Su [FAQ de facturación](https://docs.confluent.io/cloud/current/billing/billing-faq.html)
  (actualizada el 16-11-2026) dice que hace falta un medio de pago para crear cualquier recurso, también
  durante la prueba de 400 USD y 30 días.
- **Aiven:** cumple. Su [plan gratuito de Kafka](https://aiven.io/docs/products/kafka/free-tier/kafka-free-tier)
  no pide tarjeta ni tiene límite de tiempo. Límites: un servicio por organización, hasta 5 *topics* de
  2 particiones, 250 KiB/s de entrada y de salida (el [anuncio](https://aiven.io/changelog/6d8b5811-882e-4a87-a346-66fbca7ed709)
  del 10-12-2025 decía 125 KiB/s), retención fija, sin SLA, sin Kafka Connect, y se apaga solo si no se
  usa. Algunas opciones de configuración no se pueden cambiar.
- **Redpanda Serverless:** no cumple para un curso. [Su documentación](https://docs.redpanda.com/redpanda-cloud/get-started/cluster-types/serverless/)
  (modificada el 19-11-2026) ofrece 100 USD de crédito sin tarjeta durante 30 días; después suspende
  los clústeres y, a los 7 días, borra los datos.
- **Camino B con Aiven:** el productor y el consumidor de características, con 2 particiones y a
  velocidad 120: unos 45 KiB/s de media y 96 KiB/s en la hora más cargada (a 240 serían 191 KiB/s). Las
  alertas de Spark quedan en local. Simulado contra el Kafka local con 2 particiones y la configuración
  de la nube: «Todo bien». **Pendiente:** la prueba real del autor, con los pasos preparados. Con su
  resultado se completa la lección 12.

### Plataformas de la lección 10

Consultado el 14-12-2026 en las páginas oficiales:

- **Mensajería, código abierto:** Kafka 4.4.0. Confluent Platform, con la Confluent Community License;
  gratis con un *broker* o 30 días sin límite (confluent.io/product/confluent-platform). Confluent
  pertenece a IBM desde el 17-03-2026 (nota de prensa de IBM). Redpanda 26.3.2 (09-12-2026,
  docs.redpanda.com; el repositorio de GitHub se archivó el 12-11-2026), con la Redpanda Community
  Edition License (actualizada el 05-11-2026): hasta 50 núcleos, sin ofrecerlo como servicio. Pulsar
  5.0.1 (26-10-2026), Apache 2.0. RabbitMQ 4.4.1 (16-11-2026), MPL 2.0, con *streams*, AMQP 0-9-1 y
  1.0, y MQTT; sin protocolo de Kafka.
- **Colas en Kafka:** los *share groups* (KIP-932) están listos para producción desde Kafka 4.2 (anuncio
  de la 4.2.0 en kafka.apache.org); en la 4.1 eran una vista previa.
- **Mensajería, gestionada:** Confluent Cloud: Basic, Standard, Enterprise, Freight y Dedicated
  (confluent.io/pricing). Amazon MSK: Provisioned (Standard y Express) por hora de *broker* y
  almacenamiento, p. ej. kafka.m7g.large a 0,204 $/h en Virginia; Serverless por hora de clúster
  (0,75 $), partición, GB y almacenamiento. Azure Event Hubs: Basic, Standard, Premium y Dedicated;
  el protocolo de Kafka desde Standard. Google Managed Service for Apache Kafka: por vCPU y memoria
  (mínimo 3 vCPU) y almacenamiento. Aiven: Free, Developer desde 35 $/mes, Professional desde 180
  $/mes. Kinesis Data Streams: bajo demanda (0,08 $/GB escrito en Virginia) o por *shard*; no está en
  el nivel gratuito de AWS. Pub/Sub: 40 $/TiB, los primeros 10 GiB al mes gratis.
- **Procesamiento:** Spark 4.3.0 (30-10-2026), con el modo en tiempo real para consultas con estado,
  unos 100 ms. Flink 2.3.1 (05-12-2026). Kafka Streams, biblioteca de Java de Kafka. ksqlDB, Confluent
  Community License, sin contribuciones externas. RisingWave 3.1.2, Apache 2.0. Materialize, BSL 1.1
  (Apache 2.0 a los 4 años), gratis en un nodo hasta 24 GiB de memoria. Amazon Managed Service for
  Apache Flink, 0,11 $ por KPU y hora en Virginia. Confluent Cloud para Flink, 0,21 $ por CFU y hora
  (docs.confluent.io, facturación de Flink). Databricks: Lakeflow, sobre Spark Declarative Pipelines.

### Demanda de empleo (criterio de elección)

Consultado el 14-12-2026 en ITJobsWatch: ofertas fijas en el Reino Unido, seis meses hasta esa fecha.
Es la única fuente encontrada que mide todas las herramientas con el mismo método:

| Herramienta | Ofertas | % de las ofertas |
| --- | --- | --- |
| Kafka | 591 | 0,48 % |
| Apache Spark | 246 | 0,20 % |
| RabbitMQ | 166 | 0,13 % (Kafka aparece en 105 de ellas, el 63 %) |
| Amazon Kinesis | 58 | 0,047 % |
| Apache Flink | 32 | 0,026 % (Kafka en 19, Spark en 16) |
| Amazon MSK | 20 | 0,016 % |
| Apache Pulsar | 2 | 0,002 % |

Spark Streaming no aparece por separado (0 ofertas), ni Pub/Sub, Event Hubs o Kafka Streams. En los
análisis de ofertas de ingeniería de datos de 2026, Kafka está entre el 12 % y el 38 % según la muestra
(huntr.co, 120.044 ofertas: 11,9 %; dev.to, 6.877: 17 %), y Flink solo se mide en una muestra de 78
ofertas: 19 %, frente al 49 % de Spark.

Conclusión: Kafka es la plataforma de mensajería más pedida, funciona en un portátil de 8 GB y la
hablan casi todos los servicios gestionados. Flink se pide mucho menos que Spark: el módulo usa Spark
Structured Streaming, como decidió el autor, y la lección 10 lo explica.

## Fichas por lección

Términos nuevos del glosario en el módulo: 24, más un sentido nuevo en "Partición".

#### 01. Lotes y flujos

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.384 palabras, 9,2 min |
| Bloques de código | 1 (1 de mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (el recomendador y el informe) / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna: las cifras son del día por defecto |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 2, lección 01 (lotes): se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No |
| Términos nuevos del glosario | 2: *streaming* y evento |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 02. Eventos y el registro de solo anexado

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.348 palabras, 9,0 min |
| Bloques de código | 2 (1 de JSON y 1 de mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí, con el contraste entre cola y registro (decisión 15) |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna: no nombra productos |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte II, 02-05-09 (colas y *workers*): se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No |
| Términos nuevos del glosario | 2: registro de solo anexado y *offset* (cola, *worker* y JSON Lines ya existían) |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 03. La arquitectura de Kafka

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.630 palabras, 10,9 min |
| Bloques de código | 3 (1 de bash y 2 de salida, en el "Pruébalo" opcional del clúster) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Kafka 4.0 y el fin de ZooKeeper (2025): es historia, no caduca |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Perfil `cluster` del `compose.yaml` de la 04; salidas comprobadas con `MSYS_NO_PATHCONV=1` |
| Ilustración o esquema | Sí: `img/03-arquitectura-de-kafka`, pendiente del autor |
| Términos nuevos del glosario | 10: Kafka, *topic*, *broker*, líder, réplica, KRaft, *topic* compactado, productor, consumidor y grupo de consumidores; se amplía "Partición" |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 04. Kafka en tu equipo

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.600 palabras, 10,7 min |
| Bloques de código | 13 (9 de bash y 4 de salida) |
| Minutos de actividad (solo prácticas) | Unos 15 min |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (Kafka por programador) / contraejemplo (`latest` sin fijar) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Esperadas: versión de Kafka, imagen, memoria y Kafka UI (lección `volatil`) |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte II, Módulo 4 (Docker) y Módulo 2, lección 05 (imagen de Spark): se enlazan |
| Datos de producto comprobados | 14-12-2026: kafka.apache.org, Docker Hub y PyPI (ver tareas 1.1 a 1.4). Demanda: ver "Demanda de empleo" |
| Código y pruebas | `04-kafka-en-tu-equipo/`: `compose.yaml`, `Dockerfile` y `primer_mensaje.py`, con 1 prueba `servicio` que pasa |
| Ilustración o esquema | No |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 05. Productores

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.412 palabras, 9,4 min |
| Bloques de código | 4 (1 de Python, 1 de bash y 2 de salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (pagos y métricas) / contraejemplo (productores en Java y Python) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Los tiempos son del equipo de referencia y varían entre ejecuciones; se dice |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 5 (registro de esquemas): se nombra sin desarrollar |
| Datos de producto comprobados | Medidas de la tarea 1.8 (14-12-2026) |
| Código y pruebas | `05-productores/productores.py`, con 1 prueba `servicio` que pasa |
| Ilustración o esquema | No |
| Términos nuevos del glosario | Ninguno (productor ya en la 03) |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 06. Consumidores y grupos de consumidores

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.335 palabras, 8,9 min |
| Bloques de código | 7 (1 de Python, 1 de mermaid, 2 de bash y 3 de salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (reparto los viernes) / contraejemplo (confirmar antes de procesar) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | El protocolo KIP-848 es de Kafka 4.0; estable |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `06-consumidores-y-grupos-de-consumidores/grupo.py`, con 1 prueba `servicio` que pasa |
| Ilustración o esquema | No |
| Términos nuevos del glosario | 2: reequilibrio y retraso del consumidor |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 07. El tiempo, las ventanas y el estado

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.465 palabras, 9,8 min |
| Bloques de código | 4 (1 de mermaid, 1 de Python, 1 de bash y 1 de salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (vibración de máquinas) / contraejemplo (tiempo de proceso) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | Sí: la marca de agua se entendería mejor viéndola avanzar; el diagrama de Mermaid y la salida lo suplen |
| Solapes con otros módulos | No aplica |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `07-el-tiempo-las-ventanas-y-el-estado/ventanas.py`, con 2 pruebas sin Kafka que pasan |
| Ilustración o esquema | No |
| Términos nuevos del glosario | 4: tiempo de evento, tiempo de proceso, ventana y marca de agua (segundo sentido) |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 08. Entregas repetidas y desorden

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.449 palabras, 9,7 min |
| Bloques de código | 3 (1 de bash, 1 de salida y 1 de Python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (*topic* compactado) / mundo real (correos de pedidos) / contraejemplo (puntos de fidelidad) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 1, lección 12 (idempotencia): se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `08-entregas-repetidas-y-desorden/repetidos.py`, con 2 pruebas sin Kafka que pasan |
| Ilustración o esquema | No |
| Términos nuevos del glosario | 1: garantía de entrega |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 09. Spark Structured Streaming

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.384 palabras, 9,2 min |
| Bloques de código | 6 (2 de Python, 2 de bash y 2 de salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (ventas por producto) / contraejemplo (fraude en 10 ms) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Memoria de Spark y Kafka en el equipo de referencia |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 2, lección 06 (DataFrames): se enlaza sin repetir |
| Datos de producto comprobados | Medidas de la tarea 1.9 (14-12-2026) |
| Código y pruebas | `09-spark-structured-streaming/ventanas_spark.py`, con 2 pruebas `servicio` que pasan en el contenedor |
| Ilustración o esquema | No |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 10. Las plataformas de streaming hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 2.010 palabras, 13,4 min |
| Bloques de código | 4 (3 de bash y 1 de salida) |
| Minutos de actividad (solo prácticas) | Unos 10 min el "Pruébalo" opcional con RabbitMQ |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (logística con RabbitMQ y Kafka) / contraejemplo (Pulsar en un equipo pequeño) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Esperadas: versiones, licencias, precios, planes gratuitos y demanda (lección `volatil`) |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 1 (almacenes de datos) y Módulo 2, lección 10: se enlazan por la forma de contratar |
| Datos de producto comprobados | 14-12-2026: ver "Plataformas de la lección 10" y "Demanda de empleo" |
| Código y pruebas | `10-las-plataformas-de-streaming-hoy/cola_y_registro.py`, con 1 prueba `servicio` que pasa con RabbitMQ encendido |
| Ilustración o esquema | No |
| Términos nuevos del glosario | 2: cola de mensajes y RabbitMQ |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 11. El streaming en los sistemas de IA

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.372 palabras, 9,1 min |
| Bloques de código | 4 (1 de Python, 1 de bash y 2 de salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (vídeo) / contraejemplo (bajas semanales) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV (recomendación), Parte VI (RAG), Parte VII (despliegue y observabilidad) y Parte II (API de LLM): se enlazan |
| Datos de producto comprobados | Medida de la tarea 1.11 (14-12-2026) |
| Código y pruebas | `11-el-streaming-en-los-sistemas-de-ia/frescura.py`, con 2 pruebas sin Kafka que pasan |
| Ilustración o esquema | No |
| Términos nuevos del glosario | 1: característica |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 12. Características y alertas en tiempo real

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.849 palabras, 12,3 min |
| Bloques de código | 17 (10 de bash, 4 de salida, 1 de mermaid, 1 de JSON y 1 de Python) |
| Minutos de actividad (solo prácticas) | Unos 60 min, unos 10 de ejecución |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (banco) / contraejemplo (la alerta de las 22:00) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Camino B: límites del plan gratuito de Aiven |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 2 (historial de grupos): se usa su Parquet |
| Datos de producto comprobados | Medidas de la tarea 1.10 (14-12-2026) y camino B (tarea 1.12); pendiente la prueba del autor |
| Código y pruebas | `12-caracteristicas-y-alertas-en-tiempo-real/`: 4 programas y `referencia.json`, con 2 pruebas `servicio` (una en el equipo y otra en el contenedor) que pasan; práctica completa a velocidades 0 y 240: «Todo bien» |
| Ilustración o esquema | No |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

#### 13. Repaso

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.568 palabras, 10,5 min |
| Bloques de código | 1 (1 de Python, en las soluciones) |
| Minutos de actividad (solo prácticas) | Unos 45 min |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | No aplica (repaso) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | El reto no se incluye en `codigo/`: es para el alumno |
| Ilustración o esquema | No |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente del Lector A |
| Dificultades de los lectores | Pendiente del Lector A |

## Fichas de la ilustración y los esquemas

### Lección 03-03: ilustración

- **Fichero:** `img/03-arquitectura-de-kafka.excalidraw` e `img/03-arquitectura-de-kafka.svg`
- **Pie:** ninguno; el texto alternativo y el párrafo anterior la explican.
- **Qué muestra:** cómo se reparte un *topic* en un clúster de tres *brokers*, con sus réplicas y
  líderes, y cómo lo leen dos grupos de consumidores con sus propios *offsets*.
- **Elementos:** de izquierda a derecha:
  - dos productores (rectángulos grises) con flechas hacia el clúster;
  - en el centro, el clúster: tres *brokers* (rectángulos grandes), cada uno con tres cajas de
    partición (P0, P1, P2); en cada *broker*, una de las cajas es la líder y las otras dos, seguidoras;
    arriba, uno de los *brokers* marcado como controlador, con un rótulo de metadatos;
  - a la derecha, dos grupos de consumidores (recomendador e informe), cada uno con su lista de
    *offsets* por partición, con flechas que salen de las líderes.
- **Etiquetas:** «Productores», «Clúster de Kafka», «Broker 1», «Broker 2», «Broker 3»,
  «partidas P0», «partidas P1», «partidas P2», «líder», «seguidora», «Controlador (metadatos del
  clúster)», «Grupo recomendador», «Grupo informe», «offset».
- **Elemento destacado (violeta):** las tres réplicas líderes, una en cada *broker*.
- **Texto alternativo:** el de la lección: «La arquitectura de Kafka. A la izquierda, dos productores
  escriben eventos de partidas. En el centro, un clúster de tres brokers; el topic partidas tiene tres
  particiones, y cada partición tiene una réplica líder en un broker y dos seguidoras en los otros dos,
  de modo que cada broker es líder de una partición. Arriba, el controlador, uno de los brokers, lleva
  los metadatos del clúster. A la derecha, dos grupos de consumidores, el recomendador y el informe,
  leen el topic cada uno con sus propios offsets.»
- **Coincide con el texto de la lección:** Sí
- **Tiempo de dibujo (autor):** Pendiente

## Punto de control

Lo que decide el autor al terminar el módulo (tarea 6.4).

Pendiente.

## Formularios recibidos

Pendiente.

## Revisión final

Pendiente de los formularios del lector.

## Para el siguiente change

Escrito el 14-12-2026, antes de los formularios del Lector A y de la prueba del camino B. Si la
revisión final cambia algo de esta lista, se actualiza aquí.

### Lo que deja en `codigo/comun/`, para la Parte IV

- `comun/flujo.py`: `load_day()` genera un día de partidas con el simulador del Módulo 2, sin líneas
  cortadas, y lo guarda en `proyectos/el-bestiario/datos/flujo/` (ignorado por Git). `apply_patch()`
  desequilibra una criatura desde una hora; `schedule()` añade el desorden y las repeticiones de forma
  reproducible; `produce()` lo envía a Kafka al ritmo del juego. Se ejecuta con
  `uv run python -m comun.flujo`, con `--parche`, `--criatura`, `--muy-tardios` y `--escribir-verdad`.
- `comun/caracteristicas.py`: `FeatureCalculator` calcula en flujo las características de cada grupo
  (encuentros, victorias, derrotas, huidas, rachas, encuentros de la última hora, última criatura y
  región), con marca de agua por partición y deduplicación; `batch_features()` da lo mismo por lotes.
  El recomendador de la Parte IV puede entrenar con `batch_features()` sobre el historial y servir con
  el *topic* `caracteristicas-grupos`, con la garantía de que se calculan igual.
- `comun/kafka.py`: la conexión, en local o en la nube (`KAFKA_USAR_NUBE=1` y las variables
  `KAFKA_NUBE_*`, documentadas en `.env.example`), y `recreate_topic()`.

### Contenedores y dependencias añadidos

- En `codigo/03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo/compose.yaml`: `apache/kafka:4.4.0`
  (un *broker* KRaft, 512 MB de *heap*, límite de 1 GB, volumen `kafka-datos`) y los perfiles `spark`
  (`bestiario-spark-kafka:local`, sobre `bestiario-spark:local` del Módulo 2 con el conector de Kafka y
  sus dependencias descargados al construir), `cluster` (tres *brokers*), `ui` (kafbat Kafka UI 1.5.1)
  y `rabbitmq` (`rabbitmq:4.4.1-management-alpine`). No entran en el `compose.yaml` del curso.
- El proyecto de uv añade `confluent-kafka` y `pika` a las dependencias principales.
- Las pruebas `servicio` del módulo se ejecutan en el equipo y en el contenedor de Spark, cada una
  donde tiene lo que necesita (`importorskip`); `codigo/README.md` lo explica.

### Lo pendiente de este módulo

- La prueba del camino B en Aiven, que hace el autor con los pasos preparados. Con su resultado se
  completan la lección 12 (marca `PENDIENTE_B`), su ficha y la sección del camino en la nube.
- La ilustración de la lección 03, del autor.
- El punto de control (6.4), los formularios del Lector A (7.1) y la aplicación de las reglas de
  decisión (7.2).
- La revisión de versiones, precios y planes de las lecciones `volatil` (04 y 10) y del plan gratuito
  de Aiven (12) en la fecha de `revisado`.
- La memoria: con Kafka y Spark a la vez, unos 2,1 GB; el equipo de referencia se quedó sin memoria con
  otras aplicaciones abiertas. Si un lector lo sufre, la decisión puede ser bajar la velocidad del
  productor o añadir a `alertas.py` un modo que procese el *topic* al final, con `availableNow`, como
  `ventanas_spark.py --hasta-el-final`.

### Una práctica con una cola real, para la Parte VI

Decisión 15: el módulo contrasta la cola y el registro, y deja RabbitMQ como "Pruébalo" opcional. La
práctica de repartir trabajos entre *workers* con una cola real queda para la Parte VI, cuando una
aplicación encole llamadas a un LLM (con reintentos, prioridades y mensajes apartados tras varios
fallos). Lo que ya existe: `pika` en el proyecto de uv, el perfil `rabbitmq` del `compose.yaml` de la
lección 03-03-04 (106 MB en reposo; tarda unos 30 segundos en aceptar conexiones, y RabbitMQ 4.4 solo
admite colas duraderas si se comparten), y los *share groups* de Kafka como alternativa, listos para
producción desde Kafka 4.2. El change de la Parte VI debe enlazar 02-05-09 y 03-03-02.

### Fuera de alcance, para los módulos siguientes

- El *streaming* de *tokens* de los LLM: Parte V y Parte VII, Módulo 4. El módulo solo lo distingue.
- Las cuentas de la nube y los Kafka gestionados de pago: Módulo 4.
- El registro de esquemas y la evolución de esquemas: Módulo 5.
- Los almacenes de características como producto, el entrenamiento y el servicio de modelos: Parte IV y
  Parte VII.
- La detección de deriva y las alertas en producción como disciplina: Parte VII, Módulo 3.
- Un clúster de varios *brokers* con replicación real, la seguridad de Kafka (TLS, SASL, ACL) más allá
  del camino en la nube, y Kafka Connect.
- Escribir trabajos en Flink, Kafka Streams o ksqlDB.
- Las tareas pendientes de los Módulos 1 y 2, que siguen en sus changes y en `manual-tasks.md`.
