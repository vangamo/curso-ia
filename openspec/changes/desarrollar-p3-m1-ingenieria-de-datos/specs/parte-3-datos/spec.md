# Spec Delta

## MODIFIED Requirements

### Requirement: Módulo Ingeniería de datos
El módulo SHALL cubrir formatos de datos (CSV, JSON, Parquet y otros columnares, y YAML y TOML como formatos de configuración), consultas SQL, extracción de datos de fuentes abiertas, ETL y ELT, calidad del dato, data lake, data warehouse y lakehouse, y orquestación de pipelines. SHALL presentar las herramientas de ETL y ELT, de data warehouse y de orquestación que se usan en el sector, distinguiendo las de código abierto de las empresariales.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** diseña un pipeline de datos y elige el almacenamiento y las herramientas adecuados

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** tiene un pipeline orquestado que construye el catálogo de criaturas de *El Bestiario* a partir de fuentes abiertas

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Los datos de un sistema de IA", 02 "Formatos de texto: CSV, JSON, YAML y TOML", 03 "Formatos columnares: Parquet", 04 "SQL para consultar datos", 05 "Extraer datos de fuentes abiertas", 06 "ETL y ELT", 07 "Las herramientas de ETL y ELT hoy" (`herramienta`), 08 "Calidad del dato", 09 "Data lake, data warehouse y lakehouse", 10 "Los data warehouses hoy" (`herramienta`), 11 "Un warehouse columnar: ClickHouse o BigQuery" (`herramienta`), 12 "Pipelines y orquestación", 13 "Los orquestadores de hoy" (`herramienta`), 14 "Construye el pipeline del catálogo" (`practica`), 15 "Orquesta tu pipeline: Prefect o Airflow" (`practica`) y 16 "Repaso"

#### Scenario: Formatos de configuración
- **WHEN** el alumno llega a "Formatos de texto: CSV, JSON, YAML y TOML"
- **THEN** encuentra qué son YAML y TOML, que se usan sobre todo para ficheros de configuración, y los reconoce en ficheros que ya ha usado en el curso, sin que la lección los trate como formatos para guardar datos tabulares

#### Scenario: Concepto y herramienta
- **WHEN** el módulo necesita productos concretos de ETL y ELT, de data warehouse o de orquestación, con sus versiones, licencias, planes o precios
- **THEN** los da en "Las herramientas de ETL y ELT hoy", "Los data warehouses hoy", "Un warehouse columnar: ClickHouse o BigQuery" o "Los orquestadores de hoy", con `volatilidad: volatil`, y las lecciones de concepto explican la idea sin depender de un producto y enlazan esas lecciones

#### Scenario: Panorama de herramientas
- **WHEN** el alumno lee una de las tres lecciones de herramientas del módulo
- **THEN** encuentra:
  - los tipos de herramienta de esa familia y cómo se construye un proceso con cada tipo;
  - varias herramientas de código abierto y varias empresariales, con su licencia y su forma de pago;
  - cómo se instala o se contrata cada una y cómo se usa;
  - la fecha en que se comprobaron los datos, en fuentes oficiales.

#### Scenario: Código abierto en local
- **WHEN** una lección de herramientas presenta las herramientas de código abierto
- **THEN** el alumno instala, configura y usa en su equipo al menos una, con los datos de *El Bestiario*, siguiendo solo el texto, o la lección enlaza la práctica del módulo donde lo hace

#### Scenario: Criterio de elección de las herramientas
- **WHEN** una lección de herramientas elige qué herramienta de código abierto explica a fondo
- **THEN** elige la más pedida en las ofertas de empleo entre las que funcionan en un portátil de 8 GB de RAM, y la ficha de la lección anota las fuentes de demanda consultadas y su fecha

#### Scenario: Herramienta empresarial gratuita
- **WHEN** una herramienta empresarial muy pedida de la familia se puede usar gratis y sin dar una tarjeta
- **THEN** el módulo la ofrece guiada, junto a una alternativa local de código abierto que el alumno puede elegir en su lugar, y dice qué cuenta hay que crear, qué límites tiene el uso gratuito y cómo borrar lo creado

#### Scenario: Caminos de data warehouse
- **WHEN** el alumno hace "Los data warehouses hoy" y "Un warehouse columnar: ClickHouse o BigQuery"
- **THEN** instala, configura y usa PostgreSQL con el catálogo de *El Bestiario*, y después elige uno de dos caminos, cada uno guiado de principio a fin, que cargan el mismo catálogo y responden a las mismas consultas: ClickHouse en su equipo con Docker, o el *sandbox* de BigQuery en la nube, sin tarjeta; la lección dice qué necesita cada camino, recomienda ClickHouse a quien no quiera crear una cuenta, y compara el resultado con PostgreSQL

#### Scenario: Código abierto y licencias
- **WHEN** una herramienta se presenta como de código abierto
- **THEN** la lección dice su licencia, distingue el código abierto de las licencias que permiten ver el código pero restringen su uso, y enlaza el Módulo 6 para las licencias en general

#### Scenario: SQL sin servidor
- **WHEN** el alumno llega a "SQL para consultar datos"
- **THEN** consulta las fichas de *El Bestiario* con SQL desde Python, sin instalar ni administrar un servidor de base de datos, y la lección nombra al menos una alternativa al motor que usa

#### Scenario: Fuente abierta y reproducible
- **WHEN** el pipeline de la práctica completa el canon con datos externos
- **THEN** los toma de una fuente con licencia abierta, identifica cada criatura en ella con un identificador fijo, guarda una copia de las respuestas para que el resultado no dependa de la red ni de cambios en la fuente, y la lección explica cómo actualizar esa copia

#### Scenario: Pipeline comprobable
- **WHEN** el alumno hace "Construye el pipeline del catálogo"
- **THEN** escribe un pipeline con pasos separados de extracción, transformación, validación y carga, que escribe el catálogo en un formato columnar y en una base de datos SQL, informa de los problemas de calidad que encuentra, y tiene pruebas que se ejecutan sin red

#### Scenario: Dos caminos de orquestación
- **WHEN** el alumno hace "Orquesta tu pipeline: Prefect o Airflow"
- **THEN** elige uno de los dos caminos, cada uno guiado de principio a fin, que ejecutan los mismos pasos del pipeline sin reescribirlos, y la lección dice qué necesita cada camino en su equipo y cuál conviene a quien no use Docker

#### Scenario: Catálogo como material común
- **WHEN** termina la práctica del módulo
- **THEN** el catálogo de criaturas está en la carpeta del proyecto de *El Bestiario* dentro de `proyectos/`, con un `README.md` que describe sus columnas, sus fuentes y sus licencias, y ejecutar de nuevo el pipeline da el mismo catálogo

#### Scenario: Canon intacto
- **WHEN** el pipeline lee las fichas de *El Bestiario*
- **THEN** no modifica ninguna ficha del canon

#### Scenario: Límites con el resto de la Parte III y la Parte VII
- **WHEN** una lección del módulo toca el procesamiento distribuido, el *streaming*, las cuentas y servicios de la nube, el linaje, los contratos de datos, las licencias, la protección de datos o la operación de pipelines en producción
- **THEN** da la idea general y enlaza el módulo que lo desarrolla: los Módulos 2 a 6 de esta parte o la Parte VII, Módulo 1
