# Diseño: desarrollar el Módulo 2 de la Parte III, "Big Data con Hadoop y Spark"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- **Módulo 1.** Está redactado. Su change (`desarrollar-p3-m1-ingenieria-de-datos`) sigue abierto con
  tareas del autor (punto de control, ilustración, Lector A) y la prueba del *sandbox* de BigQuery.
  Este change no depende de ellas: los dos modifican requisitos distintos de `parte-3-datos` y se
  pueden archivar en cualquier orden. Del Módulo 1, el alumno ya sabe:
  - Parquet, JSON Lines y la lectura por columnas (03-01-02 y 03-01-03);
  - SQL con DuckDB (03-01-04);
  - ETL, calidad del dato, *lakehouse* y orquestación (03-01-06, 08, 09 y 12);
  - levantar servicios con su propio `compose.yaml`, como PostgreSQL, ClickHouse y Airflow.
- **Catálogo.** `proyectos/el-bestiario/datos/catalogo.parquet` tiene 22 criaturas con su región, su
  tipo, sus atributos y su nivel de desafío. Es la tabla de dimensiones de los registros de partidas.
- **Reglas del código**, fijadas en la Parte II y mantenidas en el Módulo 1:
  - un solo proyecto de uv en `codigo/`, con Python 3.15 en local y `requires-python >=3.12`;
  - el código de cada lección en su ruta, con sus pruebas al lado;
  - pruebas sin red, y marcadores `real` y `servicio`, excluidos por defecto;
  - el código común de varias partes en `codigo/comun/`;
  - los servicios pesados en contenedores propios, fuera del `compose.yaml` del curso.
- **Comprobaciones previas** (14-12-2026, en búsquedas; se confirman en fuentes oficiales al
  implementar):
  - la última versión estable de Spark es la 4.2 (julio de 2026), y la documentación de PySpark ya
    muestra una 4.3. Spark 4.2 pide Python 3.10 o posterior y Java 17, 21 o 25;
  - hay imágenes con Python en la imagen oficial de Docker `spark` y en `apache/spark`. La etiqueta
    exacta de la 4.2 está por confirmar;
  - Databricks Free Edition es gratuita, sin tarjeta y sin fecha de fin, pero:
    - solo admite cómputo *serverless*, con una cuota diaria que no se publica;
    - si se agota la cuota, el cómputo se pausa hasta el día siguiente;
    - es solo para uso personal, no comercial;
    - no admite R ni Scala.
- **Decisiones del autor** (14-12-2026):
  - Spark en Docker, como Airflow, con la instalación en local explicada pero no guiada;
  - Databricks Free Edition como camino paralelo en la práctica;
  - el corpus de texto, de mitologías de dominio público de las tradiciones del canon.
- **Otros consumidores de los registros de partidas** (de las specs):
  - la Parte IV predice la actividad de partidas a partir de su histórico, así que hace falta una
    serie diaria de varios años con tendencia y estacionalidad;
  - la Parte IV recomienda criaturas según el historial de un grupo de jugadores, así que hacen falta
    grupos estables con preferencias;
  - el Módulo 3 produce y consume eventos de combate, así que el formato de los eventos debe servirle.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 13 lecciones del módulo.
- Dejar un generador de partidas común, reproducible y probado, que sirva al Módulo 3 y a la Parte IV.
- Dejar en `proyectos/el-bestiario/` el corpus documentado y las dos tablas que produce la práctica.
- Que todo el módulo, salvo el camino de Databricks, funcione en un portátil de 8 GB con Docker.

**Fuera de alcance:**
- Lo que el apartado "Fuera de alcance" de `proposal.md` asigna a otros módulos.
- Un manual de Spark: las lecciones dan lo necesario para entenderlo, usarlo con criterio y diagnosticar
  un trabajo lento, y enlazan la documentación oficial.
- Ajustar Spark para producción (memoria de los ejecutores, colas, seguridad del clúster).
- Hacer obligatoria cualquier cuenta: Databricks es uno de dos caminos.

## Decisiones

### 1. Trece lecciones en cuatro bloques

