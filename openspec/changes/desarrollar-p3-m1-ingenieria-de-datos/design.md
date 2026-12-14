# Diseño: desarrollar el Módulo 1 de la Parte III, "Ingeniería de datos"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- **Parte II.** Está redactada. Su change (`desarrollar-p2-bases-tecnicas`) sigue abierto con tareas del
  autor: ilustraciones, formularios de lectores y revisión final. Este change no depende de ellas.
  El alumno ya sabe, de la Parte II:
  - leer ficheros, JSON y YAML (las fichas tienen *frontmatter* YAML);
  - usar pandas sobre las fichas (02-01-20);
  - hacer peticiones HTTP (02-03-10) y usar Git;
  - montar el entorno con Docker Compose (02-04-08 y 02-04-11);
  - entender colas, *workers* y reintentos (02-05-09).

  Ha visto también ficheros TOML (`pyproject.toml`) y YAML (`compose.yaml`) sin que nadie le explicara
  el formato.
- **Reglas del código**, fijadas en la Parte II:
  - un solo proyecto de uv en `codigo/`, con Python 3.15;
  - el código de cada lección en su ruta, con sus pruebas al lado;
  - pruebas sin red ni clave, y pruebas `real` opcionales;
  - un `conftest.py` que hace que cada prueba importe el programa de su carpeta.
- **Datos del canon.** Las 22 fichas de `proyectos/el-bestiario/criaturas/` tienen un *frontmatter*
  YAML con:
  - `id`, `nombre` y `region`;
  - `tradicion`: `origen`, `fuentes`, `tipo`, `tamano`, `habitat`, `comportamiento` y `rasgos`;
  - `juego`: cinco atributos y `nivel_desafio`.

  La plantilla, que empieza por `_`, explica la fórmula del nivel de desafío.
- **Comprobaciones previas** (13-12-2026):
  - con uv y Python 3.15 se resuelven:
    - Prefect 3.9, DuckDB 2.0 y PyArrow 26;
    - dbt-duckdb 1.11, dlt 1.33, clickhouse-connect 1.14 y Dagster 1.13.

    Solo se ha comprobado que las versiones resuelven; la instalación se prueba al implementar.
  - La API de búsqueda de Wikidata responde. Buscar "cuélebre" devuelve el elemento genérico
    "dragón", así que emparejar criaturas por nombre no es fiable.
  - La versión estable de Airflow es la 3.4.
- **Decisiones del autor:**
  - un change por módulo en la Parte III;
  - la práctica de orquestación con dos caminos, Prefect y Airflow, a elegir por el alumno;
  - YAML y TOML en el módulo, brevemente, como formatos de configuración;
  - herramientas de ETL y ELT, de *data warehouse* y de orquestación, de código abierto y
    empresariales, con cómo se instalan y cómo se usan;
  - el criterio de la decisión 3 para elegir qué herramientas se explican a fondo, y ofrecer una
    empresarial gratuita solo junto a una alternativa local de código abierto;
  - Prefect y Airflow como caminos iguales en la práctica 15, sin que ninguno sea el principal;
  - en *warehouses*, PostgreSQL primero para todos, y después ClickHouse o el *sandbox* de BigQuery
    como caminos paralelos a elegir.
- **Demanda en el empleo** (consultada el 13-12-2026, fuentes en la decisión 3): SQL y Python van muy
  por delante de todo; dbt es la herramienta de transformación más pedida; Airflow, el orquestador más
  pedido; y en *warehouses* mandan Snowflake y Databricks, seguidos de BigQuery y Redshift, todos
  empresariales. Los recuentos varían mucho según la muestra, y para España solo hay blogs de empleo,
  no recuentos de ofertas.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 16 lecciones del módulo.
- Dejar en `proyectos/el-bestiario/datos/` un catálogo limpio, documentado y reproducible, que usarán
  los Módulos 2 a 6 y la Parte IV.
- Ofrecer dos caminos de orquestación completos sin duplicar el *pipeline*, y dos caminos de
  *warehouse* columnar que cargan el mismo catálogo.
- Dar un mapa de las herramientas del sector que el alumno pueda usar para elegir, con una prueba real
  de una herramienta de código abierto en cada familia.

**Fuera de alcance:**
- Lo que el apartado "Fuera de alcance" de `proposal.md` asigna a otros módulos.
- Crear cuentas obligatorias en servicios empresariales o en la nube. La única cuenta es la del
  *sandbox* de BigQuery, sin tarjeta, en uno de los dos caminos de la lección 11. El otro camino,
  ClickHouse, no la necesita, y nada más del módulo depende de ella.
