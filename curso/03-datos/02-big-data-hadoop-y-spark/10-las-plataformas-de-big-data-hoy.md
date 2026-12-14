---
id: 03-02-10
titulo: "Las plataformas de Big Data hoy"
parte: 03
modulo: 02
nivel: intermedio
tipo: herramienta
esencial: pendiente
prerrequisitos: [03-02-05, 03-02-08, 03-01-07, 03-01-10]
volatilidad: volatil
revisado: 2026-12
---

# Las plataformas de Big Data hoy

## Qué vas a aprender

- Qué tipos de motor y de plataforma de Big Data hay y para qué sirve cada uno.
- Qué motores de código abierto y qué servicios gestionados se usan hoy, con su licencia y su forma de
  pago.
- Cómo se contratan y cómo se trabaja con los servicios gestionados.
- Qué es Databricks Free Edition: qué cuenta pide, qué límites y condiciones tiene y cómo dejarla
  limpia.
- Cómo elegir según tu caso.

## La idea clave

Spark es el motor de código abierto más pedido en las ofertas de ingeniería de datos, y casi todas las
nubes lo ofrecen gestionado: no instalas nada y pagas por el tiempo de cómputo. Junto a él hay motores
para otros trabajos: consultas SQL sobre ficheros, *streaming* o Python en paralelo. Si sabes Spark en
tu equipo, sabes trabajar con todos los Spark gestionados; lo que cambia es cómo se paga y dónde están
los datos.

## Explicación

Los datos de esta lección se comprobaron el 14 de diciembre de 2026 en las páginas oficiales de cada
producto. Las versiones, los precios y los planes gratuitos cambian a menudo: antes de decidir, revisa
la fuente.

### Tipos de motor y de plataforma

| Tipo | Para qué sirve | Ejemplos |
| --- | --- | --- |
| Procesamiento por lotes | Transformar grandes volúmenes de datos de una vez: limpiar, unir, agregar y escribir tablas | Spark, Flink, MapReduce (histórico) |
| SQL sobre ficheros | Consultar con SQL tablas guardadas en un lago de datos, sin cargarlas en un almacén | Trino, Presto, Hive |
| Python en paralelo | Repartir código de Python, como funciones o *DataFrames* de pandas, entre varios procesos o máquinas | Dask, Ray |
| Plataforma gestionada | Un servicio que empaqueta uno o varios motores con almacenamiento, cuadernos, orquestación y permisos | Databricks, EMR, Dataproc, Fabric |

Flink merece una nota: también procesa por lotes, pero su fuerte es el ***streaming***, procesar los
eventos según llegan, uno a uno, en lugar de esperar a tener un día entero. Lo verás en el Módulo 3.

### Código abierto frente a gestionado

En [Las herramientas de ETL y ELT hoy](../01-ingenieria-de-datos/07-las-herramientas-de-etl-y-elt-hoy.md)
viste la diferencia entre código abierto, *open core* y servicio gestionado. En Big Data casi todos los
motores son de código abierto, con licencias permisivas, y lo que se vende es el servicio: alguien
monta y mantiene el clúster, lo enciende cuando lo necesitas y lo apaga cuando terminas. Pagas por el
tiempo de cómputo, y aparte por el almacenamiento.

### Los motores de código abierto

| Motor | Tipo | Licencia | Cómo se instala | Cómo se usa |
| --- | --- | --- | --- | --- |
| Apache Spark 4.3 | Lotes, SQL y *streaming* | Apache 2.0 | Contenedor, como en la lección 05, o `pip install pyspark` | Python, SQL, Scala y Java |
| Apache Flink 2.3 | *Streaming* y lotes | Apache 2.0 | Contenedor o paquete; varios procesos | Java, SQL y Python |
| Trino | SQL sobre ficheros | Apache 2.0 | Contenedor; un coordinador y varios trabajadores | SQL, desde su cliente o desde Python |
| Presto | SQL sobre ficheros | Apache 2.0 | Contenedor o paquete | SQL |
| Apache Hive | SQL sobre ficheros, sobre Hadoop | Apache 2.0 | Sobre un clúster de Hadoop; hoy sobre todo su catálogo de tablas | SQL |
| Dask | Python en paralelo | BSD de 3 cláusulas | `uv add dask` | API parecida a pandas y NumPy |
| Ray | Python en paralelo, sobre todo para IA | Apache 2.0 | `uv add ray` | Funciones y clases de Python repartidas |

