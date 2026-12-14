---
id: 03-02-13
titulo: "Repaso: Big Data con Hadoop y Spark"
parte: 03
modulo: 02
nivel: intermedio
tipo: practica
esencial: pendiente
prerrequisitos: [03-02-01, 03-02-02, 03-02-03, 03-02-04, 03-02-05, 03-02-06, 03-02-07, 03-02-08, 03-02-09, 03-02-10, 03-02-11, 03-02-12]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Big Data con Hadoop y Spark

## Qué vas a repasar

- [El problema del Big Data](01-el-problema-del-big-data.md): cuándo no cabe en un equipo, y escalar
  en vertical o en horizontal.
- [Procesamiento distribuido](02-procesamiento-distribuido.md): partir, llevar el cálculo a los datos,
  juntar y tolerar fallos.
- [Hadoop: HDFS, MapReduce y por qué existió](03-hadoop-hdfs-mapreduce-y-por-que-existio.md): mapeo,
  mezcla y reducción.
- [La arquitectura de Spark](04-la-arquitectura-de-spark.md): *driver*, ejecutores, evaluación perezosa,
  trabajos, etapas y tareas.
- [Spark en tu equipo](05-spark-en-tu-equipo.md): el contenedor, la interfaz web y los registros de
  partidas.
- [DataFrames con PySpark](06-dataframes-con-pyspark.md): leer, transformar, escribir y evitar las UDF.
- [Spark SQL](07-spark-sql.md): vistas, el mismo plan y las funciones de ventana.
- [Particiones, *shuffle* y rendimiento](08-particiones-shuffle-y-rendimiento.md): difusión, caché,
  sesgo y ficheros pequeños.
- [Procesa un corpus de texto con Spark](09-procesa-un-corpus-de-texto-con-spark.md): palabras,
  palabras vacías y menciones.
- [Las plataformas de Big Data hoy](10-las-plataformas-de-big-data-hoy.md): motores, servicios
  gestionados y Databricks Free Edition.
- [Cuándo no usar Spark](11-cuando-no-usar-spark.md): la medida frente a DuckDB y las reglas para
  decidir.
- [Procesa los registros de partidas: Spark o Databricks](12-procesa-los-registros-de-partidas-spark-o-databricks.md):
  el trabajo completo, en dos caminos.

## La idea clave

Cuando los datos no caben en un equipo, se parten en particiones, se procesan en paralelo en varias
máquinas y se juntan los resultados. Lo caro es moverlos entre máquinas, el *shuffle*. Spark organiza
ese trabajo: describe los pasos sin ejecutarlos, los optimiza y los reparte en trabajos, etapas y
tareas. Pero repartir tiene un coste fijo, y con datos que caben en un equipo una herramienta de un
solo equipo es más rápida. El criterio es tan importante como la herramienta.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. Tienes 40 GB de ventas en Parquet y un portátil de 16 GB de RAM. Un compañero dice que "eso es Big
   Data" y propone montar un clúster. ¿Qué le preguntarías antes, y qué probarías primero?
2. Quieres saber cuántas veces aparece cada región en mil millones de eventos repartidos en diez
   máquinas. ¿Cómo lo harías para mover por la red lo menos posible?
3. En el MapReduce de la lección 03, los datos intermedios pesaban 7,4 MB, más que los 5,2 MB del
   texto. ¿Por qué? ¿Qué hacía Hadoop con ellos que hizo a Spark tanto más rápido?
4. Escribes en la consola `eventos = spark.read.parquet(...)`, después `julio = eventos.where(...)` y
   `por_region = julio.groupBy("region").count()`. ¿Cuándo empieza Spark a leer los datos? ¿Cuántas
   etapas tendrá `por_region.show()`, y por qué?
5. Un compañero ejecuta el contenedor del curso y no puede abrir `http://spark:4040`, la dirección que
   escribe la consola de PySpark. ¿Qué le dices?
6. ¿Qué tiene de malo este código?

   ```python
   @F.udf(returnType=StringType())
   def to_upper(text):
       return text.upper() if text else None

   events.withColumn("region_mayus", to_upper("region")).collect()
   ```

7. ¿Es más rápida esta consulta con `spark.sql` o escrita con DataFrames? ¿Cómo lo comprobarías?

   ```sql
   SELECT region, COUNT(*) FROM eventos WHERE tipo_evento = 'encuentro' GROUP BY region
   ```

