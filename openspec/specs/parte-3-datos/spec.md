# parte-3-datos Specification

## Purpose

Define los módulos y contenidos aproximados de la Parte III, que enseña a obtener, procesar, almacenar y gobernar los datos de los que dependen los sistemas de IA, incluidos Big Data, *streaming*, cloud y el marco legal.

## Requirements

### Requirement: Datos al servicio de la IA
Cada módulo de la Parte III SHALL conectar su contenido con un uso posterior en sistemas de IA, y sus prácticas SHALL construir y alimentar los datos de *El Bestiario*.

#### Scenario: Datos reutilizados
- **WHEN** el alumno termina la Parte III
- **THEN** dispone de un conjunto de datos de *El Bestiario* limpio, documentado y apto para las prácticas de ML de la Parte IV

### Requirement: Módulo Ingeniería de datos
El módulo SHALL cubrir formatos de datos (CSV, JSON, Parquet y otros columnares), ETL y ELT, calidad del dato, data lake, data warehouse y lakehouse, y orquestación de pipelines con varias herramientas.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** diseña un pipeline de datos y elige el almacenamiento adecuado

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** tiene un pipeline orquestado que construye el catálogo de criaturas de *El Bestiario* a partir de fuentes abiertas

### Requirement: Módulo Big Data con Hadoop y Spark
El módulo SHALL cubrir el problema del Big Data, Hadoop como contexto (HDFS, MapReduce y por qué existió), la arquitectura de Spark, PySpark con DataFrames y Spark SQL, el procesamiento distribuido de corpus de texto y el criterio para no usar Spark cuando bastan herramientas de un solo nodo.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe cuándo un volumen de datos justifica procesamiento distribuido y cómo hacerlo con Spark

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** procesa con PySpark un gran volumen de registros de partidas de *El Bestiario*

### Requirement: Módulo Streaming con Kafka
El módulo SHALL cubrir el procesamiento batch frente a *streaming*, Kafka (*topics*, productores, consumidores, particiones) y casos de uso de *streaming* en sistemas de IA.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe cuándo un sistema de IA necesita datos en tiempo real

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** produce y consume un flujo de eventos de combate de *El Bestiario* en tiempo real

### Requirement: Módulo Cloud para IA
El módulo SHALL cubrir IaaS, PaaS y SaaS, cómputo bajo demanda e instancias GPU, almacenamiento de objetos, redes y seguridad básica, IAM, control de costes, servicios gestionados de IA y una comparativa entre los principales proveedores.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe desplegar recursos de IA en cloud con permisos mínimos y costes controlados

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha llevado los datos de *El Bestiario* a almacenamiento cloud con una alerta de presupuesto configurada

### Requirement: Módulo Gobierno del dato
El módulo SHALL cubrir metadatos y catálogos de datos, linaje y trazabilidad, calidad y contratos de datos, ciclo de vida y retención, y roles de gobierno (*data owner*, *data steward*).

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** puede documentar el origen, la calidad y la responsabilidad de un conjunto de datos

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha redactado la ficha y el linaje del conjunto de datos de *El Bestiario*

### Requirement: Módulo Privacidad, legislación y propiedad intelectual
El módulo SHALL cubrir el RGPD aplicado a IA, datos personales, detección de PII, anonimización y seudonimización, una introducción al Reglamento Europeo de IA, propiedad intelectual y licencias de datos y modelos, seguridad de la información y una introducción a la ética y los sesgos algorítmicos.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** identifica los riesgos legales y éticos de un conjunto de datos antes de usarlo

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha analizado las licencias de las fuentes del curso y explica por qué se eligieron materiales con licencia abierta en lugar de obras protegidas
