# Módulo 2. Big Data con Hadoop y Spark

[Parte III. Datos](../README.md)

## Qué vas a conseguir

Al terminar este módulo, sabes cuándo un volumen de datos justifica procesamiento distribuido y cómo hacerlo con Spark.

## Temas

En este módulo verás el problema del Big Data, el procesamiento distribuido, Hadoop como contexto (HDFS, MapReduce y por qué existió), la arquitectura de Spark, PySpark con DataFrames y Spark SQL, particiones, *shuffle* y rendimiento, el procesamiento de un corpus de texto, las plataformas de Big Data que se usan hoy y el criterio para no usar Spark cuando bastan herramientas de un solo equipo. Ejecutarás Spark en tu equipo con Docker y, si quieres, en Databricks Free Edition.

## Términos clave

Estos son algunos de los términos más importantes del módulo. Los tienes todos en el
[glosario](../../glosario.md).

- [Big Data](../../glosario.md#b), [escalado vertical](../../glosario.md#e) y [escalado horizontal](../../glosario.md#e)
- [Procesamiento distribuido](../../glosario.md#p), [clúster](../../glosario.md#c) y [nodo](../../glosario.md#n)
- [Hadoop](../../glosario.md#h), [HDFS](../../glosario.md#h), [MapReduce](../../glosario.md#m) y [YARN](../../glosario.md#y)
- [Spark](../../glosario.md#s), [*driver*](../../glosario.md#d) y [ejecutor](../../glosario.md#e)
- [Transformación](../../glosario.md#t), [acción](../../glosario.md#a) y [evaluación perezosa](../../glosario.md#e)
- [*DataFrame*](../../glosario.md#d), [partición](../../glosario.md#p) y [*shuffle*](../../glosario.md#s)
- [Corpus](../../glosario.md#c) y [palabra vacía](../../glosario.md#p)

## Práctica

Al completar la práctica del módulo, procesas con PySpark tres años de registros de partidas de *El Bestiario*, unos 17 millones de eventos. En la lección 09 procesas un corpus de textos mitológicos de dominio público, en [`proyectos/el-bestiario/corpus/`](../../../proyectos/el-bestiario/corpus/README.md). En la lección 12 limpias los registros, los guardas en Parquet y calculas la actividad diaria por región y el historial de cada grupo con cada criatura, que se guardan en [`proyectos/el-bestiario/datos/`](../../../proyectos/el-bestiario/datos/README.md). Eliges entre Spark en tu equipo, con Docker, y Databricks Free Edition.

## Lecciones

### El problema y su historia

1. [El problema del Big Data](01-el-problema-del-big-data.md)
2. [Procesamiento distribuido](02-procesamiento-distribuido.md)
3. [Hadoop: HDFS, MapReduce y por qué existió](03-hadoop-hdfs-mapreduce-y-por-que-existio.md)

### Spark

4. [La arquitectura de Spark](04-la-arquitectura-de-spark.md)
5. [Spark en tu equipo](05-spark-en-tu-equipo.md)
6. [DataFrames con PySpark](06-dataframes-con-pyspark.md)
7. [Spark SQL](07-spark-sql.md)
8. [Particiones, *shuffle* y rendimiento](08-particiones-shuffle-y-rendimiento.md)

### Texto, plataformas y criterio

9. [Procesa un corpus de texto con Spark](09-procesa-un-corpus-de-texto-con-spark.md)
10. [Las plataformas de Big Data hoy](10-las-plataformas-de-big-data-hoy.md)
11. [Cuándo no usar Spark](11-cuando-no-usar-spark.md)

### Práctica y repaso

12. [Procesa los registros de partidas: Spark o Databricks](12-procesa-los-registros-de-partidas-spark-o-databricks.md)
13. [Repaso](13-repaso.md)

## Después de este módulo

Este módulo trata el procesamiento por lotes y menciona otros temas sin desarrollarlos. El procesamiento de datos según llegan, con Kafka y el *streaming* de Spark, se ve en el [Módulo 3, *Streaming* con Kafka](../03-streaming-con-kafka/README.md); el almacenamiento de objetos y los servicios de la nube, en el [Módulo 4, Cloud para IA](../04-cloud-para-ia/README.md); los catálogos de datos y el linaje, en el [Módulo 5, Gobierno del dato](../05-gobierno-del-dato/README.md). La Parte IV usa las tablas de la práctica: la actividad diaria en [Series temporales](../../04-fundamentos-ml/02-series-temporales/README.md) y el historial de los grupos en [Sistemas de recomendación](../../04-fundamentos-ml/03-sistemas-de-recomendacion/README.md). La operación de trabajos de datos en producción está en la Parte VII, en [MLOps y LLMOps](../../07-produccion-negocio/01-mlops-y-llmops/README.md).

## Código

El código del módulo está en [`codigo/03-datos/02-big-data-hadoop-y-spark/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/):

- [`03-hadoop-hdfs-mapreduce-y-por-que-existio/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/03-hadoop-hdfs-mapreduce-y-por-que-existio/): Un MapReduce escrito en Python, con varios procesos, que cuenta las palabras del corpus.
- [`05-spark-en-tu-equipo/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/): La imagen de Spark, su `compose.yaml` con el clúster opcional, la configuración y la primera sesión.
- [`06-dataframes-con-pyspark/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/06-dataframes-con-pyspark/): Lectura, limpieza y escritura en Parquet de los registros, y la comparación con una UDF.
- [`07-spark-sql/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/07-spark-sql/): Las mismas preguntas con SQL, el plan y las funciones de ventana.
- [`08-particiones-shuffle-y-rendimiento/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/08-particiones-shuffle-y-rendimiento/): Seis experimentos de rendimiento, en modo local o en el clúster.
- [`09-procesa-un-corpus-de-texto-con-spark/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/09-procesa-un-corpus-de-texto-con-spark/): El recuento de palabras, las palabras vacías y las menciones de criaturas, y el programa que descarga el corpus.
- [`11-cuando-no-usar-spark/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/11-cuando-no-usar-spark/): La misma consulta con DuckDB, en el proyecto de uv, y con Spark, en el contenedor.
- [`12-procesa-los-registros-de-partidas-spark-o-databricks/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/): Las funciones de la práctica, el camino A, el cuaderno de Databricks del camino B y la referencia.

El código compartido está en [`codigo/comun/`](../../../codigo/comun/): el generador de los registros de partidas (`partidas.py`), las funciones de lectura de Spark (`eventos_spark.py`) y las del corpus (`corpus.py`). Los programas de Spark y sus pruebas se ejecutan en el contenedor de la lección 05. Cómo hacerlo está en el [`README.md` de `codigo/`](../../../codigo/README.md).

---

Anterior: [Módulo 1. Ingeniería de datos](../01-ingenieria-de-datos/README.md) · Siguiente: [Módulo 3. Streaming con Kafka](../03-streaming-con-kafka/README.md)