- Un manual de cada herramienta: las lecciones dan lo necesario para elegir, instalar y dar el primer
  paso, y enlazan la documentación oficial.
- Programar el *pipeline* para que se ejecute solo, con un horario: la lección 12 explica la
  programación, y la práctica la muestra en cada orquestador sin dejarla activa.

## Decisiones

### 1. Dieciséis lecciones en cuatro bloques

| Lección | Tipo | Contenido |
| --- | --- | --- |
| 01 Los datos de un sistema de IA | `teoria` | De dónde vienen los datos, qué hace la ingeniería de datos y el *pipeline* como idea. Un diagrama de las fuentes al modelo |
| 02 Formatos de texto: CSV, JSON, YAML y TOML | `teoria` | Ver la decisión 2 |
| 03 Formatos columnares: Parquet | `teoria` | Filas frente a columnas, esquema, compresión y lectura parcial. Mide tamaño y tiempo frente a CSV con un fichero generado |
| 04 SQL para consultar datos | `teoria` | `SELECT`, `WHERE`, `GROUP BY`, `JOIN` y `ORDER BY` sobre las fichas, con DuckDB. SQLite y las bases con servidor, como alternativas |
| 05 Extraer datos de fuentes abiertas | `teoria` | Ficheros, API y web. Identificadores estables, límites de uso, `User-Agent`, copia guardada. Por qué Wikidata (CC0). Enlaza 02-03-10 y el Módulo 6 |
| 06 ETL y ELT | `teoria` | Transformar antes o después de cargar, y cuándo conviene cada uno. Diagrama en Mermaid. Menciona el *streaming* y enlaza el Módulo 3 |
| 07 Las herramientas de ETL y ELT hoy | `herramienta` | Ver la decisión 3 |
| 08 Calidad del dato | `teoria` | Completitud, validez, unicidad, coherencia y actualidad. Comprobaciones en código, avisos frente a errores. Enlaza el Módulo 5 para los contratos |
| 09 Data lake, data warehouse y lakehouse | `teoria` | Qué guarda cada uno, para quién y con qué formato. Los formatos de tabla abiertos (Delta Lake, Apache Iceberg) como idea. Diagrama en Mermaid |
| 10 Los data warehouses hoy | `herramienta` | Ver la decisión 3: el panorama, y PostgreSQL a fondo |
| 11 Un warehouse columnar: ClickHouse o BigQuery | `herramienta` | Ver la decisión 4 |
| 12 Pipelines y orquestación | `teoria` | El DAG, las dependencias, los reintentos, la programación, la idempotencia y el relleno de fechas pasadas. Enlaza 02-05-09 |
| 13 Los orquestadores de hoy | `herramienta` | Ver la decisión 3 |
| 14 Construye el pipeline del catálogo | `practica` | Ver la decisión 7 |
| 15 Orquesta tu pipeline: Prefect o Airflow | `practica` | Ver la decisión 8 |
| 16 Repaso | `practica` | Al menos una pregunta por lección, de la 01 a la 15, y un reto |

Los bloques: los datos y sus formatos (01 a 04), mover y limpiar datos (05 a 08), dónde se guardan
(09 a 11), y *pipelines* y orquestación con la práctica y el repaso (12 a 16).

Cada lección de herramientas va justo después de su lección de concepto: 06 y 07, 09 con 10 y 11, y
12 y 13.
Así el alumno lee primero la idea y después el mercado.

**Alternativas descartadas:**
- Una sola lección de práctica, como en la Parte II. El *pipeline* y su orquestación son dos
  habilidades distintas, y con dos caminos de orquestación la lección sería demasiado larga.
  Separarlas deja que quien no pueda usar Docker termine la 14 entera.
- Una sola lección de herramientas para las tres familias: no cabría en el límite de longitud con
  instalación y uso de cada una.
- Una sola lección de *warehouses* con PostgreSQL y los dos caminos: tres instalaciones y el panorama
  superan el límite de longitud. Separar los caminos en la 11 repite la forma de la práctica 15.

### 2. YAML y TOML en la lección de formatos de texto

La lección 02 dedica una sección breve a los formatos de configuración:

- **YAML:** sangría con espacios, listas y diccionarios, y sus trampas, como los valores que se
  convierten solos en otro tipo. Ejemplos: el *frontmatter* de las fichas y `compose.yaml`.
