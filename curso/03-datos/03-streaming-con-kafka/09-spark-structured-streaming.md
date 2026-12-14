---
id: 03-03-09
titulo: "Spark Structured Streaming"
parte: 03
modulo: 03
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-02-06, 03-03-07, 03-03-08]
volatilidad: estable
revisado: 2026-12
---

# Spark Structured Streaming

## Qué vas a aprender

- Cómo trata Spark un flujo como una tabla que no deja de crecer, con los mismos DataFrames del Módulo 2.
- Cómo se leen eventos de Kafka y se cuentan en ventanas con marca de agua, sin programar el estado a mano.
- Qué son los modos de salida, los disparadores y los puntos de control, y qué diferencias hay con el
  programa en Python de la lección 07.

## La idea clave

Spark Structured Streaming trata un flujo como una tabla a la que siempre llegan filas nuevas. Escribes
la consulta con DataFrames, como en el Módulo 2, y Spark la ejecuta una y otra vez sobre lo que llega,
en microlotes. Las ventanas, la marca de agua, el estado y los repetidos, que en las lecciones 07 y 08
programaste a mano, son aquí unas pocas líneas.

## Explicación

### Una tabla que no termina

En [DataFrames con PySpark](../02-big-data-hadoop-y-spark/06-dataframes-con-pyspark.md) leías una
carpeta de registros con `spark.read` y obtenías un DataFrame con un número fijo de filas. Con
`spark.readStream`, el DataFrame no tiene fin: cada vez que llegan mensajes al *topic*, son filas nuevas
de la misma tabla. Las transformaciones (`select`, `where`, `groupBy`) se escriben igual. Lo que cambia
es el final: en lugar de `collect` o `write`, una consulta en flujo se arranca con `writeStream...start()`
y se queda trabajando.

Por dentro, Spark hace lo que viste en la lección 01: un **microlote** cada pocos segundos. Mira qué
*offsets* nuevos hay en Kafka, lee esos mensajes, actualiza el estado y escribe el resultado. Es el
mismo motor del Módulo 2, con sus particiones, sus tareas y su *shuffle*, repitiendo un lote pequeño.

### Leer de Kafka

El programa de la lección,
[`ventanas_spark.py`](../../../codigo/03-datos/03-streaming-con-kafka/09-spark-structured-streaming/ventanas_spark.py),
hace lo mismo que el de la lección 07: cuenta las partidas que empiezan en cada hora. Lee el *topic*
así:

```python
def read_stream(spark: SparkSession, topic: str = TOPIC) -> DataFrame:
    return (
        spark.readStream.format("kafka")
        .option("kafka.bootstrap.servers", BOOTSTRAP)   # kafka:19092, dentro de Docker
        .option("subscribe", topic)
        .option("startingOffsets", "earliest")
        .load()
        # Cada mensaje es un evento en JSON: lo leemos con el esquema de los registros de partidas
        .select(F.from_json(F.col("value").cast("string"), EVENT_SCHEMA).alias("evento"))
        .select("evento.*")
    )
```

El conector de Kafka devuelve una fila por mensaje, con la clave, el valor (en bytes), el *topic*, la
partición, el *offset* y la marca de tiempo. Con `from_json` y el esquema de eventos del Módulo 2, el
valor se convierte en columnas.

### Ventanas con marca de agua

La cuenta por horas, con la marca de agua y los repetidos:

```python
def games_per_hour(events: DataFrame, margin_min: float = 10, deduplicate: bool = False) -> DataFrame:
    events = events.withWatermark("ts", f"{int(margin_min)} minutes")
    if deduplicate:
        # Recuerda cada evento_id solo mientras la marca de agua no lo deje atrás: memoria acotada
        events = events.dropDuplicatesWithinWatermark(["evento_id"])
    return (
        events.groupBy(F.window("ts", "1 hour"))
        .agg(F.sum(F.when(F.col("tipo_evento") == "inicio_partida", 1).otherwise(0)).alias("partidas"))
        .where(F.col("partidas") > 0)
        .select(F.date_format("window.start", "HH:mm").alias("hora"), "partidas")
    )
```

- `withWatermark("ts", "10 minutes")` declara la columna de tiempo de evento y el margen. Con eso, Spark
  sabe cuándo cerrar cada ventana y cuándo olvidar su estado.
- `window("ts", "1 hour")` es una ventana fija de una hora; con un tercer argumento, `window("ts", "1
  hour", "15 minutes")`, sería deslizante.
- `dropDuplicatesWithinWatermark` quita los repetidos por `evento_id`, recordando cada uno solo
  mientras la marca de agua no lo deje atrás: el deduplicador de la lección 08, en una línea.

Fíjate en que no filtra los inicios de partida antes de agrupar, sino que los cuenta con una suma
condicional. Con un `where` delante, el optimizador de Spark lo movería por delante de la marca de agua,
y la marca de agua solo vería los inicios de partida, el último a las 20:59, en lugar de todos los
eventos, el último a las 23:29. La ventana de las 20:00 no se cerraría nunca. Es un fallo silencioso:
no da error, solo falta un resultado. La regla es que la marca de agua vea todos los eventos.

### Modos de salida, disparadores y puntos de control

Al arrancar la consulta eliges tres cosas:

- **El modo de salida.** `append` escribe cada ventana una vez, cuando se cierra: es el que usa el curso,
  y el único que admiten destinos como los ficheros. `update` escribe cada ventana cada vez que cambia,
  y `complete`, la tabla entera en cada microlote.
