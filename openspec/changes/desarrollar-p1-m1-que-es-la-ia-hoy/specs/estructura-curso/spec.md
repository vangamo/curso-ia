# Spec Delta

## ADDED Requirements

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

## MODIFIED Requirements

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