- **TOML:** secciones y claves con tipos claros. Ejemplo: `pyproject.toml`.
- **Por qué sirven para configurar y no para guardar datos:** están pensados para que una persona los
  escriba y los lea, no para miles de filas.
- **Cómo se leen desde Python:** PyYAML, que ya está en el proyecto, y `tomllib`, de la biblioteca
  estándar. Un ejemplo corto con salida real.

JSON Lines se queda en la misma lección, como el formato para muchos registros JSON, uno por línea.
La lección enlaza 02-01-08 (leer y escribir ficheros) sin repetirla.

### 3. Tres lecciones de herramientas: ETL y ELT, *warehouses* y orquestadores

Las lecciones 07, 10 y 13 siguen la misma estructura, para que el alumno compare:

1. **Tipos de herramienta** de la familia, y cómo se construye un proceso con cada tipo:
   - con código (Python o SQL en ficheros, en Git);
   - con un editor visual, arrastrando pasos;
   - con conectores ya hechos que se configuran.
2. **Código abierto frente a empresarial.** Qué significa cada cosa y la distinción que más confunde:
   - las licencias de código abierto (Apache 2.0, MIT);
   - las que dejan ver el código pero restringen el uso comercial (ELv2, BSL);
   - el modelo *open core*: núcleo abierto y funciones de pago;
   - los servicios gestionados de las nubes.

   Lo explica a fondo la 07; la 10 y la 13 lo resumen y la enlazan. Las licencias en general, en el
   Módulo 6.
3. **Tabla de herramientas**, con, para cada una:
   - el tipo;
   - la licencia;
   - la forma de pago;
   - cómo se instala o se contrata;
   - cómo se usa.
4. **Prueba en local** de una herramienta de código abierto con los datos de *El Bestiario*, con
   salidas reales.
5. **Las empresariales**: cómo se contratan (prueba gratuita, pago por uso, licencia anual, *marketplace*
   de la nube) y cómo se trabaja con ellas (interfaz web, SQL, conectores, SDK de Python). Si una de
   las más pedidas se puede usar gratis y sin tarjeta, se ofrece guiada, siempre junto a una
   alternativa local de código abierto: qué cuenta crear, qué límites tiene el uso gratuito y cómo
   borrar lo creado. En *warehouses* es uno de los caminos de la lección 11 (decisión 4).
6. **Cómo elegir**: criterios del equipo, del volumen y del presupuesto.

**Criterio para elegir qué se explica a fondo** (instalación, configuración y manejo):

- **De código abierto**, la más pedida en las ofertas de empleo entre las que funcionan en un portátil
  de 8 GB de RAM. La ficha anota las fuentes de demanda y su fecha.
- **Empresarial**, solo si una de las más pedidas se puede usar gratis y sin tarjeta, y siempre con
  una alternativa local de código abierto. Las demás se describen sin prueba.

Comprobado el 13-12-2026:

- dbt Core es la más pedida para transformar, y funciona con DuckDB sin servidor.
- Entre los *warehouses* de código abierto, ninguno se acerca en demanda a los empresariales.
  PostgreSQL es la base de datos de código abierto más extendida y la que más aparece en las ofertas.
  ClickHouse apenas aparece, pero es columnar, funciona en local y lo eligió el autor como alternativa
  a BigQuery (decisión 4).
- De los *warehouses* empresariales:
  - **BigQuery** tiene un *sandbox* sin tarjeta ni cuenta de facturación: 1 TB de consultas al mes y
    10 GB de almacenamiento, con tablas que caducan a los 60 días.
  - **Snowflake** ofrece una prueba de 30 días o 400 $ de crédito. Su página de alta dice que no pide
    tarjeta, pero su documentación pide una para reactivar la cuenta. No cumple el criterio con
    seguridad, y además caduca.
  - **Databricks Free Edition** es gratuita, sin uso comercial. Se basa en Spark, así que se propone
    para el Módulo 2.
- Airflow es el orquestador más pedido, y Prefect el más ligero. Los dos son los caminos de la práctica
  15, al mismo nivel, por decisión del autor.

Fuentes de demanda:
- dev.to, "I labeled 270,000 job posts" (diciembre de 2026);
- huntr.co, "Data Engineer Skills";
- jobstrack.io;
- jobrise.io, sobre España.

Fuentes de los planes gratuitos: la documentación oficial de BigQuery (*sandbox*), Snowflake (cuentas de
prueba) y Databricks (Free Edition). Todo se vuelve a comprobar al redactar cada lección.

