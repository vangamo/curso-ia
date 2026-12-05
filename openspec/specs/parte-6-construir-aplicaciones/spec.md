# parte-6-construir-aplicaciones Specification

## Purpose

Define los módulos y contenidos aproximados de la Parte VI, que enseña a construir aplicaciones de IA completas: conversación, contexto, control, evaluación, RAG, conocimiento estructurado, agentes, multiagente y su seguridad.

## Requirements

### Requirement: Construcción incremental de El Detective
Los módulos de la Parte VI SHALL construir de forma incremental una aplicación sobre *El Detective* que evoluciona de asistente conversacional a sistema con RAG, grafo de conocimiento y agentes.

#### Scenario: Final de la parte
- **WHEN** el alumno termina la Parte VI
- **THEN** tiene un sistema agéntico sobre el corpus de *El Detective* que recupera información, razona sobre un grafo de conocimiento, usa herramientas y está evaluado y protegido

### Requirement: Hilos transversales en la construcción
Cada módulo de la Parte VI SHALL incluir un bloque breve sobre al menos uno de los cuatro hilos transversales del curso: evaluación, coste y latencia, seguridad, y ética y cumplimiento.

#### Scenario: Módulo de RAG
- **WHEN** el alumno termina un módulo de RAG
- **THEN** ha visto el coste y la latencia de su sistema además de su calidad

### Requirement: Módulo Diseño conversacional
El módulo SHALL cubrir el paso del árbol de diálogo al asistente basado en LLM, flujos, turnos e intenciones, la personalidad y el tono del asistente, la gestión de la ambigüedad y de lo que queda fuera de alcance, el *fallback*, la UX de la incertidumbre, la accesibilidad y los canales (texto, voz, interfaz).

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** diseña la experiencia conversacional de un asistente, incluidos sus fallos

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha creado el asistente conversacional de *El Detective* con una persona definida y respuestas a peticiones fuera de alcance

### Requirement: Módulo Contexto y memoria
El módulo SHALL cubrir la ingeniería de contexto, la priorización de lo que entra en la ventana, la compresión y el resumen progresivo, la degradación en contextos largos, la gestión del historial, los tipos de memoria, los perfiles persistentes y la consistencia entre sesiones.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** decide qué información entra en el contexto y cómo se mantiene la memoria entre sesiones

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** el asistente de *El Detective* recuerda los casos que el usuario ha investigado en sesiones anteriores

### Requirement: Módulo Guardrails y control
El módulo SHALL cubrir filtros de entrada y salida, moderación, validación estructural, políticas de negocio y restricciones de alcance, una introducción a la inyección de *prompt* y los *jailbreaks*, y el diseño de la escalada a un humano.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** limita el comportamiento de un asistente a lo que el negocio permite

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** el asistente de *El Detective* resiste intentos sencillos de sacarlo de su papel

### Requirement: Módulo Evaluación de sistemas de IA
El módulo SHALL cubrir la construcción de conjuntos de evaluación de referencia, la evaluación automática y el LLM como juez, los tests de regresión al cambiar *prompt* o modelo, las métricas conversacionales y de producto, y la anotación humana.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** mide la calidad de un sistema de IA antes y después de cada cambio

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** dispone de un conjunto de evaluación de *El Detective* que se ejecuta automáticamente

### Requirement: Módulo RAG: ingesta y recuperación
El módulo SHALL cubrir la extracción y limpieza de documentos, las estrategias de *chunking*, los metadatos, los modelos de *embedding*, la búsqueda densa, léxica e híbrida, el *reranking*, la reescritura de consultas y las bases de datos vectoriales con sus índices.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** construye un recuperador y mide su capacidad para encontrar los fragmentos relevantes

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** recupera los pasajes de los relatos que responden a preguntas sobre un caso