Trino nació de Presto: sus creadores dejaron Facebook y siguieron desarrollándolo por separado desde
2019, con el nombre de Trino desde 2020. Hoy son dos proyectos distintos con el mismo origen. De todos
estos motores, Spark es el que más aparece en las ofertas, funciona en un portátil de 8 GB y cubre a la
vez los lotes y el SQL. Por eso es el que aprendes a fondo en este módulo.

### Los servicios gestionados

| Servicio | Qué ofrece | Cómo se paga | Uso gratuito |
| --- | --- | --- | --- |
| Databricks | Spark, SQL, cuadernos, orquestación y catálogo, en AWS, Azure o Google Cloud | Por DBU (unidad de cómputo de Databricks), por segundo; desde 0,15 $ por DBU para trabajos de datos | Free Edition sin uso comercial, y una prueba con créditos |
| Amazon EMR | Spark, Flink, Trino y Hive en AWS | Por segundo: las máquinas de EC2 más un recargo de EMR, o EMR Serverless por vCPU y memoria | Nivel gratuito general de AWS |
| Google Cloud Managed Service for Apache Spark | Spark en Google Cloud; antes se llamaba Dataproc | Por las máquinas, o la versión *serverless* por unidades de cómputo (DCU) | Crédito de bienvenida de Google Cloud |
| Microsoft Fabric | Spark, SQL e informes de Power BI | Por capacidad contratada | Prueba de 60 días |
| Amazon Athena | SQL sobre ficheros en S3, con un motor basado en Trino | Por datos leídos: 5 $ por TB | Nivel gratuito general de AWS |
| Starburst Galaxy | Trino gestionado | Por créditos de cómputo | Gratis hasta tres clústeres; prueba de 30 días |
| Coiled | Dask en tu cuenta de nube | Por hora de CPU, más lo que cobre tu nube | Plan gratuito sin tarjeta, con 25 $ de uso al mes |
| Anyscale | Ray gestionado | Por hora de máquina | 100 $ de crédito |

Snowflake también ejecuta código de Python sobre sus tablas con **Snowpark**, que se paga con sus
créditos, como viste en [Los data warehouses hoy](../01-ingenieria-de-datos/10-los-data-warehouses-hoy.md).

### Cómo se contratan y cómo se trabaja con ellos

Se contratan como los almacenes de datos: creas una cuenta en el servicio o en el *marketplace* de tu
nube, eliges la región donde están los datos y pagas por uso. Las empresas grandes negocian un
compromiso de gasto anual a cambio de descuento.

El trabajo diario se parece mucho al que haces en tu equipo:

- **Escribes el código** en un cuaderno del servicio o en tu editor, con PySpark. El código de las
  lecciones 06 a 09 funciona igual, salvo las rutas.
- **Los datos están en el almacenamiento de objetos** de la nube (S3, Azure Blob Storage, Cloud
  Storage), en Parquet o en un formato de tabla como Delta Lake o Iceberg, que viste en
  [*Data lake*, *data warehouse* y *lakehouse*](../01-ingenieria-de-datos/09-data-lake-data-warehouse-y-lakehouse.md).
- **El cómputo se enciende al lanzar** un trabajo o al abrir un cuaderno, y se apaga solo al terminar
  o tras un rato sin uso. En los *serverless* ni siquiera eliges las máquinas.
- **Los trabajos se programan** con el orquestador del servicio o con uno como los del
  [Módulo 1](../01-ingenieria-de-datos/13-los-orquestadores-de-hoy.md).

Lo que más cuesta al empezar es el gasto: un clúster que se queda encendido el fin de semana cuesta
dinero aunque no haga nada. Configura el apagado automático y las alertas de gasto el primer día.

### Spark en tu equipo, y algo más

La prueba en local ya la hiciste en [Spark en tu equipo](05-spark-en-tu-equipo.md): es el mismo Spark
que ejecutan Databricks, EMR o el servicio de Google, en un contenedor. Y en
[Cuándo no usar Spark](11-cuando-no-usar-spark.md) medirás con DuckDB, que ya está en el proyecto de uv,
cuándo no hace falta Spark.

### Databricks Free Edition

Databricks es la plataforma gestionada de Spark más pedida en las ofertas. Su **Free Edition** es
gratuita, no pide tarjeta, y sustituyó en 2025 a la antigua Community Edition. La usarás, si quieres,
en el camino B de la práctica de la lección 12.