**Candidatas por familia**, que se confirman en fuentes oficiales al redactar, con la fecha en la ficha:

| Familia | Código abierto | Empresariales y gestionadas | Prueba en local |
| --- | --- | --- | --- |
| ETL y ELT (07) | dbt Core, dlt, Meltano, Apache NiFi, Apache Hop; Airbyte, con su licencia aclarada | Fivetran, Informatica, Qlik Talend, Matillion, dbt Cloud; AWS Glue, Azure Data Factory, Google Cloud Dataflow | dbt Core con su adaptador de DuckDB: modelos SQL que transforman el catálogo dentro de DuckDB (ELT). Si dbt Cloud tiene un plan gratuito sin tarjeta, se valora al redactar ofrecerlo guiado como alternativa a dbt Core, y se consulta al autor |
| *Data warehouses* (10 y 11) | PostgreSQL como almacén pequeño, ClickHouse, Apache Doris, StarRocks, DuckDB; Trino sobre Iceberg como *lakehouse* | Snowflake, Google BigQuery, Amazon Redshift, Databricks SQL, Microsoft Fabric | 10: PostgreSQL en Docker, para todos: cargar el catálogo, consultarlo con SQL y conectarse desde Python. 11: ClickHouse en Docker o el *sandbox* de BigQuery, a elegir (decisión 4) |
| Orquestadores (13) | Apache Airflow, Prefect, Dagster, Kestra | Astronomer, Prefect Cloud, Dagster+; Amazon MWAA, Google Cloud Composer, AWS Step Functions, Azure Data Factory | Las órdenes de instalación y arranque de Airflow, Prefect y Dagster, comprobadas; el uso completo, en la práctica 15 |

**Por qué estas pruebas:**
- **dbt con DuckDB** enseña el ELT de verdad: los datos ya están cargados y la transformación se
  escribe en SQL, versionado en Git. No necesita servidor.
- **PostgreSQL** es la base de datos de código abierto más pedida. Tiene imagen oficial, funciona en un
  solo contenedor con poca memoria y sirve como almacén pequeño. La lección explica también su límite:
  guarda por filas y no está pensado para analizar grandes volúmenes, que es lo que resuelven los
  *warehouses* columnares de la 11. Encaja con lo aprendido en Docker y en SQL (04).
- **Los orquestadores** se usan a fondo en la práctica 15. Repetirlo en la 13 alargaría la lección sin
  enseñar nada nuevo. La 13 da la instalación de los tres, incluido Dagster, que no está en la práctica.

**Longitud:** si una lección supera el máximo de la guía de estilo, se divide en dos: una de código
abierto y otra de empresariales. Se anota en la ficha y en la lista de la spec.

**Alternativas descartadas:**
- Airbyte como prueba de ETL en local: su instalación local pide varios GB de memoria y un clúster de
  Kubernetes ligero, demasiado para un portátil de 8 GB.
- Apache Doris o StarRocks como prueba de *warehouse*: necesitan más memoria y más de un proceso.
- La prueba de Snowflake: caduca a los 30 días y su documentación pide tarjeta para reactivarla.
- Hacer obligatorio el camino de BigQuery: crear una cuenta de Google no debe ser requisito del curso.

### 4. Dos caminos de *warehouse* columnar: ClickHouse o BigQuery

Por decisión del autor, PostgreSQL se explica primero, para todos, en la lección 10, y la lección 11
ofrece dos caminos paralelos de *warehouse* columnar. El alumno elige uno:

- **Camino A, ClickHouse en Docker.** De código abierto (Apache 2.0), en su equipo y sin cuenta. Un
  `compose.yaml` en la carpeta de la lección, con la imagen oficial y la versión fijada. Es el camino
  recomendado para quien no quiera crear una cuenta o no tenga conexión estable.
- **Camino B, el *sandbox* de BigQuery.** Empresarial, en la nube, gratis y sin tarjeta, con una cuenta
  de Google. Se trabaja en la consola web y, desde Python, con su biblioteca de cliente. La lección dice
  sus límites y cómo borrar el conjunto de datos al terminar.

**Los dos caminos hacen lo mismo**, para que el resultado se pueda comparar:
1. crear la tabla del catálogo;
2. cargar `catalogo.parquet` desde `proyectos/el-bestiario/datos/`;
3. repetir las consultas de la lección 04 y la de la 10;
4. consultar desde Python;
5. comparar con PostgreSQL: cómo se guarda (filas frente a columnas), cómo se paga o qué recursos usa,
   y cuándo conviene cada uno.