| Lección | Tipo | Contenido |
| --- | --- | --- |
| 01 El problema del Big Data | `teoria` | Las "V" con medida crítica: volumen, velocidad y variedad. Cuándo no cabe en un equipo: memoria, disco y tiempo. Escalar en vertical frente a en horizontal. Ejemplos con cifras de los registros de partidas |
| 02 Procesamiento distribuido | `teoria` | Dividir los datos en particiones, llevar el cálculo a los datos, juntar resultados, tolerar fallos. Por qué repartir tiene un coste: red, coordinación y mezcla. Enlaza 02-05-09 (colas y *workers*) |
| 03 Hadoop: HDFS, MapReduce y por qué existió | `teoria` | Ver la decisión 2 |
| 04 La arquitectura de Spark | `teoria` | *Driver*, ejecutores y gestor del clúster. Transformaciones y acciones, evaluación perezosa, el plan, *jobs*, etapas y tareas. Por qué Spark sustituyó a MapReduce: la memoria. La ilustración de la decisión 12 |
| 05 Spark en tu equipo | `herramienta` | Ver las decisiones 3 y 4: la instalación con Docker, la instalación en local explicada, la primera sesión, la interfaz web y la generación de los registros |
| 06 DataFrames con PySpark | `teoria` | Leer JSON Lines y Parquet, esquema, `select`, `filter`, `withColumn`, `groupBy`, `join`, escribir Parquet particionado. Diferencias con pandas (02-01-20) y por qué evitar las UDF de Python |
| 07 Spark SQL | `teoria` | Vistas temporales y SQL sobre los mismos datos; el mismo plan para SQL y DataFrames; funciones de ventana. Enlaza 03-01-04 sin repetirla |
| 08 Particiones, shuffle y rendimiento | `teoria` | Cuántas particiones, qué provoca un *shuffle*, `explain`, la interfaz web para leer etapas, el *join* por difusión, la caché, el sesgo de datos y los ficheros pequeños. El clúster opcional de la decisión 3 |
| 09 Procesa un corpus de texto con Spark | `practica` | Ver la decisión 7 |
| 10 Las plataformas de Big Data hoy | `herramienta` | Ver la decisión 4 |
| 11 Cuándo no usar Spark | `teoria` | Ver la decisión 8 |
| 12 Procesa los registros de partidas: Spark o Databricks | `practica` | Ver la decisión 9 |
| 13 Repaso | `practica` | Al menos una pregunta por lección, de la 01 a la 12, y un reto |

Los bloques: el problema y su historia (01 a 03), Spark (04 a 08), texto, plataformas y criterio (09
a 11), y la práctica y el repaso (12 y 13).

La 05 va justo después de la 04: el alumno ve la arquitectura y enseguida la ve funcionar. La 10 va
después de que el alumno haya usado Spark, para que pueda comparar plataformas con conocimiento. La
11 va justo antes de la práctica, para que la elección de herramienta se haga con criterio.

**Alternativas descartadas:**
- Una lección de Hadoop práctica, con HDFS en Docker: un clúster de Hadoop pide varios contenedores y
  memoria que no hay en un portátil de 8 GB, para una tecnología que el alumno no usará. La spec pide
  Hadoop como contexto.
- Una lección aparte de MLlib: el aprendizaje automático es de la Parte IV, que puede nombrarlo.
- Juntar DataFrames y Spark SQL en una lección: con los ejemplos de código superaría el límite de
  longitud, y separarlas permite ver que los dos generan el mismo plan.

### 2. Hadoop como contexto, con MapReduce en Python

La lección 03 cuenta la historia para que el alumno entienda el vocabulario que aún aparece en las
ofertas y en los sistemas antiguos:

- **HDFS:** ficheros en bloques replicados entre máquinas baratas; el *namenode*; llevar el cálculo
  adonde están los datos.
- **MapReduce:** el modelo de mapeo, mezcla y reducción, y su coste: escribe en disco entre pasos.
- **YARN:** el gestor de recursos, que hoy aún puede gestionar Spark.
- **Qué queda hoy:** el almacenamiento de objetos sustituyó en gran parte a HDFS (se enlaza el
  Módulo 4); Spark sustituyó a MapReduce; Hive dejó su catálogo de metadatos; y las distribuciones de
  Hadoop siguen en algunas empresas.