- **El disparador** (*trigger*): cada cuánto se lanza un microlote, por ejemplo cada 5 segundos. Con
  `availableNow`, procesa todo lo que hay y se para: un lote, con el mismo código del flujo.
- **El punto de control** (*checkpoint*): una carpeta donde Spark guarda por qué *offset* va en cada
  partición y el estado de las ventanas abiertas. Si la consulta se para y vuelve a arrancar, sigue
  donde lo dejó, sin perder ni repetir nada en su resultado. Si borras la carpeta, empieza de cero.
  Los del curso están en `proyectos/el-bestiario/datos/flujo/puntos-de-control/`, que Git ignora.

### Ejecutarlo

Con Kafka y Spark encendidos (lección 04), primero en modo lote: envía el día de golpe y procesa todo
lo que hay en el *topic* con `availableNow`. Desde `codigo/` y desde la carpeta de la lección 04:

```bash
uv run python -m comun.flujo --velocidad 0
docker compose exec spark python 03-datos/03-streaming-con-kafka/09-spark-structured-streaming/ventanas_spark.py --hasta-el-final
```

```text
Partidas que empiezan en cada hora (con repetidos):
  hora   Spark   verdad   con repetidos
  09:00      31       30              31
  10:00      42       42              42
  ...
  19:00     555      551             555
  20:00   1.191    1.172           1.191

Las ventanas cerradas coinciden con lo esperado: sí
```

Son las mismas cifras que el programa en Python de la lección 07, con las mismas 57 partidas de más.
Con `--deduplicar`, Spark coincide con la verdad en cada hora: 30, 42... 1.172. Tarda unos 30 segundos,
casi todo en arrancar.

Después, en flujo: arranca la consulta, que escribe cada ventana en la consola al cerrarse, y en otra
terminal envía el día a velocidad 720:

```bash
docker compose exec spark python 03-datos/03-streaming-con-kafka/09-spark-structured-streaming/ventanas_spark.py
uv run python -m comun.flujo --velocidad 720
```

```text
-------------------------------------------
Batch: 3
-------------------------------------------
+-----+--------+
|hora |partidas|
+-----+--------+
|09:00|31      |
+-----+--------+
```

Cada pocos segundos aparece una hora nueva, cuando la marca de agua pasa su final, hasta la de las
20:00. Para pararlo, Ctrl+C. En el equipo de referencia, con el productor enviando, Spark llegó a usar
1,14 GB de memoria y Kafka 545 MB.

### Python a mano y Spark

| | Python a mano (07 y 08) | Spark Structured Streaming |
| --- | --- | --- |
| Código | Unas 40 líneas por cálculo, con el estado a la vista | Unas 10, con DataFrames |
| Estado y reinicios | En memoria: si el programa cae, se pierde | En el punto de control: sigue donde lo dejó |
| Marca de agua | Por partición, como la programaste | Una para todo el flujo, la más alta, calculada al final de cada microlote |
| Latencia | Milisegundos, evento a evento | Segundos, por microlote |
| Escalar | Varias copias en un grupo de consumidores | Las tareas de Spark, en uno o en muchos nodos |

La marca de agua de Spark merece un aviso. Si un microlote lee una partición muy por delante de otra,
la marca de agua avanza con la más adelantada, y lo que llegue después de las otras puede quedar fuera.
Con lotes grandes no pasa; si limitas el tamaño de cada microlote (`maxOffsetsPerTrigger`) para leer un
atraso enorme, compruébalo.

## Ejemplos

### En el proyecto conductor

La práctica 12 usa Spark para las alertas de equilibrio: ventanas de una hora por criatura, con los
repetidos quitados, unidas con la tasa de victorias habitual de cada criatura, que se lee del Parquet
del historial de grupos del Módulo 2. El resultado se escribe en otro *topic* de Kafka, `alertas`.

### En el mundo real

Una empresa de comercio electrónico calcula, cada minuto, las ventas de cada producto de la última
hora con Spark Structured Streaming, leyendo los pedidos de Kafka. Los mismos DataFrames, con
`availableNow`, recalculan cada noche el día entero desde el *topic*, por si algo falló: un código para
el flujo y para el lote.

### Contraejemplo o caso límite

Un equipo necesita decidir en menos de 10 milisegundos si un pago es fraudulento. Con microlotes de un
segundo, Spark no llega: cada evento espera a su lote. Para eso hace falta un motor evento a evento,
como Flink o Kafka Streams, o un consumidor propio. Las verás en la lección 10.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa Spark Structured Streaming si ya usas Spark y unos segundos de latencia bastan.
- Úsalo cuando el estado tenga que sobrevivir a los reinicios sin que lo programes tú.
- Aprovéchalo para tener un solo código para el flujo y para recalcular por lotes.

**Cuándo no:**

- No lo uses si necesitas milisegundos por evento.
- No lo uses para algo que cabe en un consumidor de 50 líneas: arrancar Spark cuesta memoria y segundos.
- No filtres antes de la marca de agua: deja que vea todos los eventos.

## Resumen

- Spark trata un flujo como una tabla que crece, con los DataFrames del Módulo 2, en microlotes.
- `withWatermark`, `window` y `dropDuplicatesWithinWatermark` sustituyen al estado programado a mano.
- El modo de salida, el disparador y el punto de control deciden qué se escribe, cuándo y cómo se sigue
  tras un reinicio.
- Con `availableNow`, el mismo código procesa todo lo que hay y se para, como un lote.
- Spark coincide con el programa en Python, y con la deduplicación, con la verdad.

## Siguiente lección

[Las plataformas de streaming hoy](10-las-plataformas-de-streaming-hoy.md)
