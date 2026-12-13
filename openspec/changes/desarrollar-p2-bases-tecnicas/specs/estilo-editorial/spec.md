# Spec Delta

## MODIFIED Requirements

### Requirement: Convenciones de código
El código de ejemplo SHALL escribirse en Python, con identificadores en inglés y comentarios y explicaciones en castellano.

#### Scenario: Fragmento de código
- **WHEN** una lección muestra un fragmento de código
- **THEN** las variables y funciones tienen nombres en inglés y los comentarios están en castellano

#### Scenario: Programa completo
- **WHEN** un programa de `codigo/` define funciones
- **THEN** usa anotaciones de tipos en sus parámetros y en lo que devuelven, funciona con la versión de Python que fija el proyecto del curso y no contiene claves ni otros secretos

#### Scenario: Llamada a un LLM
- **WHEN** un programa del curso llama a un LLM
- **THEN** lo hace a través del código común del curso, que elige el proveedor con una variable de entorno, salvo en las lecciones que enseñan precisamente a usar el SDK o la API de un proveedor

#### Scenario: Prueba con el proveedor real
- **WHEN** un programa tiene una prueba que llama a un proveedor de LLM real
- **THEN** esa prueba está marcada para ejecutarse aparte, se omite si no hay una clave en el entorno y la prueba normal del mismo programa usa un proveedor falso

### Requirement: Neutralidad de proveedores
El contenido SHALL presentar varias alternativas de proveedores, modelos y herramientas, sin depender de uno solo, salvo en lecciones de tipo herramienta dedicadas a un producto concreto.

#### Scenario: Ejemplo con un servicio de IA
- **WHEN** una lección conceptual necesita ilustrar el uso de un servicio comercial
- **THEN** menciona al menos dos alternativas o explica el concepto de forma independiente del proveedor

#### Scenario: Práctica de programación con un LLM
- **WHEN** una práctica con código llama a un LLM
- **THEN** funciona sin cambiar el código con cualquiera de los proveedores del código común del curso, entre ellos uno con plan gratuito de API y uno local, y la lección dice cómo cambiar de proveedor