**MapReduce en Python.** Un programa corto, en el proyecto de uv, cuenta las palabras del corpus con
tres funciones separadas (mapear, mezclar y reducir) y con varios procesos de `multiprocessing` para
el mapeo. Muestra la salida real y cuánto escribe entre pasos. La práctica 09 hace después lo mismo con
Spark, y la lección lo compara. Diagrama en Mermaid del flujo de MapReduce.

### 3. Spark en Docker, con un clúster opcional

**Imagen.** Un `Dockerfile` en la carpeta de la lección 05 parte de la imagen oficial de Spark con
Python, con la versión fijada (Spark 4.2 o la estable al implementar), y añade:

- NumPy y PyArrow, para el generador de partidas y el paso a pandas;
- pandas;
- pytest, para ejecutar las pruebas de Spark dentro del contenedor.

Se prefiere la imagen oficial de Docker (`spark`) a `apache/spark`, como recomienda el propio proyecto,
si la versión fijada está publicada en ella.

**`compose.yaml`** en la misma carpeta, que usan todas las lecciones del módulo:

- un servicio `spark` que se queda encendido, con el repositorio montado en `/curso`, como el de
  Airflow; los programas se ejecutan con `docker compose exec spark python ...` y la consola
  interactiva con `docker compose exec spark pyspark`;
- la interfaz web de la aplicación en `127.0.0.1:${SPARK_UI_PORT:-4040}`;
- un límite de memoria para el contenedor y la memoria del *driver* fijada en la configuración, con
  valores medidos al implementar para que quepan en un equipo de 8 GB con el navegador abierto;
- un perfil opcional `cluster`, con un *master* y dos *workers* de Spark en modo *standalone*, cada uno
  con poca memoria. La interfaz del *master* se publica en un puerto que no choque con el 8080, que
  suelen ocupar otros servicios (`${SPARK_MASTER_UI_PORT:-8090}`). Se usa en la 04 y en la 08 para ver
  varios ejecutores. Si al medirlo no cabe en 8 GB, se retira y las lecciones lo explican con el modo
  local (riesgo).

**Modo por defecto: local** (`local[*]`), un solo proceso con varios hilos. Es lo que el alumno usa en
las lecciones y en la práctica; la lección 04 explica que el código es el mismo en un clúster.

**Pruebas.** Las pruebas de los programas de Spark hacen `pytest.importorskip("pyspark")`: con
`uv run pytest`, en el proyecto del curso, se saltan; dentro del contenedor, con
`docker compose exec spark python -m pytest ...`, se ejecutan. Las pruebas usan una `SparkSession`
local con pocos datos. El `README.md` de `codigo/` explica cómo ejecutarlas.

**Instalación en local, explicada.** La lección 05 dice qué haría falta (Java 17 o 21, `pip install
pyspark`, y en Windows `winutils.exe` y `HADOOP_HOME` para escribir ficheros) y por qué el curso usa
Docker. También nombra Spark Connect y el cliente ligero `pyspark-client` como forma moderna de
conectarse a un Spark remoto, sin guiarlo.

**Alternativas descartadas:**
- PySpark en el proyecto de uv: necesita Java en el equipo, en Windows falla al escribir ficheros sin
  `winutils.exe`, y puede no ser compatible aún con Python 3.15.
- Una imagen con Jupyter: añade peso y otra herramienta que aprender; los programas y la consola de
  `pyspark` bastan, y el cuaderno aparece en el camino de Databricks.

### 4. Dos lecciones de herramientas

**La 05, "Spark en tu equipo"**, es la lección de instalación: qué versión hay, qué imagen se usa y por
qué, cuánta memoria y disco pide, la instalación en local explicada, la primera sesión con la consola
de `pyspark`, la interfaz web (*jobs*, etapas, ejecutores), y la generación de los registros de
partidas (decisión 5) con la medida de tiempo y tamaño. Es `volatil` por las versiones.

**La 10, "Las plataformas de Big Data hoy"**, sigue la estructura de seis partes de las lecciones de
herramientas del Módulo 1 (03-01-07, decisión 3 de su diseño), adaptada:

1. **Tipos:** motores de procesamiento por lotes, motores de consultas SQL sobre ficheros, motores para
   Python en paralelo, y plataformas gestionadas que los empaquetan con almacenamiento, cuadernos y
   orquestación.
