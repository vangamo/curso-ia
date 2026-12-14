# Módulo 1. Ingeniería de datos

[Parte III. Datos](../README.md)

## Qué vas a conseguir

Al terminar este módulo, diseñas un pipeline de datos y eliges el almacenamiento y las herramientas adecuados.

## Temas

En este módulo verás formatos de datos (CSV, JSON, Parquet y otros columnares, y YAML y TOML como formatos de configuración), consultas SQL, extracción de datos de fuentes abiertas, ETL y ELT, calidad del dato, data lake, data warehouse y lakehouse, y orquestación de pipelines. Conocerás las herramientas de ETL y ELT, de data warehouse y de orquestación que se usan en el sector, de código abierto y empresariales, y probarás en tu equipo dbt, PostgreSQL, ClickHouse o BigQuery, y Prefect o Airflow.

## Términos clave

Estos son algunos de los términos más importantes del módulo. Los tienes todos en el
[glosario](../../glosario.md).

- [*Pipeline* de datos](../../glosario.md#p), [ETL](../../glosario.md#e) y [ELT](../../glosario.md#e)
- [CSV](../../glosario.md#c), [JSON Lines](../../glosario.md#j), [YAML](../../glosario.md#y) y [TOML](../../glosario.md#t)
- [Parquet](../../glosario.md#p), [formato columnar](../../glosario.md#f) y [esquema de datos](../../glosario.md#e)
- [SQL](../../glosario.md#s) y [base de datos](../../glosario.md#b)
- [Calidad del dato](../../glosario.md#c)
- [*Data lake*](../../glosario.md#d), [*data warehouse*](../../glosario.md#d) y [*lakehouse*](../../glosario.md#l)
- [Código abierto](../../glosario.md#c) y [servicio gestionado](../../glosario.md#s)
- [Orquestador de *pipelines*](../../glosario.md#o), [DAG](../../glosario.md#d) e [idempotencia](../../glosario.md#i)

## Práctica

Al completar la práctica del módulo, tienes un pipeline orquestado que construye el catálogo de criaturas de *El Bestiario* a partir de fuentes abiertas. En la lección 14 escribes el *pipeline* en Python: lee las fichas del canon y una copia de Wikidata, las une, comprueba la calidad y escribe el catálogo en Parquet, CSV y DuckDB, en [`proyectos/el-bestiario/datos/`](../../../proyectos/el-bestiario/datos/README.md). En la lección 15 lo orquestas, eligiendo entre Prefect, en tu equipo, y Airflow, con Docker.

## Lecciones

### Los datos y sus formatos

1. [Los datos de un sistema de IA](01-los-datos-de-un-sistema-de-ia.md)
2. [Formatos de texto: CSV, JSON, YAML y TOML](02-formatos-de-texto-csv-json-yaml-y-toml.md)
3. [Formatos columnares: Parquet](03-formatos-columnares-parquet.md)
4. [SQL para consultar datos](04-sql-para-consultar-datos.md)

### Mover y limpiar datos

5. [Extraer datos de fuentes abiertas](05-extraer-datos-de-fuentes-abiertas.md)
6. [ETL y ELT](06-etl-y-elt.md)
7. [Las herramientas de ETL y ELT hoy](07-las-herramientas-de-etl-y-elt-hoy.md)
8. [Calidad del dato](08-calidad-del-dato.md)

### Dónde se guardan

9. [Data lake, data warehouse y lakehouse](09-data-lake-data-warehouse-y-lakehouse.md)
10. [Los data warehouses hoy](10-los-data-warehouses-hoy.md)
11. [Un warehouse columnar: ClickHouse o BigQuery](11-un-warehouse-columnar-clickhouse-o-bigquery.md)

### Pipelines, práctica y repaso

12. [Pipelines y orquestación](12-pipelines-y-orquestacion.md)
13. [Los orquestadores de hoy](13-los-orquestadores-de-hoy.md)
14. [Construye el pipeline del catálogo](14-construye-el-pipeline-del-catalogo.md)
15. [Orquesta tu pipeline: Prefect o Airflow](15-orquesta-tu-pipeline-prefect-o-airflow.md)
16. [Repaso](16-repaso.md)

## Después de este módulo

Este módulo da las bases y menciona otros temas sin desarrollarlos. El procesamiento distribuido de grandes volúmenes se ve en el [Módulo 2, Big Data con Hadoop y Spark](../02-big-data-hadoop-y-spark/README.md); el procesamiento de datos según llegan, en el [Módulo 3, *Streaming* con Kafka](../03-streaming-con-kafka/README.md); las cuentas y los servicios de la nube, en el [Módulo 4, Cloud para IA](../04-cloud-para-ia/README.md); el linaje y los contratos de datos, en el [Módulo 5, Gobierno del dato](../05-gobierno-del-dato/README.md); las licencias y la protección de datos, en el [Módulo 6, Privacidad, legislación y propiedad intelectual](../06-privacidad-legislacion-y-propiedad-intelectual/README.md); y la operación de *pipelines* en producción, en la Parte VII, en [MLOps y LLMOps](../../07-produccion-negocio/01-mlops-y-llmops/README.md).

## Código

El código del módulo está en [`codigo/03-datos/01-ingenieria-de-datos/`](../../../codigo/03-datos/01-ingenieria-de-datos/):

- [`02-formatos-de-texto-csv-json-yaml-y-toml/`](../../../codigo/03-datos/01-ingenieria-de-datos/02-formatos-de-texto-csv-json-yaml-y-toml/): YAML, TOML, CSV y JSON Lines leídos desde Python.
- [`03-formatos-columnares-parquet/`](../../../codigo/03-datos/01-ingenieria-de-datos/03-formatos-columnares-parquet/): un millón de avistamientos en CSV y en Parquet, con su tamaño y su tiempo de lectura.
- [`04-sql-para-consultar-datos/`](../../../codigo/03-datos/01-ingenieria-de-datos/04-sql-para-consultar-datos/): consultas SQL sobre las fichas con DuckDB.
- [`07-las-herramientas-de-etl-y-elt-hoy/`](../../../codigo/03-datos/01-ingenieria-de-datos/07-las-herramientas-de-etl-y-elt-hoy/): un proyecto de dbt con DuckDB. Necesita el grupo opcional `dbt`.
- [`10-los-data-warehouses-hoy/`](../../../codigo/03-datos/01-ingenieria-de-datos/10-los-data-warehouses-hoy/): PostgreSQL en Docker y el programa que carga y consulta el catálogo.
- [`11-un-warehouse-columnar-clickhouse-o-bigquery/`](../../../codigo/03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/): ClickHouse en Docker, la medida frente a PostgreSQL y el programa para el *sandbox* de BigQuery, que necesita el grupo opcional `bigquery`.
- [`14-construye-el-pipeline-del-catalogo/`](../../../codigo/03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/): el *pipeline* del catálogo, con la copia de Wikidata. Sus pruebas no usan la red.
- [`15-orquesta-tu-pipeline-prefect-o-airflow/`](../../../codigo/03-datos/01-ingenieria-de-datos/15-orquesta-tu-pipeline-prefect-o-airflow/): el flujo de Prefect y, en `airflow/`, el DAG con su `Dockerfile` y su `compose.yaml`.

Las pruebas que necesitan PostgreSQL o ClickHouse en marcha están marcadas como `servicio` y se ejecutan aparte. Cómo ejecutar los programas y las pruebas está en el [`README.md` de `codigo/`](../../../codigo/README.md).

---

Siguiente: [Módulo 2. Big Data con Hadoop y Spark](../02-big-data-hadoop-y-spark/README.md)
