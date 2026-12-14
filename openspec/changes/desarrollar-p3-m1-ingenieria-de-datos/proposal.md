# Propuesta: desarrollar el Módulo 1 de la Parte III, "Ingeniería de datos"

## Por qué

La Parte II está redactada. El alumno ya programa en Python, usa pandas sobre las fichas de *El
Bestiario*, trabaja con Git y tiene un entorno con Docker. La Parte III empieza aquí, y sus seis módulos
solo están descritos por temas. Este módulo es la base de los otros cinco:

- produce el conjunto de datos de *El Bestiario* que usarán Spark, la nube, el gobierno del dato y la
  Parte IV;
- introduce los formatos, el almacenamiento, las herramientas y los *pipelines* de los que hablan
  todos.

El autor ha elegido un change por módulo para la Parte III, como en la Parte I.

## Qué cambia

- **El módulo pasa a tener 16 lecciones en un orden fijo**, en cuatro bloques:
  - los datos y sus formatos (01 a 04);
  - mover y limpiar datos (05 a 08);
  - dónde se guardan (09 a 11);
  - *pipelines* y orquestación, con la práctica y el repaso (12 a 16).
- **Formatos de configuración.** La lección de formatos de texto añade YAML y TOML, brevemente, como
  los formatos habituales de los ficheros de configuración. Enlaza los ficheros que el alumno ya
  conoce: el *frontmatter* de las fichas, `pyproject.toml` y `compose.yaml`.
- **SQL con DuckDB.** El módulo añade una lección de SQL, un tema que la spec no nombra: sin él no se
  puede hablar de *data warehouse* ni de ELT. DuckDB funciona dentro de Python, sin servidor, y lee
  Parquet directamente.
- **Cuatro lecciones de herramientas** (`herramienta`, `volatil`) para las tres familias de
  herramientas del módulo:
  - las de ETL y ELT;
  - los *data warehouses*, en dos lecciones: el panorama con PostgreSQL, y un *warehouse* columnar a
    elegir;
  - los orquestadores de *pipelines*.

  Cada una explica:
  - los tipos de herramienta y cómo se construye un proceso con ellas: con código, con un editor
    visual o con conectores ya hechos;
  - cuáles son de código abierto y cuáles empresariales, con su licencia y su forma de pago;
  - cómo se instalan o se contratan, y cómo se usan.

  **Criterio de elección.** En cada familia se explica a fondo, con instalación, configuración y
  manejo, la herramienta de código abierto más pedida en las ofertas de empleo que funcione en un
  portátil de 8 GB:
  - dbt Core, con DuckDB, para ELT;
  - PostgreSQL en Docker como primer almacén, para todos;
  - Airflow y Prefect para orquestar, en la práctica, como dos caminos iguales.

  Además, cuando una herramienta empresarial muy pedida se puede usar gratis y sin tarjeta, se ofrece
  guiada, siempre junto a una alternativa local de código abierto, para que nadie tenga que crear una
  cuenta. En este módulo, **la lección 11 ofrece dos caminos paralelos de *warehouse* columnar, a
  elegir: ClickHouse en Docker o el *sandbox* de BigQuery.** ClickHouse no es de los más pedidos, pero
  lo eligió el autor como el *warehouse* columnar de código abierto que se puede usar en local.

  Las lecciones de concepto (formatos, SQL, extracción, ETL y ELT, calidad, almacenamiento y
  orquestación) siguen siendo `estable` y no dependen de ningún producto.
- **La práctica en dos lecciones:**
  1. Construir el *pipeline* del catálogo en Python normal, con pruebas. Lee las fichas del canon y
     las completa con Wikidata, una fuente abierta con licencia CC0. Después limpia y valida los
     datos, y escribe el catálogo en Parquet y en DuckDB.
  2. Orquestarlo. **Hay dos caminos, a elegir: Prefect o Apache Airflow**, como decidió el autor. Los
     dos ejecutan las mismas funciones del paso anterior.
- **El catálogo es un material común de *El Bestiario*.** Vive en `proyectos/el-bestiario/datos/`, con
  un `README.md` que describe sus columnas y su origen. Se guarda en el repositorio, para que los
  módulos siguientes y la Parte IV lo usen sin ejecutar el *pipeline*. El *pipeline* es determinista:
  usa una copia guardada de las respuestas de Wikidata, así que al ejecutarlo de nuevo da el mismo
  resultado.