2. **Código abierto frente a gestionado:** resume y enlaza 03-01-07.
3. **Tabla de motores y plataformas**, con el tipo, la licencia, la forma de pago, cómo se instala o se
   contrata y cómo se usa.
4. **Prueba en local:** la de Spark ya está hecha en la 05; la lección la enlaza y añade, si cabe en
   el límite de longitud, las órdenes para probar un motor más pequeño en el proyecto de uv.
5. **Las gestionadas:** cómo se contratan y cómo se trabaja con ellas. Databricks Free Edition se
   presenta a fondo: qué cuenta crear, sus límites, su condición de uso no comercial y cómo borrar lo
   creado. El uso guiado completo está en el camino B de la práctica 12.
6. **Cómo elegir.**

**Criterio de elección** (el del Módulo 1): Spark es el motor de código abierto más pedido en las
ofertas de ingeniería de datos, y funciona en un portátil de 8 GB en modo local. Databricks es la
plataforma gestionada más pedida de la familia, y su Free Edition no pide tarjeta. La ficha anota las
fuentes de demanda y su fecha, comprobadas de nuevo al redactar.

**Candidatas**, que se confirman en fuentes oficiales al redactar, con la fecha en la ficha:

| Familia | Código abierto | Gestionadas |
| --- | --- | --- |
| Procesamiento por lotes | Apache Spark, Apache Flink (también *streaming*), Hadoop MapReduce (histórico) | Databricks, Amazon EMR, Google Cloud Dataproc, Microsoft Fabric (Spark), Azure Synapse, Cloudera |
| SQL sobre ficheros | Trino, Presto, Apache Hive | Amazon Athena, Starburst, BigQuery con tablas externas |
| Python en paralelo | Dask, Ray, Polars (un solo nodo) | Coiled, Anyscale, Snowflake con Snowpark |

### 5. El generador de partidas

**Dónde.** En `codigo/comun/`, como módulo con sus pruebas, porque lo usarán este módulo, el Módulo 3
(eventos de combate) y la Parte IV. Usa NumPy y PyArrow, sin Spark, para poder ejecutarse en el
proyecto de uv, en el contenedor de Spark y en un cuaderno de Databricks. Debe funcionar con la versión
de Python de la imagen de Spark, que puede ser anterior a la 3.12: se comprueba al implementar.

**Modelo.** Simula *El Bestiario* como si fuera un juego en línea:

- **Grupos de jugadores** con un identificador sintético (`G000123`), de 2 a 6 jugadores, una fecha de
  alta, una región preferida, preferencias por tipos de criatura y un nivel que sube con las partidas.
  Ningún identificador corresponde a una persona real.
- **Partidas** de cada grupo, más frecuentes en fines de semana y en vacaciones, con una tendencia de
  crecimiento a lo largo del periodo y alguna caída puntual (por ejemplo, un fallo del servidor), para
  que la Parte IV tenga algo que detectar.
- **Encuentros** dentro de cada partida, con una criatura del catálogo elegida según la región, las
  preferencias del grupo y su nivel; un resultado (victoria, derrota o huida) cuya probabilidad depende
  del nivel de desafío de la criatura frente al del grupo; rondas y daño.

**Formato en bruto.** Registros de eventos en JSON Lines comprimidos con gzip, un fichero por día, con
un campo `tipo_evento`: `inicio_partida`, `encuentro` y `fin_partida`. Es el formato de los registros
de una aplicación real y el que el Módulo 3 enviará por Kafka. Una fracción pequeña y fija de líneas
viene duplicada o cortada, para que la práctica tenga que limpiar, como en 03-01-08. La lección 08 usa
el hecho de que un fichero gzip no se puede partir para explicar las particiones de lectura.

**Periodo y tamaño.** Tres años completos (del 1 de enero de 2024 al 31 de diciembre de 2026), para
que la Parte IV tenga dos estaciones anuales completas y una para validar. El tamaño se elige con un
parámetro de escala. El tamaño por defecto se fija al implementar midiendo en un portátil de 8 GB, con
estos límites:

