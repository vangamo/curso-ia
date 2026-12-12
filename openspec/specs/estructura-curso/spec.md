# estructura-curso Specification

## Purpose

Define cómo se organiza físicamente el curso: jerarquía de partes, módulos y lecciones, nomenclatura de carpetas y ficheros, metadatos de cada lección, ubicación del código de prácticas y mecanismos de autoevaluación e itinerarios.

## Requirements

### Requirement: Jerarquía de tres niveles
El curso SHALL organizarse en tres niveles: parte, módulo y lección. No SHALL existir un nivel fijo de capítulo; cuando un módulo crezca en exceso, se dividirá en dos módulos.

#### Scenario: Ubicar una lección
- **WHEN** se añade una lección nueva
- **THEN** pertenece exactamente a un módulo, y ese módulo pertenece exactamente a una parte

#### Scenario: Módulo demasiado grande
- **WHEN** un módulo supera de forma clara el tamaño de los demás módulos de su parte
- **THEN** se divide en dos módulos temáticos en lugar de introducir un nivel intermedio

### Requirement: Siete partes de dificultad progresiva
El curso SHALL tener siete partes ordenadas por dificultad creciente: I Usar la IA, II Bases técnicas, III Datos, IV Fundamentos de ML, V IA generativa por dentro, VI Construir aplicaciones y VII Producción y negocio, seguidas de un proyecto final integrador.

#### Scenario: Orden de las partes
- **WHEN** un alumno recorre el curso en orden
- **THEN** encuentra primero la parte sin código y por último la parte de producción y negocio

#### Scenario: Parte I sin requisitos técnicos
- **WHEN** un alumno sin conocimientos de programación empieza el curso
- **THEN** puede completar la Parte I sin escribir código

### Requirement: Módulos temáticos homogéneos
Cada módulo SHALL tratar una única temática coherente, con un objetivo de aprendizaje y un gancho práctico explícitos. El número de módulos por parte y de lecciones por módulo no SHALL estar limitado.

#### Scenario: Definición de un módulo
- **WHEN** se define un módulo en la spec de su parte
- **THEN** el módulo indica su objetivo, sus temas principales y su gancho práctico

### Requirement: Lección de un solo concepto
Cada lección SHALL ser un fichero Markdown independiente que desarrolla un único concepto, con una extensión orientada a entre 5 y 15 minutos de lectura.

#### Scenario: Lección con dos ideas
- **WHEN** una lección necesita desarrollar una segunda idea principal para completarse
- **THEN** se divide en dos lecciones

### Requirement: Nomenclatura de carpetas y ficheros
El contenido SHALL vivir bajo la carpeta `curso/` con la ruta `curso/NN-parte/NN-modulo/NN-leccion.md`, donde `NN` es un número de dos dígitos que fija el orden y el resto es un *slug* en castellano, en minúsculas, sin tildes y separado por guiones. Una lección SHALL usar la extensión `.mdx` en lugar de `.md` solo cuando necesite un componente interactivo.

#### Scenario: Ruta de una lección
- **WHEN** se crea la segunda lección del módulo de agentes de la Parte VI, sobre la planificación del agente
- **THEN** su ruta sigue el patrón `curso/06-construir-aplicaciones/10-agentes/02-planificacion-del-agente.md`

#### Scenario: Índice de parte y de módulo
- **WHEN** existe una carpeta de parte o de módulo
- **THEN** contiene un fichero `README.md` que la presenta y enumera su contenido en orden

#### Scenario: Lección con componente interactivo
- **WHEN** una lección necesita un componente interactivo que Markdown no puede expresar
- **THEN** usa la extensión `.mdx` y mantiene la misma ruta, número y *slug* que tendría como `.md`

### Requirement: Identificador estable de lección
Cada lección SHALL tener un identificador con formato `PP-MM-LL` (parte, módulo y lección), que se usa para referenciar prerrequisitos y enlaces entre lecciones. Los prerrequisitos de una lección SHALL ser las lecciones que explican los conceptos que hay que conocer antes de leerla, y no las que simplemente la preceden en el orden de lectura.

#### Scenario: Referenciar un prerrequisito
- **WHEN** una lección depende de otra
- **THEN** la referencia mediante su identificador `PP-MM-LL` en los metadatos

#### Scenario: Concepto necesario explicado en otra lección
- **WHEN** una lección usa un concepto que se explica en otra lección y no lo vuelve a explicar
- **THEN** incluye esa otra lección en su campo `prerrequisitos`

#### Scenario: Lección anterior sin dependencia conceptual
- **WHEN** otra lección solo precede a la lección en el orden de lectura y su concepto no hace falta para entenderla
- **THEN** no se incluye en el campo `prerrequisitos`

#### Scenario: Concepto glosado de pasada
- **WHEN** una lección usa un concepto que se explica en otra lección y lo vuelve a explicar en una o dos frases que bastan para seguirla
- **THEN** no incluye esa otra lección en `prerrequisitos`, salvo que necesite el concepto a fondo, por ejemplo para comparar o calcular con él

### Requirement: Metadatos de lección
Cada lección SHALL empezar con un *frontmatter* YAML que incluya `id`, `titulo`, `parte`, `modulo`, `nivel` (basico, intermedio o avanzado), `tipo` (teoria, practica, herramienta o caso), `esencial`, `prerrequisitos`, `volatilidad` (estable o volatil) y `revisado` (año y mes).

