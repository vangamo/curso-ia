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
El curso SHALL mantener un glosario único con los términos técnicos usados en las lecciones, y cada término SHALL definirse de forma coherente en todo el curso. La primera aparición de cada término en un módulo, en orden de lectura, SHALL enlazar al glosario, y el `README.md` de cada módulo SHALL incluir una lista breve de sus términos clave.

#### Scenario: Término nuevo
- **WHEN** una lección introduce un término técnico que no figura en el glosario
- **THEN** el término se añade al glosario con su definición

#### Scenario: Primera aparición en el módulo
- **WHEN** un término del glosario aparece por primera vez en un módulo, en orden de lectura
- **THEN** esa aparición enlaza al glosario, y las siguientes apariciones del módulo no

#### Scenario: Términos clave del módulo
- **WHEN** se consulta el `README.md` de un módulo
- **THEN** incluye una sección "Términos clave" con una lista breve, no completa, de los términos más importantes del módulo, enlazados al glosario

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
Las prácticas SHALL apoyarse en dos proyectos conductores: *El Bestiario*, un mundo de rol de fantasía construido a partir de varias mitologías de dominio público, en las Partes I a IV, y *El Detective*, basado en el universo de Sherlock Holmes, en las Partes V a VII. *El Bestiario* SHALL tener un mundo canónico mínimo fijado por el curso, y todas las prácticas SHALL funcionar con ese canon.

#### Scenario: Práctica de la Parte III
- **WHEN** una práctica de la Parte III necesita datos
- **THEN** usa datos de *El Bestiario*

#### Scenario: Práctica de la Parte VI
- **WHEN** una práctica de la Parte VI construye un RAG o un agente
- **THEN** trabaja sobre el universo de *El Detective*

#### Scenario: Alumno con un mundo ampliado o propio
- **WHEN** el alumno amplía el canon de *El Bestiario* o lo sustituye por un mundo propio
- **THEN** es responsable de adaptar las prácticas, y el curso no le ofrece una versión alternativa de ninguna práctica

#### Scenario: Práctica abierta
- **WHEN** una práctica funciona con cualquier mundo de fantasía
- **THEN** no incluye ningún aviso sobre el canon

#### Scenario: Práctica ligada al canon
- **WHEN** una práctica a partir del Módulo 3 de la Parte I usa contenido concreto del canon, como nombres, fichas o datos de criaturas
- **THEN** incluye un aviso breve que indica que, si el alumno trabaja con un mundo propio, tendrá que adaptarla

#### Scenario: Práctica ligada al canon antes del Módulo 3
- **WHEN** una práctica de los Módulos 1 o 2 de la Parte I usa contenido concreto del canon
- **THEN** no incluye el aviso, porque el alumno aún no ha aprendido a ampliar el canon ni a crear su propio mundo

#### Scenario: Ampliar el canon o crear un mundo propio
- **WHEN** el alumno quiere ampliar el canon o crear su propio mundo
- **THEN** encuentra en el material del proyecto indicaciones para hacerlo con ayuda de la IA

#### Scenario: Seres de religiones vivas
- **WHEN** se elige una criatura o un ser para el canon de *El Bestiario*
- **THEN** procede del folclore o de mitologías históricas, y no se presentan como criaturas o monstruos figuras sagradas de religiones vivas

### Requirement: Licencia limpia de los materiales
Los materiales de los proyectos conductores SHALL tener licencia que permita su uso comercial: mitologías y obras de Arthur Conan Doyle en dominio público, y fuentes abiertas como Wikidata. No SHALL usarse texto protegido ni marcas registradas de terceros.

#### Scenario: Uso del SRD
- **WHEN** se propone incorporar contenido del SRD de rol a *El Bestiario* o a una lección
- **THEN** el contenido no se incorpora, porque *El Bestiario* se basa solo en mitologías de dominio público y fuentes abiertas

#### Scenario: Versiones modernas de un mito
- **WHEN** una lección o el canon usan un mito o una criatura del folclore
- **THEN** se basan en fuentes antiguas o abiertas, y no en traducciones, recopilaciones, ilustraciones o adaptaciones modernas protegidas

#### Scenario: Criaturas de franquicias
- **WHEN** una criatura procede de un juego, una película o una saga moderna y no de la tradición mitológica o folclórica
- **THEN** no se incorpora al canon de *El Bestiario*

#### Scenario: Fuente con derechos dudosos
- **WHEN** se quiere usar un material cuya licencia no permite uso comercial o es incierta
- **THEN** el material no se incorpora al curso

### Requirement: Transferencia al ámbito profesional
Cada práctica basada en un proyecto conductor SHALL incluir un recuadro "En tu empresa, esto es..." que traduzca el ejercicio a un caso profesional equivalente.

#### Scenario: Práctica del bestiario
- **WHEN** una práctica clasifica criaturas de *El Bestiario*
- **THEN** el recuadro explica el equivalente profesional, por ejemplo clasificar productos de un catálogo
