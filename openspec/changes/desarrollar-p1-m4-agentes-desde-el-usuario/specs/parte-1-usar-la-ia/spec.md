# Spec Delta

## MODIFIED Requirements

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
- **THEN** ha usado un agente que reparte el trabajo en subagentes para generar la guía del mundo de *El Bestiario*

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Del chat al agente", 02 "El bucle interno: observar, razonar, actuar", 03 "El bucle externo: planificar, revisar, repetir", 04 "Autonomía y control", 05 "Agentes de navegador", 06 "Los agentes de navegador de hoy", 07 "Agentes de uso del ordenador", 08 "Los agentes de uso del ordenador de hoy", 09 "Agentes de código", 10 "Los agentes de código de hoy", 11 "Orquestación y subagentes", 12 "Los subagentes en los agentes de hoy", 13 "Cuando el bucle falla", 14 "Tareas largas", 15 "Crea la guía de El Bestiario" (`practica`), 16 "Sin plan de pago: haz tú de orquestador" (`practica`, opcional) y 17 "Repaso"

#### Scenario: Concepto y herramienta por tipo de agente
- **WHEN** el módulo presenta un tipo de agente o los subagentes, en las lecciones 05 a 12
- **THEN** la lección impar lo explica como concepto, con `tipo: teoria` y `volatilidad: estable`, sin depender de un producto concreto, y la lección par siguiente muestra cómo se usa hoy en al menos dos productos de proveedores distintos, con `tipo: herramienta`, `volatilidad: volatil` y la lección de concepto en sus `prerrequisitos`

#### Scenario: Lecciones de concepto sin producto
- **WHEN** una lección del módulo no es de herramienta
- **THEN** es `volatilidad: estable`, no depende de un producto concreto y, si necesita uno como ejemplo, enlaza la lección de herramienta correspondiente

#### Scenario: Reconocer un bucle atascado
- **WHEN** el alumno llega a la lección "Cuando el bucle falla"
- **THEN** encuentra las señales que indican que un agente se ha atascado o ha dado por buena una tarea sin terminarla, con un ejemplo de cada una, y qué hacer como usuario en cada caso: reformular, acotar, dar más contexto o detenerlo

#### Scenario: Sin repetir los Módulos 1 a 3
- **WHEN** una lección del módulo necesita las herramientas de un *chatbot*, la investigación profunda, las tareas programadas, las piezas de un *prompt* o la biblioteca de *prompts*
- **THEN** enlaza la lección del Módulo 1, 2 o 3 que lo explica en lugar de volver a explicarlo

#### Scenario: Guía del mundo en la práctica
- **WHEN** el alumno genera la guía del mundo en la práctica
- **THEN** el agente sigue la plantilla de la guía de `proyectos/el-bestiario/`, trabaja a partir del canon y de las fichas de criatura sin añadir criaturas que no estén en ellos, y el alumno identifica en lo que ha hecho el agente al menos una acción del bucle interno y una iteración del bucle externo

#### Scenario: Práctica con subagentes de pago
- **WHEN** el alumno hace la práctica "Crea la guía de El Bestiario"
- **THEN** la práctica explica cómo hacerla con un agente que tiene subagentes en un plan de pago y, si ningún producto con subagentes los ofrece en un plan gratuito, empieza con el aviso de plan de pago, que enlaza la lección opcional 16 como alternativa gratuita sin describirla dentro de la práctica

#### Scenario: Alternativa gratuita opcional
- **WHEN** el alumno sin plan de pago sigue la lección 16 "Sin plan de pago: haz tú de orquestador"
- **THEN** reparte el trabajo en varias conversaciones, una por región, y las integra en otra, haciendo él de orquestador; obtiene una guía que cumple el escenario "Guía del mundo en la práctica", y la lección explica qué se pierde frente a los subagentes y qué se aprende al hacer de orquestador

#### Scenario: Sin adelantar la construcción de agentes
- **WHEN** una lección del módulo toca cómo decide un agente, sus herramientas, su seguridad o la coordinación de varios agentes
- **THEN** lo trata desde el punto de vista del usuario y enlaza el módulo correspondiente de la Parte VI (Agentes; MCP y protocolos de agentes; Multiagente y automatización inteligente; Seguridad de sistemas de IA), sin explicar código ni API
