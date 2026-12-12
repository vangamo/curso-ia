# Spec Delta

## MODIFIED Requirements

### Requirement: Módulo Qué es la IA hoy
El módulo SHALL cubrir una historia breve de la IA (de los sistemas simbólicos a la IA generativa), los tipos de IA, qué es un LLM explicado de forma intuitiva (predicción, tokens, ventana de contexto, alucinación), qué puede y qué no puede hacer un LLM, las familias de modelos, el panorama actual de proveedores y el impacto de la IA en el trabajo y en la sociedad, este último de forma descriptiva.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** tiene un modelo mental correcto de qué puede y qué no puede hacer un LLM

#### Scenario: Gancho práctico
- **WHEN** el alumno hace la práctica inicial del módulo
- **THEN** hace la misma pregunta sobre *El Bestiario* a varios chatbots, primero sin contexto y después con la premisa del canon, y analiza las diferencias entre las respuestas de cada ronda y entre rondas

#### Scenario: Cierre del gancho
- **WHEN** el alumno llega a la lección "Qué puede y qué no puede hacer un LLM"
- **THEN** vuelve a las respuestas que obtuvo en la lección "Tres chatbots, una pregunta" y explica sus diferencias y lo que los chatbots se inventaron con los conceptos del módulo

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 00 "Si nunca has usado un chatbot..." (`herramienta`, `volatil`), 01 "Tres chatbots, una pregunta" (`practica`), 02 "De los sistemas simbólicos a la IA generativa", 03 "Tipos de IA", 04 "Predecir la siguiente palabra", 05 "Tokens: cómo lee un LLM", 06 "La ventana de contexto", 07 "Alucinaciones", 08 "Qué puede y qué no puede hacer un LLM", 09 "Familias de modelos", 10 "Quién es quién hoy" (`herramienta`, `volatil`), 11 "Impacto en el trabajo", 12 "Impacto en la sociedad" y 13 "Repaso"

#### Scenario: Concepto y herramienta en el panorama de modelos
- **WHEN** el módulo presenta la oferta de modelos
- **THEN** las categorías estables (abiertos y cerrados, grandes y pequeños, de razonamiento y multimodales) están en "Familias de modelos", con `volatilidad: estable`, y los modelos y proveedores concretos están en "Quién es quién hoy", con `volatilidad: volatil`. La lección "Si nunca has usado un chatbot..." solo presenta los chatbots más conocidos para empezar a usarlos, y también lleva `volatilidad: volatil`

#### Scenario: Límite del impacto en la sociedad
- **WHEN** la lección "Impacto en la sociedad" trata un fenómeno social
- **THEN** lo describe sin profundizar en implicaciones filosóficas ni sociológicas y enlaza al módulo o la parte del curso donde se desarrolla, sin adelantar su contenido