8. Unes una tabla de mil millones de compras con una de 300 tiendas. El trabajo tarda mucho y, en la
   interfaz web, una tarea de la última etapa tarda cuarenta minutos mientras las demás tardan uno.
   ¿Qué dos problemas puede haber y cómo los atacarías?
9. En la práctica 09, las palabras más frecuentes de los Fiordos Grises eran "stanza", "line" y "cf".
   ¿Es un error del programa? ¿Qué harías?
10. Tu empresa tiene todos sus datos en AWS, en S3, y nadie mantiene servidores. Necesitáis consultar
    con SQL, de vez en cuando, tablas de un lago de datos de varios terabytes. ¿Qué tipo de servicio de
    la lección 10 buscarías?
11. En la lección 11, sin límite de memoria, DuckDB tardó 16,3 s pero llegó a 4,7 GB. Con un límite
    de 2 GB tardó 26,4 s. ¿Qué hizo distinto, y cuál elegirías en un portátil de 8 GB?
12. En la práctica 12, ¿por qué se comparan totales con una referencia y no los ficheros que escribe
    Spark? ¿Y por qué las tablas finales se escriben con PyArrow y no con `df.write.parquet`?

### Reto

Añade a la práctica 12 una tercera tabla, `criaturas_por_mes`: una fila por criatura y mes, con los
encuentros, las victorias y la tasa de victoria redondeada a tres decimales. Debe:

- ser una función nueva en `registros.py`, que reciba los eventos limpios;
- tener una prueba en `test_registros.py` que compare su resultado con un cálculo en Python sin Spark,
  sobre los registros diminutos de las demás pruebas;
- guardarse con `save_table` en una carpeta temporal, no en `proyectos/`.

Después, calcula la misma tabla con DuckDB sobre el Parquet de eventos limpios, y comprueba que da lo
mismo.

## Resumen

- Big Data es el punto en que los datos no se procesan en un equipo a tiempo; hasta entonces, basta
  una herramienta de un solo equipo.
- Repartir funciona cuando cada trozo se procesa por separado; mezclar datos entre máquinas es lo más
  caro.
- Hadoop repartió el trabajo en máquinas baratas escribiendo en disco entre pasos; Spark lo hace en
  memoria y con un plan que optimiza.
- En Spark, las transformaciones describen y las acciones ejecutan; un *shuffle* separa etapas y cada
  partición es una tarea.
- SQL y DataFrames dan el mismo plan; las UDF de Python son lentas.
- Difusión, pocas cachés, claves sin sesgo y ficheros grandes: los trucos de rendimiento más comunes.
- Spark gestionado es el mismo Spark; DuckDB gana en un solo equipo.

## Siguiente lección

[Módulo 3. Streaming con Kafka](../03-streaming-con-kafka/README.md)

## Soluciones

1. Le preguntaría qué hay que hacer con los datos, cada cuánto y en cuánto tiempo. 40 GB en Parquet
   no caben en la memoria de pandas, pero DuckDB o Polars los procesan en un portátil leyendo por
   columnas y por trozos. Probaría primero DuckDB con las consultas reales y mediría el tiempo y la
   memoria. Solo si no llega, una máquina más grande, y después un clúster.

2. Que cada máquina cuente las regiones de sus propios eventos, y que solo se envíen esos recuentos
   parciales: unas pocas filas por máquina, en lugar de mil millones de eventos. Después, se suman los
   recuentos de cada región. Es la agregación por partes de la lección 02, y Spark la hace sola con
   `groupBy().count()`.

3. Porque el mapeo escribe un par por cada palabra, `palabra\t1`, que ocupa más que la palabra en el
   texto. Hadoop escribía esos datos intermedios en disco, y los resultados de cada trabajo en HDFS,
   replicados. Spark mantiene los datos en memoria entre pasos siempre que puede, y solo escribe en
   disco lo del *shuffle*.

4. Las tres líneas son transformaciones: Spark no lee los datos hasta `show()`, que es una acción
   (`read.parquet` solo mira los metadatos y la lista de ficheros). `show()` tendrá dos etapas, porque
   `groupBy` necesita un *shuffle*: la primera cuenta por región dentro de cada partición y la segunda
   suma los recuentos de cada región. En la interfaz web puede aparecer como dos trabajos, por la
   ejecución adaptativa.

5. Que `spark` es el nombre del contenedor dentro de la red de Docker. Desde su navegador, la interfaz
   está en `http://localhost:4040`, el puerto que publica el `compose.yaml`. Si ese puerto está
   ocupado, puede arrancar con otro con la variable `SPARK_UI_PORT`.

