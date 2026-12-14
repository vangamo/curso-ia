# Spec Delta

## MODIFIED Requirements

### Requirement: Módulo Big Data con Hadoop y Spark
El módulo SHALL cubrir el problema del Big Data, Hadoop como contexto (HDFS, MapReduce y por qué existió), la arquitectura de Spark, PySpark con DataFrames y Spark SQL, las particiones y el *shuffle*, el procesamiento distribuido de corpus de texto y el criterio para no usar Spark cuando bastan herramientas de un solo nodo. SHALL presentar los motores y las plataformas de Big Data que se usan en el sector, distinguiendo los de código abierto de los servicios gestionados.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe cuándo un volumen de datos justifica procesamiento distribuido y cómo hacerlo con Spark

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** procesa con PySpark un gran volumen de registros de partidas de *El Bestiario*

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "El problema del Big Data", 02 "Procesamiento distribuido", 03 "Hadoop: HDFS, MapReduce y por qué existió", 04 "La arquitectura de Spark", 05 "Spark en tu equipo" (`herramienta`), 06 "DataFrames con PySpark", 07 "Spark SQL", 08 "Particiones, shuffle y rendimiento", 09 "Procesa un corpus de texto con Spark" (`practica`), 10 "Las plataformas de Big Data hoy" (`herramienta`), 11 "Cuándo no usar Spark", 12 "Procesa los registros de partidas: Spark o Databricks" (`practica`) y 13 "Repaso"

#### Scenario: Hadoop como contexto
- **WHEN** el alumno llega a "Hadoop: HDFS, MapReduce y por qué existió"
- **THEN** entiende qué problema resolvían HDFS, MapReduce y YARN, qué queda de ellos hoy y qué los sustituyó, y ejecuta un MapReduce escrito en Python sobre el corpus, sin instalar Hadoop

#### Scenario: Spark sin instalar Java
- **WHEN** el alumno sigue "Spark en tu equipo"
- **THEN** ejecuta PySpark en un contenedor con la versión fijada, igual en Windows, macOS y Linux, sin instalar Java en su equipo; la lección dice cuánta memoria y disco necesita, explica cómo instalar Spark en local sin guiarlo paso a paso, y muestra la interfaz web de Spark

#### Scenario: Reparto del trabajo visible
- **WHEN** una lección explica cómo Spark reparte el trabajo en particiones, tareas y ejecutores
- **THEN** el alumno lo ve en la interfaz web de Spark con una ejecución real en su equipo, y puede levantar de forma opcional un clúster pequeño de varios procesos en el mismo equipo

#### Scenario: Concepto y herramienta
- **WHEN** el módulo necesita productos concretos de Big Data, con sus versiones, licencias, planes o precios
- **THEN** los da en "Spark en tu equipo" o en "Las plataformas de Big Data hoy", con `volatilidad: volatil`, y las lecciones de concepto explican la idea sin depender de un producto y enlazan esas lecciones

#### Scenario: Panorama de plataformas
- **WHEN** el alumno lee "Las plataformas de Big Data hoy"
- **THEN** encuentra:
  - los tipos de motor y de plataforma, y para qué sirve cada uno;
  - varios motores de código abierto y varios servicios gestionados, con su licencia y su forma de pago;
  - cómo se instala o se contrata cada uno y cómo se usa;
  - la fecha en que se comprobaron los datos, en fuentes oficiales.

#### Scenario: Criterio de elección de las herramientas
- **WHEN** una lección de herramientas del módulo elige qué herramienta de código abierto explica a fondo
- **THEN** elige la más pedida en las ofertas de empleo entre las que funcionan en un portátil de 8 GB de RAM, y la ficha de la lección anota las fuentes de demanda consultadas y su fecha

#### Scenario: Herramienta empresarial gratuita
- **WHEN** una plataforma empresarial muy pedida se puede usar gratis y sin dar una tarjeta
- **THEN** el módulo la ofrece guiada, junto a una alternativa local de código abierto que el alumno puede elegir en su lugar, y dice qué cuenta hay que crear, qué límites y condiciones de uso tiene el uso gratuito y cómo borrar lo creado

#### Scenario: Cuándo no usar Spark
- **WHEN** el alumno llega a "Cuándo no usar Spark"
- **THEN** compara en su equipo Spark con una herramienta de un solo nodo sobre los mismos registros de partidas, con una medida real de tiempo y memoria, y se lleva reglas para decidir según el volumen, el tipo de trabajo y la infraestructura

#### Scenario: Corpus de dominio público
- **WHEN** el módulo procesa un corpus de texto
- **THEN** usa textos mitológicos de las tradiciones del canon de *El Bestiario*, en ediciones o traducciones de dominio público, guardados en la carpeta del proyecto de *El Bestiario* dentro de `proyectos/`, con un `README.md` que dice de cada texto su fuente, su traductor si lo tiene, su licencia y cómo se descargó

#### Scenario: Registros de partidas reproducibles
- **WHEN** el alumno genera los registros de partidas
- **THEN** obtiene, con la misma semilla y el mismo tamaño, los mismos registros en cualquier equipo; el tamaño se puede elegir, el tamaño por defecto se procesa en un portátil de 8 GB, y los registros incluyen tendencia, estacionalidad, grupos de jugadores con preferencias y resultados de combate

#### Scenario: Registros sin datos personales
- **WHEN** los registros de partidas identifican a jugadores o grupos
- **THEN** son identificadores sintéticos que no corresponden a ninguna persona real

#### Scenario: Dos caminos de práctica
- **WHEN** el alumno hace "Procesa los registros de partidas: Spark o Databricks"
- **THEN** elige uno de dos caminos, cada uno guiado de principio a fin, que ejecutan las mismas funciones de PySpark: Spark en su equipo con Docker, o Databricks Free Edition en la nube, sin tarjeta; la lección dice qué necesita cada camino y recomienda el local a quien no quiera crear una cuenta

#### Scenario: Resultados comprobables
- **WHEN** termina la práctica del módulo, por cualquiera de los dos caminos
- **THEN** el alumno comprueba que sus tablas coinciden con las de referencia, y la carpeta de datos de *El Bestiario* contiene la actividad diaria de partidas y el historial de cada grupo con cada criatura, descritas en su `README.md`, que ejecutar de nuevo la práctica deja iguales

#### Scenario: Límites con el resto de la Parte III y las Partes IV y VII
- **WHEN** una lección del módulo toca el *streaming*, el almacenamiento y las cuentas de la nube, el gobierno del dato, las licencias, el aprendizaje automático distribuido o la operación de trabajos en producción
- **THEN** da la idea general y enlaza el módulo que lo desarrolla: los Módulos 3 a 6 de esta parte, la Parte IV o la Parte VII, Módulo 1
