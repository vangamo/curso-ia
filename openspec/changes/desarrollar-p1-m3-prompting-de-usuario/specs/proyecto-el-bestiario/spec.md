# Spec Delta

## Purpose

Define los materiales de *El Bestiario* que usan las prácticas y los datos del curso, empezando por
la ficha de criatura, para que las lecciones, los *prompts* del alumno y los conjuntos de datos de
las Partes III y IV compartan el mismo formato.

## ADDED Requirements

### Requirement: Ficha de criatura
Cada criatura del canon de *El Bestiario* SHALL tener una ficha en `proyectos/el-bestiario/`, en un fichero propio, con dos partes: unos datos estructurados que un programa pueda leer sin interpretar texto libre, y una descripción en prosa. La ficha SHALL seguir una plantilla única guardada en la misma carpeta.

#### Scenario: Una ficha por criatura del canon
- **WHEN** se consulta la carpeta del proyecto
- **THEN** cada criatura que aparece en el canon tiene su ficha, y cada ficha corresponde a una criatura del canon

#### Scenario: Ficha legible por un programa
- **WHEN** un programa de la Parte III lee las fichas
- **THEN** obtiene los datos estructurados de todas ellas con los mismos campos, sin tener que interpretar la descripción en prosa

#### Scenario: Plantilla de ficha
- **WHEN** el alumno o un change necesita crear una ficha nueva
- **THEN** copia la plantilla de ficha de `proyectos/el-bestiario/`, que indica cada campo, su tipo y sus valores admitidos

### Requirement: Campos de la ficha de criatura
Los datos estructurados de la ficha SHALL incluir un identificador, el nombre, la región, la tradición de origen, las fuentes antiguas o folclóricas, el tipo, el tamaño, el hábitat, el comportamiento, los rasgos especiales, unos atributos de juego numéricos y el nivel de desafío. Los campos con valores cerrados SHALL usar solo los valores que fija la plantilla.

#### Scenario: Valores cerrados
- **WHEN** una ficha indica el tipo, el tamaño, el hábitat o el comportamiento de una criatura
- **THEN** usa uno de los valores que admite la plantilla para ese campo

#### Scenario: Atributos para predecir el nivel de desafío
- **WHEN** una práctica de la Parte IV predice el nivel de desafío de una criatura
- **THEN** encuentra en las fichas atributos numéricos y categóricos de los que el nivel de desafío depende de forma coherente

#### Scenario: Identificador estable
- **WHEN** una lección, un conjunto de datos o otra ficha se refiere a una criatura
- **THEN** usa su identificador, en minúsculas, sin tildes y separado por guiones, que no cambia aunque cambie el nombre que se muestra

### Requirement: Fidelidad a la fuente en la ficha
La descripción y los rasgos especiales de una ficha SHALL proceder de las fuentes que la propia ficha cita, como en el canon. Los atributos de juego y el nivel de desafío SHALL ser decisiones de diseño del curso, y la ficha SHALL distinguir unos de otros.

#### Scenario: Rasgo de la fuente
- **WHEN** la ficha atribuye a una criatura un rasgo, como matar con la mirada
- **THEN** ese rasgo aparece en las fuentes que cita la ficha

#### Scenario: Atributo de juego
- **WHEN** la ficha da a una criatura una puntuación de fuerza o un nivel de desafío
- **THEN** el valor pertenece a los atributos de juego y no se presenta como dato de la tradición