Con 22 criaturas no se nota la diferencia de velocidad. La lección lo dice, y en el camino A usa
además un fichero generado más grande, como en la lección 03, para medirla. En el camino B no, porque
gastaría cuota.

**Tipo:** `herramienta` y `volatil`, porque depende de productos y planes concretos.

**Alternativas descartadas:**
- BigQuery como prueba opcional al final de la 10: el autor prefiere que los dos *warehouses*
  columnares sean caminos iguales.
- Hacer los dos caminos: alarga el módulo y obliga a crear la cuenta.
- Snowflake como camino B: caduca y su documentación pide tarjeta para reactivar la cuenta.

### 5. SQL con DuckDB

La lección 04 enseña SQL con DuckDB:

- funciona dentro de Python, sin servidor;
- consulta directamente ficheros CSV y Parquet y *DataFrames* de pandas;
- es un motor analítico, como los *warehouses* de las lecciones 09 a 11, así que el SQL que se
  aprende sirve allí.

SQLite, que viene con Python, se nombra como alternativa para datos de aplicaciones. PostgreSQL y las
bases con servidor se nombran para cuando varios programas escriben a la vez.

**Alternativa descartada:** SQLite como motor principal. Es transaccional, no analítico, y no lee
Parquet sin extensiones. Usarlo enseñaría SQL igual de bien, pero la práctica no podría consultar el
catálogo en Parquet directamente.

### 6. Wikidata como fuente abierta, con identificadores fijos y copia guardada

El *pipeline* completa el canon con Wikidata:

- **Licencia.** Los datos de Wikidata son CC0, sin obligación de atribución ni de compartir igual. La
  lección 05 lo explica y enlaza el Módulo 6. Los textos de Wikipedia (CC BY-SA) no se usan.
- **Identificadores fijos.** Un fichero de fuentes, en la carpeta de la lección 14, asigna a cada
  criatura su identificador de Wikidata (`Q...`), elegido a mano al implementar. Si no hay un elemento
  adecuado, el campo queda vacío y el informe de calidad lo señala, lo que la lección 08 usa como
  ejemplo. Emparejar por nombre se descarta: la búsqueda de "cuélebre" devuelve el dragón genérico.
- **Copia guardada.** Las respuestas de Wikidata se guardan en la carpeta de la lección, en JSON. El
  *pipeline* lee la copia por defecto, y una opción la actualiza desde la red. Así el resultado es
  reproducible, las pruebas no usan la red y el alumno sin conexión puede seguir.
- **Qué campos se toman:** la etiqueta en castellano y en inglés, la descripción en castellano y la
  mitología o el folclore al que pertenece, si el elemento lo tiene. Los campos exactos se fijan al
  implementar, según lo que tengan los elementos elegidos.
- **Petición responsable:** la API de Wikidata pide un `User-Agent` que identifique el programa. El
  *pipeline* usa uno genérico del curso, sin datos personales, y la lección explica qué poner en un
  proyecto propio.

**Alternativas descartadas:**
- La consulta SPARQL de Wikidata: más potente, pero es un lenguaje nuevo, y la API de entidades basta.
- Raspar páginas web: frágil, y con licencias poco claras.
- DBpedia: deriva de Wikipedia y hereda su licencia.

### 7. Práctica 14: el pipeline en Python normal

En `codigo/03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/`:

1. **Extraer:** leer las fichas del canon (YAML) y la copia de Wikidata.
2. **Transformar:** aplanar el *frontmatter*, unir las dos fuentes por el `id` de la criatura y fijar
   tipos. Las listas, como `rasgos` y `habitat`, son columnas de listas en Parquet y texto separado por
   `;` en CSV.
3. **Validar:** comprobaciones de calidad. Los errores detienen el *pipeline*; los avisos van al
   informe y no lo detienen. Comprobaciones previstas:
   - `id` único y presente en todas;
   - campos obligatorios llenos;
   - atributos de juego entre 1 y 10;
   - región entre las siete del canon;
   - identificador de Wikidata con formato válido, o vacío con aviso;
   - `nivel_desafio` coherente con la fórmula de la plantilla, como aviso.
4. **Cargar:** escribir el catálogo en Parquet y CSV en `proyectos/el-bestiario/datos/`, y crear una base
   de DuckDB con la tabla del catálogo.

