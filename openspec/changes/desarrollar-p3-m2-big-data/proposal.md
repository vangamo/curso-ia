# Propuesta: desarrollar el Módulo 2 de la Parte III, "Big Data con Hadoop y Spark"

## Por qué

El Módulo 1 está redactado. El alumno ya sabe:

- leer y escribir Parquet y JSON Lines;
- consultar con SQL en DuckDB;
- construir un *pipeline* y ejecutar servicios en Docker.

También tiene el catálogo de criaturas en `proyectos/el-bestiario/datos/`. Lo que el curso aún no le ha
dado es un volumen que no quepa cómodamente en un solo proceso, ni el criterio para saber cuándo ese
volumen justifica repartir el trabajo entre varias máquinas.

Este módulo enseña ese criterio y Spark, la herramienta de procesamiento distribuido más pedida. Además
produce dos materiales que esperan otros módulos:

- **los registros de partidas de *El Bestiario*:**
  - la Parte IV predice la actividad de partidas a partir de su histórico;
  - la Parte IV recomienda criaturas según el historial de cada grupo;
  - el Módulo 3 necesita eventos de combate para su flujo en tiempo real;
- **un corpus de textos mitológicos de dominio público**, de las tradiciones del canon.

El autor ha elegido un change por módulo para la Parte III.

## Qué cambia

- **El módulo pasa a tener 13 lecciones en un orden fijo**, en cuatro bloques:
  - el problema y su historia (01 a 03): el Big Data, el procesamiento distribuido y Hadoop como
    contexto;
  - Spark (04 a 08): su arquitectura, Spark en el equipo, DataFrames, Spark SQL, y particiones y
    *shuffle*;
  - texto, plataformas y criterio (09 a 11): procesar un corpus de texto, las plataformas de Big Data
    de hoy, y cuándo no usar Spark;
  - la práctica y el repaso (12 y 13).
- **Hadoop como contexto, sin instalarlo.** HDFS, MapReduce y YARN se explican por qué existieron y qué
  queda de ellos. MapReduce se muestra con un programa corto en Python que hace el mapeo, la mezcla y la
  reducción sobre el corpus, sin un clúster de Hadoop.
- **Spark en Docker**, como decidió el autor, en un contenedor propio, como Airflow en el Módulo 1. Así
  funciona igual en Windows, macOS y Linux, sin instalar Java ni `winutils.exe`. La lección de
  instalación explica también cómo instalarlo en local, sin guiarlo paso a paso. Opcionalmente, el mismo
  `compose.yaml` levanta un pequeño clúster (un *master* y dos *workers*) para ver el reparto del
  trabajo en la interfaz de Spark.
- **Dos lecciones de herramientas** (`herramienta`, `volatil`):
  - **"Spark en tu equipo"**: la versión, la imagen, la instalación con Docker y en local, la primera
    sesión y la interfaz de Spark;
  - **"Las plataformas de Big Data hoy"**: los motores de código abierto (Spark, Flink, Trino, Dask y
    Ray, y lo que queda de Hadoop) y los servicios gestionados (Databricks, los servicios de Spark de
    las nubes, Snowflake con Snowpark y Cloudera), con su licencia y su forma de pago. Aplica el
    criterio del Módulo 1: Spark se explica a fondo, y Databricks Free Edition, gratuita y sin
    tarjeta, se ofrece guiada junto a la alternativa local.
- **El criterio para no usar Spark** tiene su propia lección. Compara Spark con DuckDB sobre los mismos
  registros, en el mismo equipo, y da reglas para decidir.
- **El corpus de texto son mitologías de dominio público**, como decidió el autor: textos clásicos de
  las siete tradiciones del canon, en traducciones de dominio público, de Wikisource o del Proyecto
  Gutenberg. Se guardan en `proyectos/el-bestiario/corpus/`, con un `README.md` de fuentes, traductores
  y licencias. No se usa el corpus de *El Detective*, que presenta la Parte V.
- **Los registros de partidas son sintéticos y reproducibles.** Un generador con semilla, en el código
  común del curso, produce partidas y encuentros con tendencia, estacionalidad semanal y anual, grupos
  de jugadores con preferencias y resultados de combate. Los registros en bruto (JSON Lines, un fichero
  por día) pesan demasiado para Git y se generan en el equipo del alumno. Lo que sí se guarda en
  `proyectos/el-bestiario/datos/` son las tablas que produce la práctica:
  - la actividad diaria, para las series temporales de la Parte IV;
  - el historial de cada grupo con cada criatura, para la recomendación.
