# parte-7-produccion-negocio Specification

## Purpose

Define los módulos y contenidos aproximados de la Parte VII y del proyecto final, que llevan los sistemas de IA a producción y los conectan con el gobierno, el cumplimiento, la gestión de proyectos y el valor de negocio.

## Requirements

### Requirement: Consolidación de los hilos transversales
La Parte VII SHALL consolidar los cuatro hilos transversales (evaluación, coste y latencia, seguridad, y ética y cumplimiento) aplicándolos a sistemas que el alumno ya ha construido, en lugar de introducir esos temas desde cero.

#### Scenario: Ética aplicada
- **WHEN** el alumno trabaja el cumplimiento normativo en la Parte VII
- **THEN** lo aplica sobre *El Detective* y retoma lo visto en la Parte I y en la Parte III

### Requirement: Módulo MLOps y LLMOps
El módulo SHALL cubrir el ciclo de vida del sistema de IA, el versionado de datos, modelos y *prompts*, el registro de experimentos y modelos, CI/CD aplicado a IA, los entornos de desarrollo, preproducción y producción, y las estrategias de despliegue (canario, azul-verde, A/B).

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** automatiza la evaluación y el despliegue de cada cambio de su sistema

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** un cambio de *prompt* en *El Detective* dispara la batería de evaluación antes de desplegarse

### Requirement: Módulo Despliegue e infraestructura
El módulo SHALL cubrir Docker avanzado, Kubernetes (pods, servicios, despliegues, escalado), cargas con GPU, servidores de inferencia y *serving* de modelos, y alta disponibilidad.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** despliega un sistema de IA escalable y tolerante a fallos

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** *El Detective* está desplegado y accesible públicamente

### Requirement: Módulo Observabilidad y evaluación en producción
El módulo SHALL cubrir trazas y *spans*, el registro de conversaciones y llamadas a herramientas, la evaluación continua y en línea, la detección de deriva de datos y de comportamiento, el *feedback* de usuario, las alertas y las herramientas del ecosistema.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** detecta una degradación de calidad en producción antes de que la reporten los usuarios

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** cada respuesta de *El Detective* queda trazada y evaluada con alertas configuradas

### Requirement: Módulo Rendimiento y coste
El módulo SHALL cubrir la medición de latencia y *throughput*, el *caching* semántico y de *prompts*, el enrutado entre modelos según complejidad, *batching* y *streaming*, la cuantización en producción y FinOps aplicado a IA con coste unitario y control presupuestario.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** calcula el coste por interacción de su sistema y lo reduce sin perder calidad medible

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha reducido el coste por caso resuelto de *El Detective* y lo demuestra con su evaluación

### Requirement: Módulo Ética aplicada y cumplimiento
El módulo SHALL cubrir la auditoría de sesgos y las métricas de equidad, la documentación técnica (*model cards*, *system cards*, fichas de datos), la evaluación de conformidad con el Reglamento Europeo de IA, el registro de riesgos e incidentes, el *red teaming*, las políticas internas de uso de IA y el impacto social y laboral.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** determina la categoría de riesgo de un sistema y documenta su cumplimiento

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha redactado la *system card* de *El Detective* y su evaluación de riesgos

### Requirement: Módulo Gestión de proyectos de IA
El módulo SHALL cubrir las fases de un proyecto de IA (descubrimiento, prueba de concepto, piloto, producción), los roles del equipo, *build* frente a *buy*, la estimación con incertidumbre, los riesgos específicos y criterios de cancelación, la gestión ágil con componente probabilística y la gestión del cambio.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** planifica un proyecto de IA con hitos y criterios de cancelación explícitos

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha escrito el plan de proyecto para llevar un sistema como *El Detective* a una organización real

### Requirement: Módulo IA por sectores
El módulo SHALL cubrir casos de uso, restricciones y regulación específicos de varios sectores, como salud, finanzas, legal, educación, industria y administración pública.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** identifica los casos de uso con más valor y las restricciones propias de su sector

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** adapta la arquitectura de *El Detective* a un caso de su sector

### Requirement: Módulo Estrategia y valor de negocio
El módulo SHALL cubrir la identificación y priorización de casos de uso, el cálculo de ROI y métricas de impacto, los modelos de negocio basados en IA, la monetización de datos, la visualización de datos (por ejemplo, con Plotly) y el *data storytelling* para presentar resultados a dirección.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** defiende un proyecto de IA ante un comité de dirección con métricas de negocio

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** presenta el caso de negocio de su sistema con visualizaciones y cálculo de retorno

### Requirement: Proyecto final integrador
El curso SHALL cerrar con un proyecto final en el que el alumno construye un sistema de IA de principio a fin sobre un caso propio, con corpus propio, arquitectura justificada, evaluación medida, despliegue funcional y documentación de gobierno. El proyecto SHALL tener hitos parciales enlazados con las Partes VI y VII.

#### Scenario: Entrega del proyecto final
- **WHEN** el alumno entrega el proyecto final
- **THEN** incluye el sistema desplegado, su evaluación, su análisis de coste y su documentación de cumplimiento

#### Scenario: Hitos parciales
- **WHEN** el alumno termina los módulos de RAG, de agentes y de despliegue
- **THEN** tiene un hito del proyecto final asociado a cada uno