Cada paso es una función que recibe y devuelve datos, sin estado oculto. El programa tiene una orden
para ejecutarlo de principio a fin. Las pruebas comprueban:
- cada paso, con datos pequeños;
- que una validación falla con datos malos;
- que el *pipeline* completo, en una carpeta temporal, da el mismo catálogo que el guardado en el
  repositorio.

Lleva "En tu empresa, esto es..." (el *pipeline* que carga cada noche el catálogo de productos desde el
ERP y la web) y "Si trabajas con tu propio mundo...", porque usa los campos concretos del canon. La
lección dice qué herramientas de la lección 07 harían este mismo trabajo en una empresa.

### 8. Práctica 15: dos caminos de orquestación

Los dos caminos importan las funciones de la práctica 14, sin copiarlas.

**Camino A, Prefect:**
- Prefect entra en las dependencias del proyecto del curso.
- El flujo convierte cada paso en una tarea, con reintentos en la extracción.
- Se ejecuta en local con `uv run`, sin servidor. La interfaz web es opcional, con el servidor local de
  Prefect.
- Funciona en Windows, macOS y Linux sin Docker, y también en el contenedor del curso.

**Camino B, Airflow:**
- Airflow **no** entra en el proyecto del curso. Tiene sus propias restricciones de versiones y, en
  Windows, solo funciona con Docker.
- La carpeta de la lección tiene un `compose.yaml` propio:
  - parte de la imagen oficial de Airflow, con la versión fijada;
  - le añade las bibliotecas del *pipeline* con un `Dockerfile` corto;
  - lo arranca en modo `standalone`, un solo contenedor con base de datos SQLite;
  - monta el DAG, el código de la práctica 14 y `proyectos/`.
- El DAG ejecuta los mismos pasos como tareas, con sus dependencias y reintentos.
- La lección dice la memoria que necesita, medida al implementar, y lo compara con el entorno del curso.

**Para quien no use Docker**, la lección recomienda el camino A. Las dos rutas terminan igual: el
catálogo actualizado y una ejecución correcta en la interfaz del orquestador o en la terminal.

**Cómo importan el código de la 14:** la carpeta de la 15 añade la de la 14 a la ruta de importación,
en una línea explicada en la lección. En Airflow, el montaje hace lo mismo. La línea exacta y su
prueba se comprueban al implementar con el `conftest.py` del curso.

**Alternativas descartadas:**
- Un solo orquestador: el autor quiere que el alumno elija.
- Dagster como camino: se instala y se arranca en la lección 13.
- Instalar Airflow con uv en el proyecto del curso: choca con sus restricciones de versiones y con
  Python 3.15, y no funciona en Windows sin Docker.

### 9. El catálogo, material común de *El Bestiario*

La spec `estructura-curso` manda guardar los materiales comunes de un proyecto conductor en
`proyectos/<proyecto>/`. El catálogo lo usarán varios módulos, así que vive en
`proyectos/el-bestiario/datos/`:

- `catalogo.parquet` y `catalogo.csv`, que **se guardan en el repositorio**: son pequeños, deterministas
  y los usarán los módulos siguientes sin ejecutar el *pipeline*;
- la base de DuckDB, que **no se guarda**: es binaria, depende de la versión de DuckDB y se regenera en
  segundos (va al `.gitignore`);
- un `README.md` con las columnas, su tipo y su origen, las fuentes con sus licencias, y cómo
  regenerar el catálogo.

El `README.md` de `proyectos/el-bestiario/` enlaza la carpeta. El Módulo 5 usará este `README.md` como
punto de partida de la ficha y el linaje del conjunto de datos.

Las pruebas de las lecciones 07, 10 y 11 leen este catálogo, pero no lo modifican: dbt escribe en la
carpeta de su lección, que el `.gitignore` excluye; PostgreSQL y ClickHouse guardan sus datos en
volúmenes de Docker, y BigQuery, en la cuenta del alumno.

### 10. Dependencias y contenedores

- **PyArrow** (Parquet), **DuckDB**, **Prefect** y **dbt-duckdb** pasan a las dependencias de
  `codigo/pyproject.toml`.
- Antes de redactar, se comprueba que `uv lock` resuelve con las dependencias actuales y que todas las
  pruebas siguen pasando.
