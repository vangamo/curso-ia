# Spec Delta

## MODIFIED Requirements

### Requirement: Separación entre concepto y herramienta
Las explicaciones de conceptos estables y las de herramientas, productos o versiones concretas SHALL ir en lecciones distintas, de modo que las lecciones de herramienta puedan marcarse como `volatil` y actualizarse sin modificar las conceptuales.

#### Scenario: Concepto con herramienta asociada
- **WHEN** se explica un patrón (por ejemplo, grafos de estado) y una herramienta que lo implementa (por ejemplo, LangGraph)
- **THEN** existen dos lecciones, la conceptual con `volatilidad: estable` y la de herramienta con `volatilidad: volatil`

#### Scenario: Revisión periódica
- **WHEN** se planifica una revisión de actualidad del curso
- **THEN** las lecciones con `volatilidad: volatil` y fecha `revisado` más antigua se priorizan

#### Scenario: Herramienta asentada
- **WHEN** una lección enseña un lenguaje o una herramienta asentada cuyos conceptos y órdenes básicas no cambian en años, como Python, la línea de comandos, Git o las órdenes básicas de Docker
- **THEN** es una lección de concepto con `volatilidad: estable`, y la instalación, las interfaces gráficas, los planes y los productos que la rodean van en una lección de herramienta con `volatilidad: volatil`

### Requirement: Código de prácticas en carpeta paralela
El código de las prácticas SHALL vivir en la carpeta `codigo/`, replicando la ruta de la lección a la que pertenece, y la lección SHALL enlazarlo en lugar de incluir programas largos en el texto.

#### Scenario: Práctica con código
- **WHEN** una lección de tipo `practica` requiere un programa completo
- **THEN** el programa está en `codigo/` bajo la misma ruta de parte, módulo y lección, y la lección muestra solo los fragmentos necesarios y enlaza al resto

#### Scenario: Práctica sin código
- **WHEN** ninguna práctica de un módulo necesita programas ni datos propios
- **THEN** la práctica no usa `codigo/`, y la sección "Código" del `README.md` del módulo dice que el módulo no tiene código en lugar de enlazar una carpeta vacía

#### Scenario: Código común del curso
- **WHEN** varias lecciones de distintas partes usan el mismo código, como la llamada a un proveedor de LLM
- **THEN** ese código está en `codigo/comun/`, con sus pruebas, y las lecciones lo importan en lugar de copiarlo

#### Scenario: Un solo proyecto de Python
- **WHEN** el alumno instala las dependencias del código del curso
- **THEN** lo hace una sola vez con el proyecto de `codigo/`, que declara la versión de Python y las dependencias de todas las prácticas y fija sus versiones en un fichero de bloqueo

#### Scenario: Pruebas junto al programa
- **WHEN** una lección tiene código en `codigo/`
- **THEN** su carpeta incluye pruebas que se ejecutan sin clave de API ni coste, y la ejecución de todas las pruebas del curso desde `codigo/` pasa