### Requirement: Módulo RAG: arquitecturas y evaluación
El módulo SHALL cubrir la anatomía del RAG básico, patrones avanzados (descomposición de consultas, recuperación iterativa, RAG jerárquico), la citación y trazabilidad, el RAG multimodal y la evaluación separada de recuperación y generación.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** elige una arquitectura RAG según el tipo de preguntas y evalúa su fidelidad

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** el asistente de *El Detective* responde con citas a los relatos y su calidad está medida

### Requirement: Módulo Frameworks de orquestación
El módulo SHALL cubrir los principales frameworks de orquestación de LLM (por ejemplo, LangChain, LangGraph y LlamaIndex), sus abstracciones (componentes, cadenas, grafos de estado, índices) y el criterio para usar un framework o código propio.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** justifica si un proyecto necesita un framework de orquestación

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha reimplementado una parte de *El Detective* con un framework y la compara con su versión en código propio

### Requirement: Módulo Representación del conocimiento y grafos
El módulo SHALL cubrir las bases de conocimiento, las taxonomías, los tesauros y las ontologías, RDF, OWL y SKOS, grafos de propiedades, lenguajes de consulta de grafos, y la construcción de grafos asistida por LLM con resolución de entidades.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** modela un dominio como grafo de conocimiento y lo consulta

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha construido con ayuda de un LLM el grafo de personajes, lugares y casos de *El Detective*

### Requirement: Módulo Sistemas híbridos de conocimiento
El módulo SHALL cubrir GraphRAG, texto a SQL y capas semánticas sobre datos estructurados, la combinación de reglas y modelos, el enfoque neurosimbólico y los criterios para elegir entre RAG vectorial, grafo y consulta estructurada.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** elige la fuente de conocimiento adecuada según el tipo de pregunta

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** *El Detective* responde preguntas de relación entre personajes que el RAG vectorial no resolvía

### Requirement: Módulo Agentes
El módulo SHALL retomar los bucles interno y externo de la Parte I y profundizar en técnicas avanzadas para soluciones complejas: la frontera entre agente y flujo determinista, ReAct, la planificación y replanificación, el *tool calling* y el diseño de herramientas, la ejecución de código aislada, el estado del agente, la verificación en el bucle externo, la supervisión humana, los criterios de terminación y los agentes de navegador y uso del ordenador.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** construye un agente con herramientas y control de bucles

#### Scenario: Continuidad con la Parte I
- **WHEN** el alumno empieza el módulo
- **THEN** parte de la visión general de los bucles interno y externo de la Parte I, sin repetirla, y la usa como base de las técnicas avanzadas

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** *El Detective* investiga un caso usando herramientas de búsqueda, consulta al grafo y razonamiento sobre pistas

### Requirement: Módulo MCP y protocolos de agentes
El módulo SHALL cubrir el Model Context Protocol (arquitectura, servidores, clientes, recursos, herramientas, *prompts*), los protocolos de comunicación entre agentes, los paquetes de habilidades para agentes y la integración con sistemas corporativos.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** expone capacidades propias a cualquier agente compatible mediante un protocolo estándar

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha publicado un servidor MCP con el archivo de casos de *El Detective* y lo usa desde un asistente comercial

### Requirement: Módulo Multiagente y automatización inteligente
El módulo SHALL cubrir patrones multiagente (orquestador-trabajadores, especialización, revisión cruzada, debate), coordinación y estado compartido, acumulación de error y coste, y la automatización de procesos de negocio con IA, disparadores, colas y puntos de control humano.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** decide cuándo un sistema multiagente compensa frente a un único agente o un flujo fijo

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** un equipo de agentes (investigador, analista de pistas y revisor) resuelve un caso de *El Detective*

### Requirement: Módulo Seguridad de sistemas de IA
El módulo SHALL cubrir la inyección de *prompt* directa e indirecta, la exfiltración de datos a través de herramientas, el principio de mínimo privilegio y la gestión de credenciales, el *sandboxing*, el OWASP Top 10 para aplicaciones LLM y la auditoría de acciones.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** identifica y mitiga los principales vectores de ataque de un sistema agéntico

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha atacado su propio sistema con un documento malicioso escondido en el corpus y ha aplicado las defensas