- Se mide cuánto crece la imagen del curso. Si Prefect o dbt la hacen crecer demasiado, o chocan con
  otra dependencia, pasan a un grupo de dependencias opcional, y su lección explica cómo instalarlo.
  **Resultado (13-12-2026):** dbt-duckdb añadía unos 350 MB (dbt-core 1.12 trae un binario de 176 MB)
  para una sola lección, así que va en el grupo `dbt`; se usa con `uv run --group dbt dbt ...`. Con
  PyArrow, DuckDB y Prefect, la imagen pasa de 1,02 GB a 1,59 GB.
- **PostgreSQL**, **ClickHouse** y **Airflow** se ejecutan con sus imágenes oficiales, con la versión
  fijada, cada uno con un `compose.yaml` en la carpeta de su lección. No se añaden al `compose.yaml` del curso, para no
  cargar el entorno de todos los días.
- Para conectarse desde Python hacen falta clientes: el de PostgreSQL (por ejemplo, psycopg), el de
  ClickHouse (clickhouse-connect) y la biblioteca de cliente de BigQuery. Se decide al implementar si entran en el proyecto o en
  un grupo opcional, con la misma comprobación de `uv lock` y de las pruebas.
- dlt y Dagster no entran en el proyecto: la lección da sus órdenes de instalación, que se comprueban en
  un proyecto aparte.

### 11. Ejemplos de las lecciones

"En el proyecto conductor" usa *El Bestiario*: las fichas como datos de origen, Wikidata como fuente
externa y el catálogo como resultado. "En el mundo real" usa casos de trabajo: el catálogo de productos
de una tienda, las incidencias de soporte, las ventas diarias o los registros de una aplicación.

### 12. Diagramas e ilustraciones

- **Mermaid:**
  - de las fuentes al modelo (01);
  - ETL frente a ELT (06);
  - lago, almacén y *lakehouse* (09);
  - el DAG del *pipeline* del catálogo (12 y 14).
- **Excalidraw:** una ilustración, filas frente a columnas (03). Claude escribe su ficha y el autor la
  dibuja.
- **Esquemas de pantalla:** como mucho uno por lección de herramientas (07, 10, 11 y 13), solo si la lección
  lo necesita, con su ficha. Se decide al redactarla.

### 13. Piloto ligero

Se repite el piloto de la Parte II, en un `piloto.md` para este módulo:

- **Ficha por lección**, con la plantilla de la Parte II: las filas "Código y pruebas" y "Datos de
  producto comprobados", sin "Proveedores probados" ni "Adelantos del Módulo 3", que no aplican.
- **Lectores.** El Lector A (técnico júnior) lee todo el módulo. El Lector E no lo lee: la Parte III
  supone que el alumno ya programa. El formulario añade:
  - "¿El código funcionó siguiendo solo el texto?";
  - "Sistema operativo";
  - "Camino elegido en la 11 y en la 15, y por qué";
  - en las lecciones de herramientas: "¿Sabrías elegir una herramienta para tu caso con esta lección?".
- **Reglas de decisión.** Las de la Parte II que aplican, y tres nuevas:

  | Señal | Decisión |
  | --- | --- |
  | Un lector no consigue terminar el camino de Airflow por memoria o por Docker | Revisar los requisitos de la 15 y reforzar la recomendación del camino de Prefect |
  | Un lector no entiende por qué el catálogo se guarda en `proyectos/` y la base de DuckDB no | Revisar la decisión 9 en la lección 14 y en el `README.md` de los datos |
  | Un lector responde "no" a la pregunta de elegir herramienta en una lección de herramientas | Revisar la sección "Cómo elegir" de esa lección y añadir un caso resuelto |

- **Tareas del autor** en `manual-tasks.md`, con el identificador `03-01-LL`:
  - una por lección para el Lector A;
  - una por lección para la revisión del autor;
  - una por la ilustración, y una por cada esquema de pantalla si lo hay;
  - una para hacer los dos caminos de la 11 y los dos de la 15 en su equipo;
  - una para revisar las tablas de herramientas de 07, 10, 11 y 13.

### 14. Glosario

Términos previstos:

- CSV, JSON Lines, YAML, TOML, Parquet, formato columnar y esquema de datos;
- SQL y base de datos;
- *pipeline* de datos, ETL, ELT y calidad del dato;
- *data lake*, *data warehouse* y *lakehouse*;
- orquestador, DAG e idempotencia;
- código abierto y servicio gestionado.

Ya existen y se enlazan: "JSON", "Esquema JSON", "API", "HTTP", "Dependencia" y "Cola". Si "esquema
de datos" y "Esquema JSON" se confunden, la definición nueva lo aclara.