6. Dos cosas. La UDF de Python obliga a pasar cada fila de Java a Python y de vuelta, y Spark no puede
   optimizarla; `F.upper("region")` hace lo mismo con una función de Spark. Y `collect()` trae todos
   los eventos al *driver*: con millones de filas, se queda sin memoria. Hay que agregar antes, o
   escribir el resultado en disco.

7. Ninguna de las dos: pasan por el mismo optimizador y dan el mismo plan físico. Se comprueba con
   `explain()` en las dos, o con `sameSemantics`, como en la lección 07.

8. Si la tabla de tiendas es pequeña, Spark debería unirla por difusión; si no lo hace, por ejemplo
   porque la estadística de tamaño falla, hay que forzarlo con `F.broadcast(tiendas)`. Y la tarea
   lenta es sesgo: una tienda tiene muchas más compras que las demás. Se ataca separando esa tienda,
   añadiendo a la clave un número al azar y agregando en dos pasos, o dejando que la ejecución
   adaptativa parta la partición grande.

9. No: el programa cuenta bien. Esas palabras son de las notas del traductor, que comentan los poemas
   estrofa a estrofa. Puedo añadirlas a las palabras vacías del inglés, o mejor, quitar las notas del
   texto al preparar el corpus, si se pueden distinguir de los poemas.

10. Un motor de SQL sobre ficheros, gestionado y que se pague por uso: en AWS, Amazon Athena, que se
    paga por los datos que lee cada consulta. No hay que mantener servidores ni encender clústeres,
    y si los datos están en Parquet y particionados, cada consulta lee poco y cuesta poco.

11. Con el límite, DuckDB escribe en disco lo que no le cabe en la memoria, y eso cuesta tiempo. En un
    portátil de 8 GB elegiría el límite: 4,7 GB, con el sistema y el navegador abiertos, puede dejar
    el equipo sin memoria. 26 segundos siguen siendo menos que lo que tardó Spark.

12. Porque Spark escribe ficheros `part-*` con nombres y tamaños que dependen de cómo reparte el
    trabajo, y Databricks los escribe de otra forma: con los mismos datos, los ficheros son distintos.
    Los totales identifican el resultado en cualquier camino. Las tablas finales se escriben con
    PyArrow, ordenadas y en un solo fichero, para que se puedan leer sin Spark y para que ejecutar de
    nuevo la práctica deje los mismos bytes, que Git no ve como cambios.

**Reto.** La función, en `registros.py`:

```python
def creatures_by_month(events: DataFrame) -> DataFrame:
    """Una fila por criatura y mes: encuentros, victorias y tasa de victoria."""
    return (
        events.where(F.col("tipo_evento") == "encuentro")
        .groupBy("criatura_id", F.date_format("fecha", "yyyy-MM").alias("mes"))
        .agg(F.count("*").alias("encuentros"),
             F.sum((F.col("resultado") == "victoria").cast("int")).alias("victorias"))
        .withColumn("tasa_victoria", F.round(F.col("victorias") / F.col("encuentros"), 3))
        .orderBy("criatura_id", "mes")
    )
```

La prueba recorre los eventos limpios en Python, cuenta en un `Counter` los encuentros y las victorias
por `(criatura_id, mes)` y compara con las filas de `creatures_by_month(events).collect()`. Para
guardarla, `save_table(creatures_by_month(clean_events).toPandas(), "criaturas_por_mes",
Path(tempfile.mkdtemp()))`. En DuckDB:

```sql
SELECT criatura_id, strftime(fecha, '%Y-%m') AS mes, COUNT(*) AS encuentros,
       COUNT(*) FILTER (WHERE resultado = 'victoria') AS victorias,
       ROUND(COUNT(*) FILTER (WHERE resultado = 'victoria') / COUNT(*), 3) AS tasa_victoria
FROM read_parquet('../proyectos/el-bestiario/datos/eventos/*/*.parquet', hive_partitioning = true)
WHERE tipo_evento = 'encuentro'
GROUP BY ALL
ORDER BY criatura_id, mes
```

En DuckDB, la tasa no puede usar los alias `victorias` y `encuentros`: la tabla de eventos ya tiene
columnas con esos nombres, las de los finales de partida, y DuckDB usaría esas. Si alguna tasa difiere
en la tercera cifra decimal, revisa cómo redondea cada motor los valores que
acaban en 5: lo viste con ClickHouse en el repaso del Módulo 1.
