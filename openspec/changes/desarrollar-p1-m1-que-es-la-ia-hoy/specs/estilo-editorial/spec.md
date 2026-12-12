# Spec Delta

## MODIFIED Requirements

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