- generar en menos de 5 minutos;
- menos de 3 GB en disco;
- que la práctica termine en Spark local en menos de 10 minutos;
- del orden de decenas de millones de eventos.

Las pruebas usan una escala diminuta.

**Reproducible.** Con la misma semilla, la misma escala y el mismo catálogo, el contenido de los
registros es idéntico en cualquier equipo, y un día sale igual se pida el rango de fechas que se pida
(la población de grupos se crea siempre para el periodo completo). gzip se escribe sin fecha ni nombre
de fichero en la cabecera, así que en un mismo equipo los ficheros salen idénticos byte a byte. Entre
equipos, los bytes comprimidos pueden diferir porque la implementación de zlib no es la misma (Python
en Windows usa zlib-ng; el contenedor, zlib), pero el contenido descomprimido coincide: comprobado el
14-12-2026 entre Windows y el contenedor de Spark. Las pruebas lo comprueban generando dos veces una
escala pequeña y generando un día dentro de rangos distintos.

**Dónde se escriben.** En `proyectos/el-bestiario/datos/registros/`, ignorada por Git: así todo lo de
*El Bestiario* está junto, y el `README.md` de los datos explica que se generan.

**Alternativas descartadas:**
- Generar los registros con Spark: el generador no serviría al Módulo 3 ni a la Parte IV sin Spark, y
  mezclaría la simulación con lo que se enseña.
- Guardar los registros en Git: pesan cientos de MB y se regeneran en minutos.
- Usar un conjunto de datos público de partidas de un juego real: no encaja con el canon, y su licencia
  y su tamaño no se controlan.

### 6. El corpus de mitologías de dominio público

**Qué textos.** Al menos uno por cada tradición del canon (grecorromana, nórdica, celta, del norte de
la península ibérica, eslava, japonesa y mesopotámica), elegidos al implementar entre fuentes como:

- Homero u Ovidio en traducciones castellanas antiguas;
- las Eddas;
- el *Mabinogion*;
- recopilaciones de folclore asturiano y cántabro de principios del siglo XX;
- cuentos populares rusos;
- el *Kojiki* o los relatos de Lafcadio Hearn;
- la *Epopeya de Gilgamesh*.

**Preferencia por el castellano.** Se elige una traducción castellana cuando hay una de dominio
público. Si no la hay, una inglesa, y el `README.md` dice el idioma de cada texto. La práctica trata
el idioma como una columna más.

**Regla de dominio público.** Cada texto debe estar en dominio público en España y en Estados Unidos.
Eso exige comprobar dos cosas:

- **el autor y el traductor:** según la regla española, quien murió antes de 1987 lo está a los 80
  años de su muerte, y quien murió después, a los 70;
- **la edición:** publicada antes de 1931.

Si no se puede comprobar algún dato, el texto no entra.

**Fuentes.** Wikisource, el Proyecto Gutenberg e Internet Archive (para el folclore asturiano, que no está en los otros dos). Del Proyecto Gutenberg se quitan su cabecera y su
licencia, como permiten sus condiciones para redistribuir textos de dominio público sin su marca. El
programa de descarga usa direcciones fijas, comprueba el SHA-256 de cada fichero y se identifica con
un `User-Agent` genérico, sin datos del autor del curso.

**Dónde.** `proyectos/el-bestiario/corpus/`, un fichero de texto UTF-8 por obra, con un `README.md`
que, para cada obra, dice:

- la tradición y el idioma;
- el autor, el traductor y la edición;
- la fuente, la licencia y por qué está en dominio público;
- su tamaño.

Se guarda en Git (se espera entre 5 y 20 MB en total) para que la práctica no dependa de la red. El
programa de descarga queda en el código de la lección 09, para regenerarlo o ampliarlo.

**Alternativas descartadas:** las crónicas de partidas generadas (texto artificial, sin interés para
analizar) y el corpus de Sherlock Holmes (lo presenta la Parte V).

### 7. Práctica 09: un corpus de texto con Spark

Sobre el corpus:

- leer los textos en un DataFrame, con su tradición y su idioma;
- partir en palabras, pasar a minúsculas y quitar las palabras vacías de cada idioma (listas cortas en
  el código, sin dependencias nuevas);