- **El canon no cambia.** Las fichas de `proyectos/el-bestiario/criaturas/` se leen, no se modifican.
- **Piloto ligero**, como en la Parte II: fichas por lección con las filas de código, el Lector A,
  revisión final y "Para el siguiente change". Las tareas del autor van a `manual-tasks.md`.

## Capacidades

### Nuevas capacidades

Ninguna.

### Capacidades modificadas

- `parte-3-datos`: el requisito "Módulo Ingeniería de datos" pasa a nivel de lección. Fija:
  - la lista ordenada de lecciones;
  - los temas nuevos: SQL, y YAML y TOML;
  - las tres lecciones de herramientas, con código abierto y empresariales, el criterio para elegir
    cuáles se explican a fondo y los caminos de *warehouse* columnar;
  - la práctica con dos caminos de orquestación;
  - el catálogo como material común y reproducible;
  - los límites con los Módulos 2 a 6 de la parte y con las Partes II y VII.

## Impacto

- `curso/03-datos/01-ingenieria-de-datos/`: las 16 lecciones y el `README.md` del módulo, con su lista,
  sus términos clave y su sección "Código".
- `codigo/03-datos/01-ingenieria-de-datos/`: el código y las pruebas de las lecciones que lo necesitan,
  en la ruta de cada una. Incluye:
  - el proyecto de dbt de la lección de herramientas de ETL y ELT;
  - los `compose.yaml` de PostgreSQL y de ClickHouse;
  - el *pipeline* del catálogo y la copia guardada de Wikidata;
  - el flujo de Prefect;
  - el DAG de Airflow con su `compose.yaml` propio.
- `codigo/pyproject.toml` y `uv.lock`: PyArrow, DuckDB y Prefect, y dbt con su adaptador de DuckDB en un
  grupo de dependencias opcional. Airflow,
  PostgreSQL y ClickHouse **no** entran en el proyecto del curso: se ejecutan en sus propios
  contenedores, con sus imágenes oficiales. Los clientes de Python de PostgreSQL, ClickHouse y BigQuery
  se deciden al implementar.
- `proyectos/el-bestiario/datos/`: el catálogo generado (Parquet y CSV) y su `README.md`. El
  `README.md` de `proyectos/el-bestiario/` lo enlaza.
- `curso/glosario.md`: los términos nuevos del módulo. "JSON", "Esquema JSON", "API", "HTTP",
  "Dependencia" y "Cola" ya existen y se enlazan.
- `curso/03-datos/README.md`, si cambia su presentación.
- `piloto.md`, en la carpeta de este change, y `manual-tasks.md`, en la raíz, con las tareas del autor.
- La lección 01-04-07 de la Parte I. Su promesa, "lo que harás con código en la Parte III", se refiere
  a pasar las fichas a una tabla, así que pasa a enlazar la práctica del *pipeline* (03-01-14). Solo
  cambia el destino del enlace. Las menciones de la Parte II a la Parte III (02-01-20, 02-05-09 y
  02-05-10) no enlazan este módulo y no cambian.

**Fuera de alcance:**

- Spark, Hadoop y el procesamiento distribuido (Módulo 2). Los registros de partidas para Spark los
  genera el Módulo 2, no este.
- *Streaming* y Kafka (Módulo 3). El módulo menciona que existen en la lección de ETL, y las
  herramientas de *streaming* no entran en las lecciones de herramientas.
- El almacenamiento en la nube y sus servicios gestionados (Módulo 4). Las lecciones de herramientas
  presentan los *warehouses* y los servicios de ETL de las nubes. La única cuenta es la del *sandbox*
  de BigQuery, sin tarjeta, y solo en uno de los dos caminos de la lección 11; la práctica es local.
- Databricks y su versión gratuita: se basan en Spark, así que se proponen para el Módulo 2.
- Los catálogos de metadatos, el linaje formal, los contratos de datos y la retención (Módulo 5). La
  lección de calidad presenta las comprobaciones, no su gobierno.
- Las licencias y la protección de datos (Módulo 6). La lección de extracción y las de herramientas
  explican lo justo sobre licencias de código abierto y de datos, y enlazan el Módulo 6.
- MLOps, *feature stores* y CI/CD de los *pipelines* (Parte VII, Módulo 1).
- Las tareas pendientes de la Parte II, que siguen en su change y en `manual-tasks.md`.
