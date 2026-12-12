# Spec Delta

## MODIFIED Requirements

### Requirement: Módulo Chatbots y asistentes
El módulo SHALL cubrir el uso avanzado de asistentes conversacionales de varios proveedores: proyectos o espacios de trabajo, instrucciones personalizadas, memoria, búsqueda web, análisis de archivos, investigación profunda, espacios de edición junto a la conversación, generación de imágenes, interacción por voz e imagen y tareas programadas.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe elegir el asistente y la función adecuados para cada tarea

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** tiene un asistente configurado con instrucciones y documentos para su propio trabajo, después de haber configurado primero uno para *El Bestiario* con los documentos del canon

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Proyectos: organizar el trabajo por temas", 02 "Proyectos en los chatbots de hoy", 03 "Instrucciones personalizadas", 04 "Instrucciones personalizadas en los chatbots de hoy", 05 "Memoria entre conversaciones", 06 "La memoria en los chatbots de hoy", 07 "Búsqueda web", 08 "La búsqueda web en los chatbots de hoy", 09 "Análisis de archivos", 10 "El análisis de archivos en los chatbots de hoy", 11 "Investigación profunda", 12 "La investigación profunda en los chatbots de hoy", 13 "Espacios de edición", 14 "Los espacios de edición en los chatbots de hoy", 15 "Generación de imágenes", 16 "La generación de imágenes en los chatbots de hoy", 17 "Voz e imagen: conversar más allá del texto", 18 "Voz e imagen en los chatbots de hoy", 19 "Tareas programadas", 20 "Las tareas programadas en los chatbots de hoy", 21 "Elegir el asistente y la función", 22 "Configura tu asistente" (`practica`) y 23 "Repaso"

#### Scenario: Concepto y herramienta por función
- **WHEN** el módulo presenta una función de los asistentes
- **THEN** la lección impar la explica como concepto, con `tipo: teoria` y `volatilidad: estable`, sin depender de un producto concreto, y la lección par siguiente muestra cómo se usa hoy en al menos dos *chatbots*, con `tipo: herramienta`, `volatilidad: volatil` y la lección de concepto en sus `prerrequisitos`

#### Scenario: Sin repetir la introducción del Módulo 1
- **WHEN** una lección del módulo necesita lo básico de un *chatbot*, como abrir una conversación o adjuntar un archivo
- **THEN** enlaza la lección "Si nunca has usado un chatbot..." del Módulo 1 en lugar de volver a explicarlo

#### Scenario: Límite de las tareas programadas
- **WHEN** las lecciones de tareas programadas tratan una tarea que el asistente ejecuta solo a una hora fijada
- **THEN** la explican desde el punto de vista del usuario de un *chatbot* y enlazan el Módulo 5 para las automatizaciones con disparadores y varios pasos, sin adelantar su contenido

#### Scenario: Elegir el asistente y la función
- **WHEN** el alumno llega a la lección "Elegir el asistente y la función"
- **THEN** encuentra un criterio para decidir, ante una tarea, qué función usar y qué debe tener el asistente, que reúne lo visto en las lecciones de concepto sin nombrar productos