- **La práctica tiene dos caminos, a elegir**, como decidió el autor: Spark en el equipo, con Docker, o
  Databricks Free Edition en la nube, sin tarjeta. Los dos ejecutan las mismas funciones sobre registros
  generados con la misma semilla, y comprueban sus resultados con las tablas de referencia.
- **Piloto ligero**, como en el Módulo 1: fichas por lección, Lector A, revisión final y "Para el
  siguiente change". Las tareas del autor van a `manual-tasks.md`.

## Capacidades

### Nuevas capacidades

Ninguna.

### Capacidades modificadas

- `parte-3-datos`: el requisito "Módulo Big Data con Hadoop y Spark" pasa a nivel de lección. Fija:
  - la lista ordenada de lecciones;
  - Hadoop como contexto, sin instalación;
  - Spark en Docker, con la instalación en local explicada;
  - las dos lecciones de herramientas y el criterio de elección;
  - la lección del criterio para no usar Spark, con una medida real;
  - el corpus de mitologías de dominio público;
  - los registros de partidas sintéticos y reproducibles, y las tablas que se guardan;
  - la práctica con dos caminos, Spark en Docker o Databricks Free Edition;
  - los límites con los Módulos 1 y 3 a 6 de la parte, y con las Partes IV y VII.

## Impacto

- `curso/03-datos/02-big-data-hadoop-y-spark/`: las 13 lecciones y el `README.md` del módulo, con su
  lista, sus términos clave y su sección "Código".
- `codigo/03-datos/02-big-data-hadoop-y-spark/`: el código y las pruebas de cada lección que lo
  necesita, en su ruta. Incluye:
  - el `Dockerfile` y el `compose.yaml` de Spark, con el clúster opcional;
  - el MapReduce en Python;
  - los programas de PySpark;
  - la medida frente a DuckDB;
  - el trabajo de la práctica, con su cuaderno para Databricks.
- `codigo/comun/`: el generador de partidas, con sus pruebas, porque lo usarán también el Módulo 3 y la
  Parte IV.
- `codigo/pyproject.toml`: sin dependencias nuevas previstas. El generador usa NumPy y PyArrow, que ya
  están. PySpark **no** entra en el proyecto del curso: se ejecuta en su contenedor. Si alguna lección
  necesitara PySpark fuera del contenedor, iría en un grupo opcional.
- `proyectos/el-bestiario/corpus/`, con su `README.md` y el programa que lo descarga. También
  `proyectos/el-bestiario/datos/`: las tablas de actividad diaria y de historial por grupo, y su
  descripción en el `README.md` de los datos.
- `.gitignore`: los registros en bruto y las salidas de Spark.
- `curso/glosario.md`: los términos nuevos del módulo.
- `piloto.md`, en la carpeta de este change, y `manual-tasks.md`, en la raíz, con las tareas del autor.

**Fuera de alcance:**

- El *streaming*, incluido Spark Structured Streaming (Módulo 3). El generador de partidas deja preparado
  el formato de los eventos, pero el flujo en tiempo real es del Módulo 3.
- El almacenamiento de objetos, las cuentas de la nube y los servicios de Spark gestionados de pago
  (Módulo 4). La única cuenta del módulo es la de Databricks Free Edition, en uno de los dos caminos de
  la práctica.
- Los formatos de tabla abiertos (Delta Lake, Apache Iceberg) más allá de la idea del Módulo 1 y de lo
  que Databricks usa por defecto.
- El gobierno de los registros y del corpus: catálogo, linaje y retención (Módulo 5).
- Las licencias en general y la protección de datos (Módulo 6). El `README.md` del corpus dice la
  licencia de cada texto y enlaza el Módulo 6. Los jugadores son sintéticos: no hay datos personales.
- MLlib y el aprendizaje automático distribuido (Parte IV, que solo los nombra), y la operación de
  trabajos de Spark en producción (Parte VII, Módulo 1).
- Instalar Hadoop, YARN o Kubernetes, y las API de Spark en Scala, Java o R.
- Las tareas pendientes del Módulo 1, que siguen en su change y en `manual-tasks.md`.
