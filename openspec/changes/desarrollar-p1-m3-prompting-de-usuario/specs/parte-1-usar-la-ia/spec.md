# Spec Delta

## MODIFIED Requirements

### Requirement: Módulo Prompting de usuario
El módulo SHALL cubrir la anatomía de un buen *prompt* (rol, tarea, contexto, ejemplos, formato), la iteración sobre las respuestas, la petición de formatos de salida, los errores comunes y la construcción de una biblioteca personal de *prompts*.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe mejorar de forma sistemática un *prompt* que da resultados pobres

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** dispone de una biblioteca de *prompts* reutilizables, incluidos los que generan fichas de criaturas de *El Bestiario* con el formato de la ficha de criatura del canon

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Anatomía de un buen prompt", 02 "Rol y tarea", 03 "Contexto", 04 "Ejemplos", 05 "Formato de salida", 06 "Iterar sobre las respuestas", 07 "Errores comunes", 08 "Tu biblioteca de prompts", 09 "Crea tu biblioteca de prompts" (`practica`) y 10 "Repaso"

#### Scenario: Técnicas independientes del producto
- **WHEN** una lección del módulo presenta una técnica de *prompting*
- **THEN** la lección es `volatilidad: estable`, la explica sin depender de un *chatbot* concreto y, si necesita una función de un producto, como guardar instrucciones o un proyecto, enlaza la lección correspondiente del Módulo 2

#### Scenario: Ficha de criatura en la práctica
- **WHEN** el alumno usa en la práctica su *prompt* para generar la ficha de una criatura
- **THEN** compara el resultado con la ficha del canon de esa criatura y, para una criatura nueva, comprueba sus fuentes siguiendo los pasos para ampliar el canon

#### Scenario: Sin adelantar el prompting programático
- **WHEN** una lección del módulo toca plantillas, variables o evaluación de *prompts*
- **THEN** lo trata desde el uso en un *chatbot* y enlaza el módulo de *prompt engineering* programático de la Parte V, sin explicar código ni API
