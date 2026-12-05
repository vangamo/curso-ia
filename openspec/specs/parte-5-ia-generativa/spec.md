# parte-5-ia-generativa Specification

## Purpose

Define los módulos y contenidos aproximados de la Parte V, que explica cómo funcionan los modelos generativos por dentro, cómo elegirlos, cómo controlarlos mediante *prompts* y cómo adaptarlos y ejecutarlos, incluida la multimodalidad.

## Requirements

### Requirement: Cambio al proyecto El Detective
La Parte V SHALL introducir el proyecto conductor *El Detective*, basado en las obras de Sherlock Holmes de dominio público, y sus prácticas SHALL usarlo como corpus y caso de uso.

#### Scenario: Inicio de la parte
- **WHEN** el alumno empieza la Parte V
- **THEN** recibe la presentación de *El Detective* y del corpus de relatos que usará hasta el final del curso

### Requirement: Módulo Cómo se entrena un LLM
El módulo SHALL cubrir el preentrenamiento y sus datos, las leyes de escalado, el ajuste por instrucciones, el alineamiento por preferencias (RLHF, DPO y variantes) y el entrenamiento de modelos de razonamiento.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** explica las fases que convierten un modelo base en un asistente

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** compara las respuestas de un modelo base y de su versión instruida ante la misma pregunta sobre *El Detective*

### Requirement: Módulo Comportamiento y decodificación
El módulo SHALL cubrir la generación token a token, la temperatura, *top-p* y el determinismo, la ventana de contexto y su coste, la alucinación y su mitigación, el cómputo en inferencia de los modelos de razonamiento y los límites reales de los LLM.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** ajusta los parámetros de generación según la tarea

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** mide cómo cambian las respuestas sobre los relatos al variar la temperatura y provoca y detecta una alucinación

### Requirement: Módulo Panorama y selección de modelos
El módulo SHALL cubrir modelos propietarios y abiertos, licencias y sus implicaciones, *benchmarks* y sus límites, coste por token, latencia y *throughput*, el ecosistema Hugging Face y una matriz de decisión para elegir modelo.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** justifica la elección de un modelo para un proyecto con criterios de calidad, coste, latencia y licencia

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha elegido, con una matriz de decisión, el modelo para *El Detective*

### Requirement: Módulo Prompt engineering programático
El módulo SHALL cubrir *prompts* de sistema, plantillas parametrizadas, *zero-shot* y *few-shot*, cadena de pensamiento y descomposición de tareas, salidas estructuradas con validación, patrones y antipatrones, y versionado de *prompts*.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** construye *prompts* versionados que devuelven salidas estructuradas válidas

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** extrae de cada relato de *El Detective* una ficha estructurada del caso (víctima, sospechosos, pistas y resolución)

### Requirement: Módulo Multimodalidad: comprensión
El módulo SHALL cubrir los espacios de representación compartidos, el aprendizaje contrastivo y CLIP, los modelos de visión y lenguaje, la comprensión de documentos y gráficos, el reconocimiento del habla y la diarización.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** usa modelos que entienden imagen, documento y audio, y conoce sus modos de fallo

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha indexado ilustraciones y documentos escaneados de época de *El Detective* para búsqueda multimodal

### Requirement: Módulo Multimodalidad: generación
El módulo SHALL cubrir los modelos de difusión, la generación y edición de imagen, la síntesis de voz, la voz conversacional en tiempo real y la generación de vídeo.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** elige la técnica generativa adecuada para cada modalidad y conoce sus riesgos

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** genera la ilustración y la narración en voz de un caso de *El Detective*

### Requirement: Módulo Fine-tuning y adaptación
El módulo SHALL cubrir cuándo ajustar un modelo frente a *prompting* o RAG, la construcción del conjunto de entrenamiento, los datos sintéticos, SFT frente a PEFT, LoRA y QLoRA, la optimización por preferencias, la destilación y la evaluación del modelo ajustado y el olvido catastrófico.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** decide de forma justificada si un problema requiere *fine-tuning*

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha ajustado con LoRA un modelo pequeño para que responda con el estilo narrativo de los relatos de Holmes

### Requirement: Módulo Modelos abiertos, locales y pequeños
El módulo SHALL cubrir el ecosistema de modelos abiertos, la cuantización y sus formatos, los motores de ejecución local, los requisitos de hardware según el tamaño del modelo, los modelos pequeños, la IA en el dispositivo y los casos en que lo local es obligatorio por privacidad o soberanía.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** ejecuta y sirve un modelo abierto cuantizado en su propio equipo

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** compara calidad y velocidad de *El Detective* con un modelo local cuantizado frente a un modelo comercial

### Requirement: Módulo Interpretabilidad y alineamiento
El módulo SHALL cubrir de forma conceptual la interpretabilidad de modelos (incluida la mecanicista), los objetivos y técnicas de alineamiento, los riesgos de los modelos avanzados y el estado de la investigación en seguridad de la IA.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** explica qué significa que un modelo esté alineado y por qué es difícil comprobarlo

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** analiza respuestas de varios modelos ante peticiones límite y razona qué comportamiento de alineamiento muestran