- contar palabras por tradición y comparar con el MapReduce de la 03;
- buscar en qué textos aparece cada criatura del catálogo, por su nombre y sus variantes, con un *join*
  contra el catálogo, que es pequeño y se difunde.

Con salidas reales y la interfaz web abierta. La lección reconoce que el corpus cabe en un solo equipo
(se procesa en segundos sin Spark) y que lo que se aprende es la técnica, que es la misma con
millones de documentos. Enlaza el Módulo 3 de la Parte IV (procesamiento del lenguaje) sin adelantarlo.

### 8. Lección 11: la medida frente a DuckDB

Con los registros de partidas por defecto, la misma agregación (actividad diaria por región):

- en DuckDB, desde el proyecto de uv, leyendo los JSON Lines comprimidos y después el Parquet;
- en Spark, en el contenedor, con los mismos ficheros.

Se mide el tiempo y la memoria (en Spark, con `docker stats`; en DuckDB, con la memoria máxima del
proceso), con la salida real. El resultado esperado es que DuckDB gane en un solo equipo; la lección lo
explica (Spark paga la coordinación y la máquina virtual de Java) y da reglas para decidir:

- si los datos caben en el disco de un equipo y el trabajo es SQL o *DataFrames*, primero una
  herramienta de un solo nodo;
- Spark cuando los datos o el cálculo no caben en una máquina, cuando ya hay un clúster o una
  plataforma, o cuando el equipo ya trabaja con Spark.

Polars y pandas se nombran como alternativas, sin añadirlos al proyecto. La medida es un ejemplo de un
equipo concreto, no una cifra general: la lección dice en qué equipo se hizo.

### 9. Práctica 12: dos caminos, Spark o Databricks

**Las mismas funciones.** Un módulo de Python en la carpeta de la lección, con funciones que reciben
una `SparkSession` y rutas:

- leer los registros en bruto;
- limpiar: descartar líneas cortadas y eventos duplicados, informando de cuántos;
- escribir los eventos limpios en Parquet particionado por mes. Al implementar se probó por día: un
  día de eventos ocupa unos 240 KB en Parquet, y escribir los 1.096 días en el volumen montado desde
  Windows tardó más de una hora, casi toda en confirmar y renombrar ficheros;
- calcular la actividad diaria por región: partidas, grupos activos, encuentros y resultados;
- calcular el historial de cada grupo con cada criatura: encuentros, victorias, derrotas, huidas y
  última fecha.

Con sus pruebas, sobre una escala diminuta, en el contenedor.

**Camino A, Spark en el equipo.** Un programa que llama a las funciones, en el contenedor, con los
registros de la 05. Al terminar, escribe las dos tablas en `proyectos/el-bestiario/datos/` (decisión
10) y compara con la referencia.

**Camino B, Databricks Free Edition.** Un cuaderno de Databricks exportado como fichero fuente (`.py`
con el formato de cuaderno de Databricks), que:

1. sube o importa el generador y el módulo de funciones al espacio de trabajo;
2. genera los registros en un *volume* de Unity Catalog, con la misma semilla;
3. ejecuta las mismas funciones;
4. compara con la referencia.

La lección guía la creación de la cuenta, la importación, la ejecución y el borrado de todo lo creado.
Si la cuota diaria no alcanza para la escala por defecto, el camino B usa una escala menor, y la
referencia incluye los resultados de esa escala. Lo que se vea en la interfaz (nombres de menús) se
comprueba al implementar, con la fecha.

**Referencia.** Un fichero pequeño en la carpeta de la lección con los totales que identifican el
resultado para cada escala usada: número de eventos limpios, de duplicados y de líneas cortadas,
totales por región y por año, y las cinco criaturas más vistas. Comparar totales, y no bytes, permite
que los dos caminos se comprueben igual aunque Spark y Databricks escriban ficheros distintos.

**Requisitos de cada camino**, en una tabla de la lección: memoria, disco, Docker, cuenta, tiempo. Se
recomienda el A a quien no quiera crear una cuenta, y el B a quien tenga poca memoria.

### 10. Las tablas que se guardan

En `proyectos/el-bestiario/datos/`, junto al catálogo, en Parquet y en CSV:

- `actividad_diaria`: una fila por fecha y región (unas 7.700 filas en tres años);
- `historial_grupos`: una fila por grupo y criatura con encuentros.