### 15. Promesa de la Parte I

La lección 01-04-07 dice que pasar las fichas a una tabla "es, en pequeño, lo que harás con código en la
Parte III" y enlaza el `README.md` de la parte. Pasa a enlazar 03-01-14. Solo cambia el destino del
enlace, respetando el final de línea del fichero.

## Riesgos / Compromisos

- [Airflow es pesado y cambia de versión a menudo] → Imagen oficial con la versión fijada, modo
  `standalone` y memoria medida al implementar. El camino de Prefect queda como recomendado para
  equipos modestos o sin Docker.
- [Prefect o dbt chocan con las dependencias del curso o no se instalan en Python 3.15] → Se comprueba
  primero, antes de redactar (decisión 10). Si chocan, pasan a un grupo opcional; si dbt no se instala,
  la prueba de la 07 cambia a dlt, que también resuelve.
- [Las tablas de herramientas caducan pronto: cambian licencias, nombres y planes] → Lecciones
  `volatil` con la fecha, datos de fuentes oficiales y una tarea del autor para revisarlas. Las
  lecciones de concepto no dependen de ellas.
- [Las lecciones de herramientas superan la longitud máxima] → Se dividen en código abierto y
  empresariales (decisión 3), y se actualiza la lista de la spec.
- [Parecer publicidad de un producto empresarial] → Varias herramientas por familia, los mismos campos
  para todas y criterios de elección, como pide la neutralidad de proveedores. BigQuery es uno de dos
  caminos, junto a ClickHouse, y la lección dice por qué se eligió: es la única de las más pedidas
  gratuita y sin tarjeta.
- [La demanda de empleo se mide mal y cambia] → El criterio se aplica con las fuentes y la fecha en la
  ficha, y se revisa cuando se revise la lección. Un cambio de demanda cambia la herramienta explicada
  a fondo, no las lecciones de concepto.
- [El *sandbox* de BigQuery cambia sus condiciones o empieza a pedir tarjeta] → Se comprueba al
  redactar y al revisar la lección. Si deja de cumplir el criterio, su camino se retira y la lección 11
  queda solo con ClickHouse.
- [El alumno sube datos a la cuenta de BigQuery y los olvida] → El camino termina con cómo borrar el
  conjunto de datos. Con el catálogo del Bestiario no hay datos personales.
- [Wikidata cambia, limita las peticiones o no responde] → La copia guardada hace que el *pipeline*, las
  pruebas y el catálogo no dependan de la red. Actualizar la copia es opcional.
- [Una criatura no tiene un buen elemento en Wikidata] → El campo queda vacío y el informe de calidad
  lo señala: es parte de lo que se enseña.
- [El change de la Parte II no está archivado] → Este change solo modifica `parte-3-datos`, que el
  change de la Parte II no toca. Se pueden archivar en cualquier orden.
- [La licencia del contenido del curso sigue sin decidir] → El `README.md` de los datos dice la licencia
  de Wikidata y deja la del canon con la que decida el autor (pregunta abierta).

## Plan de migración

1. Base del código:
   - las dependencias nuevas, con `uv lock` y las pruebas;
   - el fichero de fuentes con los identificadores de Wikidata y su copia guardada;
   - el *pipeline* con sus pruebas y el catálogo en `proyectos/el-bestiario/datos/`.
2. Las pruebas de las lecciones de herramientas: el proyecto de dbt (07), PostgreSQL en Docker (10),
   los dos caminos de la 11 (ClickHouse en Docker y el *sandbox* de BigQuery), y las órdenes de
   instalación de los orquestadores (13).
3. Los dos caminos de la práctica 15 funcionando: Prefect en local y en el contenedor del curso, y
   Airflow en su contenedor, con la memoria medida.
4. `piloto.md` y la sección del módulo en `manual-tasks.md`.
5. Las lecciones en orden, con su punto de control al final.
6. El `README.md` del módulo, el de los datos, el de `proyectos/el-bestiario/`, el glosario,
   `codigo/README.md` y el enlace de 01-04-07.
7. Revisión final, cuando lleguen los formularios, y "Para el siguiente change", que dice al Módulo 2
   qué hay en el catálogo y qué falta para los registros de partidas.
8. Archivar el change.

## Preguntas abiertas

- La licencia del canon de *El Bestiario* y del contenido del curso, que el `README.md` de los datos
  tiene que citar. Si no se decide antes, el `README.md` lo deja indicado y se completa después.