**La cuenta.** Te das de alta desde la página de Free Edition de la documentación de Databricks, con
un correo electrónico (te envía un código para entrar), con una cuenta de Google o con una de
Microsoft. Databricks te crea un espacio de trabajo, con almacenamiento incluido. No hace falta ninguna
cuenta de AWS, Azure ni Google Cloud. Usa una cuenta personal, no la de tu empresa.

**Los límites.** Solo tiene cómputo *serverless*: no eliges las máquinas ni configuras Spark. Hay un
almacén de SQL de tamaño mínimo, 2X-Small, cinco tareas de trabajos a la vez como máximo y una cuota
diaria de cómputo. Si la superas, el cómputo se apaga el resto del día, sin perder nada. No admite R ni
Scala: trabajarás con Python y SQL.

**Las condiciones.** Es para uso personal y de aprendizaje, nunca comercial. No tiene soporte ni
garantía de servicio, y Databricks puede borrar las cuentas que pasan mucho tiempo sin usarse. No
guardes en ella nada que no puedas perder, ni datos de tu empresa.

**Dejarla limpia.** Al terminar la práctica, borra desde el espacio de trabajo los cuadernos, las
tablas y los ficheros que subiste; la práctica te dice cuáles. La documentación no explica cómo cerrar
la cuenta: si quieres hacerlo, pídelo al soporte de Databricks.

### Cómo elegir

- **Tus datos caben en tu equipo:** no necesitas ninguna de estas plataformas. Usa DuckDB o pandas
  (lección 11).
- **Tu empresa ya tiene una nube:** usa el Spark gestionado de esa nube, o Databricks si ya lo tiene.
  Los datos y los permisos ya están allí.
- **Solo necesitas consultar con SQL** tablas de un lago: Athena, Trino o el SQL de tu plataforma, sin
  montar Spark.
- **Necesitas procesar eventos según llegan:** Flink, o el *streaming* de Spark (Módulo 3).
- **Tu código es Python de cálculo o de IA**, no tablas: Dask o Ray.
- **Quieres aprender:** Spark en tu equipo y, si quieres ver una plataforma, Databricks Free Edition.

## Ejemplos

### En el proyecto conductor

*El Bestiario* tiene hoy unos 17 millones de líneas de registros, que caben de sobra en tu equipo. Si
el juego triunfara y los registros pasaran a miles de millones, el paso natural sería guardarlos en el
almacenamiento de una nube y ejecutar el mismo código de la práctica en el Spark gestionado de esa nube.

### En el mundo real

Una empresa de telefonía guarda en S3 los registros de llamadas de sus clientes, varios terabytes al
día. Un trabajo nocturno de EMR los limpia y los agrega con Spark, los analistas los consultan con
Athena y el equipo de ciencia de datos entrena sus modelos en Databricks sobre las mismas tablas.

### Contraejemplo o caso límite

Una empresa pequeña contrata una plataforma de Big Data para analizar sus ventas, unos pocos gigabytes
al año, porque es lo que usan las grandes. Paga cada mes un clúster que casi no hace nada y tarda más
que una hoja de cálculo bien hecha. Una base de datos o DuckDB habría bastado.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un servicio gestionado cuando los datos ya están en una nube y no caben en una máquina.
- Usa el motor que ya use tu empresa: Spark sabe leer los mismos ficheros que los demás.
- Configura el apagado automático y las alertas de gasto antes de lanzar nada.

**Cuándo no:**

- No contrates una plataforma de Big Data para datos que caben en tu equipo.
- No uses una cuenta gratuita para datos de tu empresa ni para un uso comercial.
- No elijas plataforma por la marca: elige por dónde están tus datos y por lo que sabe tu equipo.

## Resumen

- Hay motores por lotes (Spark, Flink), de SQL sobre ficheros (Trino, Presto, Hive) y de Python en
  paralelo (Dask, Ray), casi todos de código abierto.
- Los servicios gestionados empaquetan esos motores con almacenamiento y cuadernos, y se pagan por
  tiempo de cómputo o por datos leídos.
- El Spark de Databricks, EMR o Google Cloud es el mismo que el de tu equipo: tu código funciona igual.
- Databricks Free Edition es gratuita y sin tarjeta, con límites, solo para uso no comercial.
- Elige por el volumen, por dónde están tus datos y por el tipo de trabajo.

## Siguiente lección

[Cuándo no usar Spark](11-cuando-no-usar-spark.md)