Las escribe el camino A a partir de los resultados de Spark, pasados a pandas y escritos con PyArrow y
ordenados, no con los ficheros `part-*` de Spark. Así, ejecutar de nuevo la práctica deja los mismos
bytes, y las tablas se pueden leer sin Spark. Si `historial_grupos` supera unos pocos MB, se reduce la
escala por defecto o se agrega más (riesgo).

**Al implementar**, `historial_grupos` salió con 718.404 filas (38.831 grupos y unas 18 criaturas por
grupo): 3 MB en Parquet con zstd y unos 24 MB en CSV. El autor decidió guardar en Git solo su Parquet;
el camino A escribe también el CSV, pero el `.gitignore` lo excluye. `actividad_diaria` (7.672 filas)
se guarda en Parquet y en CSV. Las dos tablas se escriben con zstd. El `README.md` de los datos describe sus columnas, cómo se
generan y que los jugadores son sintéticos.

### 11. Dependencias y contenedores

- **Proyecto de uv:** nada nuevo previsto. El generador, el MapReduce en Python y la medida con DuckDB
  usan NumPy, PyArrow y DuckDB, que ya están. Se comprueba con `uv lock` y `uv run pytest`.
- **Contenedor de Spark:** su propio `Dockerfile` y `compose.yaml` en la carpeta de la lección 05, con la
  imagen oficial y la versión fijadas. No entra en el `compose.yaml` del curso. Se mide el tamaño de la
  imagen y la memoria con `docker stats`, en modo local y con el clúster.
- **`.gitignore`:** `proyectos/el-bestiario/datos/registros/`, las salidas intermedias de Spark
  (`spark-warehouse/`, `metastore_db/`, `derby.log`) y los eventos limpios en Parquet.

### 12. Diagramas e ilustraciones

- **Mermaid:**
  - escalar en vertical frente a en horizontal (01);
  - el flujo de MapReduce (03);
  - un *shuffle* entre dos etapas (08);
  - el flujo de la práctica (12).
- **Excalidraw:** una ilustración, la arquitectura de Spark: el *driver*, el gestor del clúster, los
  ejecutores y las particiones (04). Claude escribe su ficha y el autor la dibuja.
- **Esquemas de pantalla:** como mucho uno en la 05 (la interfaz web de Spark) y uno en la 12
  (Databricks), solo si el texto no basta. Se decide al redactar.

### 13. Ejemplos de las lecciones

"En el proyecto conductor" usa *El Bestiario*: los registros de partidas, el catálogo y el corpus. "En
el mundo real" usa casos de trabajo: los registros de una web o de una aplicación móvil, las
transacciones de un banco, los sensores de una fábrica o el historial de compras de una tienda en
línea.

### 14. Piloto ligero

Se repite el piloto del Módulo 1, en un `piloto.md` para este módulo:

- **Ficha por lección**, con la plantilla del Módulo 1, incluidas las filas "Código y pruebas" y "Datos
  de producto comprobados".
- **Lectores.** Solo el Lector A (técnico júnior). El formulario añade:
  - "Memoria de tu equipo y si el contenedor de Spark funcionó";
  - "Camino elegido en la 12, y por qué";
  - en la 05 y la 10: "¿Sabrías elegir una plataforma para tu caso con esta lección?".
- **Reglas de decisión.** Las del Módulo 1 que aplican, y tres nuevas:

  | Señal | Decisión |
  | --- | --- |
  | Un lector no consigue ejecutar Spark en Docker por memoria | Bajar la escala por defecto o la memoria del *driver*, y reforzar la recomendación del camino B |
  | Un lector agota la cuota de Databricks en la práctica | Bajar la escala del camino B y decirlo en la lección |
  | Un lector no sabe decir cuándo no usaría Spark | Revisar la 11 y añadir un caso resuelto |

- **Tareas del autor** en `manual-tasks.md`, con el identificador `03-02-LL`:
  - una por lección para el Lector A;
  - una por lección para la revisión del autor;
  - una por la ilustración, y una por cada esquema de pantalla si lo hay;
  - una para hacer los dos caminos de la 12 en su equipo;
  - una para revisar la tabla de plataformas de la 10.

