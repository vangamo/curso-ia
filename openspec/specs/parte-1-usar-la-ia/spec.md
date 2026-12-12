# parte-1-usar-la-ia Specification

## Purpose

Define los módulos y contenidos aproximados de la Parte I, que enseña a usar la IA generativa sin escribir código e introduce de forma intuitiva los conceptos (agente, bucle, orquestación, subagente) que el curso construirá después.

## Requirements

### Requirement: Parte accesible sin programación
La Parte I SHALL poder completarse sin conocimientos de programación y SHALL producir un resultado útil para el alumno desde su primer módulo. Sus prácticas SHALL usar el proyecto conductor *El Bestiario*.

#### Scenario: Alumno sin perfil técnico
- **WHEN** un alumno que nunca ha programado completa la Parte I
- **THEN** ha configurado su propio asistente, ha usado un agente y ha creado una automatización sin escribir código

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

### Requirement: Módulo Chatbots y asistentes
El módulo SHALL cubrir el uso avanzado de asistentes conversacionales de varios proveedores: proyectos o espacios de trabajo, instrucciones personalizadas, memoria, búsqueda web, análisis de archivos, investigación profunda, interacción por voz e imagen y generación de imágenes.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe elegir el asistente y la función adecuados para cada tarea

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** tiene un asistente configurado con instrucciones y documentos para su propio trabajo

### Requirement: Módulo Prompting de usuario
El módulo SHALL cubrir la anatomía de un buen *prompt* (rol, tarea, contexto, ejemplos, formato), la iteración sobre las respuestas, la petición de formatos de salida, los errores comunes y la construcción de una biblioteca personal de *prompts*.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe mejorar de forma sistemática un *prompt* que da resultados pobres

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** dispone de una biblioteca de *prompts* reutilizables, incluidos los que generan fichas de criaturas de *El Bestiario*

### Requirement: Módulo Agentes desde el usuario
El módulo SHALL cubrir la diferencia entre chat y agente y una visión general de cómo funciona un agente: el bucle interno (*inner loop*), que observa, razona y actúa con herramientas, y el bucle externo (*outer loop*), que planifica, revisa el resultado y decide si repetir. Incluye la autonomía frente al control, los agentes de navegador, de uso del ordenador y de código, la orquestación, los subagentes, los fallos de los bucles y las tareas largas, desde la perspectiva del usuario.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** distingue un chat de un agente y reconoce cuándo un agente se ha atascado en un bucle

#### Scenario: Bucle interno y externo
- **WHEN** el alumno observa a un agente resolver una tarea
- **THEN** distingue las acciones del bucle interno (cada llamada a una herramienta) de las iteraciones del bucle externo (revisar el resultado y volver a intentarlo)

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha usado un agente que reparte el trabajo en subagentes para generar la "biblia" del mundo de *El Bestiario*

### Requirement: Módulo Automatización sin código
El módulo SHALL cubrir los conceptos de disparador, paso y acción; plataformas de flujos sin código de varios proveedores; la inclusión de un paso con LLM; el manejo de errores básico y el punto de control humano.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe identificar tareas repetitivas automatizables con IA

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** tiene funcionando una automatización con un paso de LLM aplicada a su vida o a su trabajo

### Requirement: Módulo Uso responsable
El módulo SHALL cubrir la privacidad (qué información no compartir con un asistente), la verificación de respuestas, los sesgos visibles, nociones básicas de propiedad intelectual sobre contenido generado y la transparencia sobre el uso de IA. Es la primera pasada del hilo de ética del curso.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** aplica criterios básicos de uso responsable antes de compartir información o publicar contenido generado

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** dispone de una lista de comprobación personal de uso responsable