#### Scenario: Lección sin metadatos completos
- **WHEN** una lección carece de alguno de los campos obligatorios del *frontmatter*
- **THEN** la lección no se considera terminada

#### Scenario: Esencialidad pendiente
- **WHEN** todavía no se ha decidido si una lección es esencial
- **THEN** el campo `esencial` existe con valor `pendiente` hasta la revisión final del curso

### Requirement: Separación entre concepto y herramienta
Las explicaciones de conceptos estables y las de herramientas, productos o versiones concretas SHALL ir en lecciones distintas, de modo que las lecciones de herramienta puedan marcarse como `volatil` y actualizarse sin modificar las conceptuales.

#### Scenario: Concepto con herramienta asociada
- **WHEN** se explica un patrón (por ejemplo, grafos de estado) y una herramienta que lo implementa (por ejemplo, LangGraph)
- **THEN** existen dos lecciones, la conceptual con `volatilidad: estable` y la de herramienta con `volatilidad: volatil`

#### Scenario: Revisión periódica
- **WHEN** se planifica una revisión de actualidad del curso
- **THEN** las lecciones con `volatilidad: volatil` y fecha `revisado` más antigua se priorizan

### Requirement: Código de prácticas en carpeta paralela
El código de las prácticas SHALL vivir en la carpeta `codigo/`, replicando la ruta de la lección a la que pertenece, y la lección SHALL enlazarlo en lugar de incluir programas largos en el texto.

#### Scenario: Práctica con código
- **WHEN** una lección de tipo `practica` requiere un programa completo
- **THEN** el programa está en `codigo/` bajo la misma ruta de parte, módulo y lección, y la lección muestra solo los fragmentos necesarios y enlaza al resto

### Requirement: Autoevaluación por módulo
Cada módulo SHALL cerrar con una lección de repaso que contenga preguntas de autoevaluación y sus soluciones al final del fichero.

#### Scenario: Cierre de módulo
- **WHEN** un alumno termina la última lección de contenido de un módulo
- **THEN** la siguiente lección es la de repaso del módulo, con preguntas y soluciones

### Requirement: Itinerarios derivados de metadatos
Los itinerarios de aprendizaje SHALL poder obtenerse filtrando las lecciones por sus metadatos, sin duplicar ni reescribir contenido.

#### Scenario: Itinerario esencial
- **WHEN** se quiere construir una ruta rápida del curso
- **THEN** se obtiene seleccionando las lecciones con `esencial: true` respetando sus prerrequisitos

#### Scenario: Itinerario sin programación
- **WHEN** se quiere ofrecer una ruta para perfiles no técnicos
- **THEN** se obtiene a partir de la Parte I y de las lecciones de nivel `basico` que no tengan prerrequisitos de programación

### Requirement: Materiales de los proyectos conductores
Los materiales comunes de cada proyecto conductor SHALL vivir en la carpeta `proyectos/<slug-del-proyecto>/`, con un `README.md` que los presenta. Esos materiales SHALL crecer con los changes que los necesiten, y las lecciones SHALL enlazarlos en lugar de copiar su contenido.

#### Scenario: Canon de El Bestiario
- **WHEN** una lección usa el mundo canónico de *El Bestiario*
- **THEN** enlaza el material de `proyectos/el-bestiario/` y no reproduce el canon en el texto de la lección

#### Scenario: Material de una sola práctica
- **WHEN** un material solo lo usa una práctica concreta
- **THEN** está en `codigo/`, bajo la ruta de la lección a la que pertenece, y no en `proyectos/`

#### Scenario: Ampliación del canon por un change
- **WHEN** un change de contenido necesita material nuevo del proyecto conductor que usarán otras lecciones
- **THEN** lo añade en la carpeta del proyecto dentro de `proyectos/` y actualiza su `README.md`

### Requirement: Imágenes y diagramas
Las imágenes de las lecciones SHALL guardarse en una carpeta `img/` dentro de la carpeta del módulo, SHALL llevar texto alternativo y SHALL ser editables: los diagramas de estructura y flujo, como Mermaid dentro de la lección, y las ilustraciones conceptuales, como un fichero fuente `.excalidraw` guardado en el control de versiones junto a la imagen `.svg` que se exporta de él. Cuando una tabla, una lista o un texto marcado basten, no SHALL usarse una imagen.

#### Scenario: Ilustración conceptual
- **WHEN** una lección necesita una ilustración conceptual, como una metáfora espacial
- **THEN** guarda la fuente en `img/LL-slug.excalidraw` y enlaza la imagen `img/LL-slug.svg`, exportada de esa fuente sin la escena incluida y con fondo transparente, donde `LL` es el número de la lección

#### Scenario: Cambio en una ilustración conceptual
- **WHEN** se modifica una ilustración conceptual
- **THEN** se edita el fichero `.excalidraw` y se vuelve a exportar el `.svg`, de forma que los dos coinciden

#### Scenario: Diagrama de estructura o flujo
- **WHEN** una lección necesita un diagrama de cajas, flechas o pasos
- **THEN** el diagrama se escribe en Mermaid dentro de la propia lección

#### Scenario: Recurso resoluble con Markdown
- **WHEN** una línea temporal, una comparación o un ejemplo troceado se pueden mostrar con una tabla, una lista o texto marcado
- **THEN** la lección no usa una imagen

#### Scenario: Texto alternativo
- **WHEN** una lección incluye una imagen
- **THEN** la imagen lleva un texto alternativo que describe lo que muestra y la idea que transmite