### 15. Glosario

Términos previstos:

- Big Data, escalado vertical y escalado horizontal;
- procesamiento distribuido, clúster y nodo;
- Hadoop, HDFS, MapReduce y YARN;
- Spark, *driver*, ejecutor, partición, *shuffle*, evaluación perezosa, y transformación y acción;
- DataFrame, si no existe;
- corpus y palabra vacía.

Se comprueba al implementar cuáles ya existen ("Worker", "Cola", "Token", "Parquet", "JSON Lines",
"Lakehouse" y otros del Módulo 1) y se enlazan sin duplicarlos.

## Riesgos / Compromisos

- [La imagen de Spark con la versión elegida no existe o no trae Python] → Usar `apache/spark` con la
  misma versión, o la última versión con imagen oficial, y anotarlo.
- [El contenedor de Spark no cabe en 8 GB con la escala por defecto] → La escala y la memoria del
  *driver* se fijan midiendo. Si aun así no cabe, la escala por defecto baja, y la lección da la orden
  para una escala mayor a quien tenga más memoria.
- [El clúster opcional no cabe en 8 GB] → Se retira y la 04 y la 08 lo explican con el modo local y la
  interfaz web.
- [La versión de Python de la imagen es anterior a la 3.12] → El generador y el código de Spark evitan
  la sintaxis nueva, y una prueba lo ejecuta en el contenedor.
- [Databricks cambia su Free Edition, pide tarjeta o cambia la interfaz] → Se comprueba al redactar y
  al revisar la 10 y la 12. Si deja de cumplir el criterio, el camino B se retira y la práctica queda
  con Spark en local.
- [La cuota diaria de Databricks no alcanza] → Escala menor en el camino B, con su referencia.
- [Las condiciones de Databricks Free Edition prohíben el uso comercial] → La lección lo dice: sirve
  para aprender, no para trabajo de la empresa.
- [No hay traducción castellana de dominio público de alguna tradición] → Se usa una inglesa y se
  dice. Si de una tradición no hay ningún texto que cumpla la regla, se anota y el corpus queda con
  seis.
- [El estado de dominio público de un texto es dudoso] → No entra; se elige otro.
- [La medida de la 11 da un resultado distinto del esperado] → Se cuenta lo que salga, con su
  explicación: la lección enseña a medir, no a confirmar una idea.
- [`historial_grupos` pesa demasiado para Git] → Bajar el número de grupos de la escala por defecto o
  agregar más; se decide al medir.
- [Parecer publicidad de Databricks] → Varias plataformas con los mismos campos, el camino local al
  mismo nivel, y la razón de la elección: es la única de las más pedidas gratuita y sin tarjeta.
- [El change del Módulo 1 no está archivado] → Este change solo modifica el requisito del Módulo 2 de
  `parte-3-datos`. Se pueden archivar en cualquier orden.

## Plan de migración

1. La base:
   - la imagen y el `compose.yaml` de Spark, con la memoria medida y el clúster opcional;
   - el generador de partidas en `codigo/comun/`, con sus pruebas y el tamaño por defecto medido;
   - el corpus con su programa de descarga y su `README.md`.
2. El código de las lecciones: el MapReduce en Python (03), los programas de PySpark (05 a 09), la
   medida frente a DuckDB (11) y el módulo de funciones de la práctica con su referencia (12).
3. El camino A de la 12 completo, con las tablas en `proyectos/el-bestiario/datos/`; después, el camino
   B en Databricks, con la cuenta que diga el autor.
4. `piloto.md` y la sección del módulo en `manual-tasks.md`.
5. Las lecciones en orden, con el punto de control al final.
6. El `README.md` del módulo, el de los datos, el de `codigo/`, el del corpus y el glosario.
7. Revisión final, cuando lleguen los formularios, y "Para el siguiente change", que dice al Módulo 3
   cómo usar el generador para sus eventos.
8. Archivar el change.

## Preguntas abiertas

- La licencia del canon de *El Bestiario*, que el `README.md` de los datos sigue dejando pendiente.
  No afecta al corpus, que es de dominio público.
- La versión exacta de Spark y la etiqueta de su imagen, que se fijan al implementar con la estable de
  ese día.
