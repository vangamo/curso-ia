# Spec Delta

## MODIFIED Requirements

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

#### Scenario: Interfaz de un producto
- **WHEN** una lección necesita mostrar dónde está una función en la interfaz de un producto
- **THEN** no usa una captura de pantalla, sino un esquema de la interfaz dibujado con Excalidraw, con el mismo formato de ficheros que una ilustración conceptual

#### Scenario: Esquema de pantalla en una lección
- **WHEN** una lección incluye un esquema de pantalla
- **THEN** la lección es de tipo `herramienta` y `volatilidad: volatil`, y bajo el esquema indica el producto y el mes y año de la interfaz en que se basa, que no es posterior a la fecha `revisado` de la lección

### Requirement: Código de prácticas en carpeta paralela
El código de las prácticas SHALL vivir en la carpeta `codigo/`, replicando la ruta de la lección a la que pertenece, y la lección SHALL enlazarlo en lugar de incluir programas largos en el texto.

#### Scenario: Práctica con código
- **WHEN** una lección de tipo `practica` requiere un programa completo
- **THEN** el programa está en `codigo/` bajo la misma ruta de parte, módulo y lección, y la lección muestra solo los fragmentos necesarios y enlaza al resto

#### Scenario: Práctica sin código
- **WHEN** ninguna práctica de un módulo necesita programas ni datos propios
- **THEN** la práctica no usa `codigo/`, y la sección "Código" del `README.md` del módulo dice que el módulo no tiene código en lugar de enlazar una carpeta vacía
