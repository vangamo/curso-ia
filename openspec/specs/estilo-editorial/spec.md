# estilo-editorial Specification

## Purpose

Define cómo se escribe el curso: tono, idioma, terminología, tratamiento de las matemáticas y del código, plantilla común de lección, uso de ejemplos y los proyectos conductores que dan continuidad a las prácticas.

## Requirements

### Requirement: Tratamiento y variante lingüística
Todo el contenido SHALL escribirse en castellano de España y tratar al alumno de tú, con un tono cercano y directo.

#### Scenario: Dirigirse al alumno
- **WHEN** una lección da una instrucción o plantea una pregunta al alumno
- **THEN** usa la segunda persona del singular ("prueba", "fíjate", "¿qué pasaría si...?")

### Requirement: Registro divulgativo-técnico
El contenido SHALL ser riguroso sin ser académico y SHALL explicar el porqué de cada concepto antes del cómo.

#### Scenario: Presentar una técnica
- **WHEN** una lección introduce una técnica nueva
- **THEN** primero explica qué problema resuelve y después cómo funciona

### Requirement: Terminología de la industria
Cuando el término inglés sea el habitual en la industria (por ejemplo *prompt*, *embedding*, RAG o *fine-tuning*), SHALL mantenerse en inglés, en cursiva la primera vez que aparece en cada lección y acompañado de su explicación. No SHALL forzarse traducciones que el sector no usa.

#### Scenario: Primer uso de un término inglés
- **WHEN** una lección usa por primera vez un término técnico en inglés
- **THEN** lo escribe en cursiva y lo explica en castellano en la misma frase o la siguiente

#### Scenario: Término con traducción asentada
- **WHEN** existe una traducción al castellano de uso común (por ejemplo, "aprendizaje por refuerzo")
- **THEN** se usa la traducción, con el término inglés entre paréntesis la primera vez

### Requirement: Glosario común
El curso SHALL mantener un glosario único con los términos técnicos usados en las lecciones, y cada término SHALL definirse de forma coherente en todo el curso.

#### Scenario: Término nuevo
- **WHEN** una lección introduce un término técnico que no figura en el glosario
- **THEN** el término se añade al glosario con su definición

### Requirement: Intuición antes que fórmula
Las matemáticas SHALL presentarse primero de forma intuitiva y después, cuando aporten, con su fórmula, que siempre SHALL ir explicada en palabras.

#### Scenario: Lección con fórmula
- **WHEN** una lección incluye una fórmula
- **THEN** la fórmula va precedida de una explicación intuitiva y seguida de una lectura en palabras de cada término

### Requirement: Convenciones de código
El código de ejemplo SHALL escribirse en Python, con identificadores en inglés y comentarios y explicaciones en castellano.

#### Scenario: Fragmento de código
- **WHEN** una lección muestra un fragmento de código
- **THEN** las variables y funciones tienen nombres en inglés y los comentarios están en castellano

### Requirement: Neutralidad de proveedores
El contenido SHALL presentar varias alternativas de proveedores, modelos y herramientas, sin depender de uno solo, salvo en lecciones de tipo herramienta dedicadas a un producto concreto.

#### Scenario: Ejemplo con un servicio de IA
- **WHEN** una lección conceptual necesita ilustrar el uso de un servicio comercial
- **THEN** menciona al menos dos alternativas o explica el concepto de forma independiente del proveedor

### Requirement: Criterio de decisión
Cada técnica, arquitectura o herramienta SHALL acompañarse de criterios explícitos sobre cuándo usarla y cuándo no.

#### Scenario: Comparar alternativas
- **WHEN** una lección presenta una técnica que compite con otras (por ejemplo, *prompting*, RAG o *fine-tuning*)
- **THEN** incluye una sección "Cuándo sí / cuándo no" que razona la elección

### Requirement: Plantilla de lección
Cada lección SHALL seguir la plantilla común: título, qué vas a aprender, la idea clave, explicación, ejemplos, pruébalo, cuándo sí / cuándo no, resumen y enlace a la siguiente lección. "Pruébalo" y "Cuándo sí / cuándo no" SHALL aparecer solo cuando apliquen, salvo "Pruébalo" en lecciones de práctica, donde es obligatorio.

#### Scenario: Lección de teoría
- **WHEN** se escribe una lección de tipo `teoria`
- **THEN** contiene al menos título, qué vas a aprender, idea clave, explicación, ejemplos, resumen y enlace a la siguiente lección

#### Scenario: Lección de práctica
- **WHEN** se escribe una lección de tipo `practica`
- **THEN** contiene además la sección "Pruébalo" con una actividad que el alumno puede ejecutar

### Requirement: Varios ejemplos por lección
Cada lección SHALL incluir al menos un ejemplo y se SHALL procurar incluir varios: idealmente uno del proyecto conductor y otro del mundo real o profesional, y además contraejemplos o casos límite cuando ayuden a entender el concepto.

#### Scenario: Ejemplos combinados
- **WHEN** una lección explica un concepto aplicable tanto al proyecto conductor como a la empresa
- **THEN** incluye un ejemplo de cada ámbito

### Requirement: Proyectos conductores
Las prácticas SHALL apoyarse en dos proyectos conductores: *El Bestiario*, un mundo de rol de fantasía, en las Partes I a IV, y *El Detective*, basado en el universo de Sherlock Holmes, en las Partes V a VII.

#### Scenario: Práctica de la Parte III
- **WHEN** una práctica de la Parte III necesita datos
- **THEN** usa datos de *El Bestiario*

#### Scenario: Práctica de la Parte VI
- **WHEN** una práctica de la Parte VI construye un RAG o un agente
- **THEN** trabaja sobre el universo de *El Detective*

### Requirement: Licencia limpia de los materiales
Los materiales de los proyectos conductores SHALL tener licencia que permita su uso comercial: el SRD de rol bajo CC BY 4.0, con su atribución, mitologías y obras de Arthur Conan Doyle en dominio público, y fuentes abiertas como Wikidata. No SHALL usarse texto protegido ni marcas registradas de terceros.

#### Scenario: Uso del SRD
- **WHEN** una lección incorpora contenido del SRD
- **THEN** incluye la atribución exigida por la licencia CC BY 4.0 y no usa la marca comercial del juego original

#### Scenario: Fuente con derechos dudosos
- **WHEN** se quiere usar un material cuya licencia no permite uso comercial o es incierta
- **THEN** el material no se incorpora al curso

### Requirement: Transferencia al ámbito profesional
Cada práctica basada en un proyecto conductor SHALL incluir un recuadro "En tu empresa, esto es..." que traduzca el ejercicio a un caso profesional equivalente.

#### Scenario: Práctica del bestiario
- **WHEN** una práctica clasifica criaturas de *El Bestiario*
- **THEN** el recuadro explica el equivalente profesional, por ejemplo clasificar productos de un catálogo
