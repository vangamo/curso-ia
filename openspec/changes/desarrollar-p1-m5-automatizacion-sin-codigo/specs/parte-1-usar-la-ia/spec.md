# Spec Delta

## MODIFIED Requirements

### Requirement: Módulo Automatización sin código
El módulo SHALL cubrir los conceptos de disparador, paso y acción; plataformas de flujos sin código de varios proveedores; la inclusión de un paso con LLM; el manejo de errores básico y el punto de control humano.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe identificar tareas repetitivas automatizables con IA

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** tiene funcionando una automatización con un paso de LLM aplicada a su vida o a su trabajo

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Qué tareas se pueden automatizar", 02 "Disparadores, pasos y acciones", 03 "Plataformas de flujos", 04 "Las plataformas de flujos de hoy", 05 "Un paso con LLM", 06 "El paso con LLM en las plataformas de hoy", 07 "Cuando el flujo falla", 08 "El punto de control humano en un flujo", 09 "Crea tu automatización" (`practica`) y 10 "Repaso"

#### Scenario: Reconocer una tarea automatizable
- **WHEN** el alumno llega a la lección "Qué tareas se pueden automatizar"
- **THEN** encuentra criterios para decidir si una tarea se puede automatizar con IA (se repite, empieza con un suceso reconocible, sigue pasos que se pueden escribir, trabaja con datos digitales y tolera un error que alguien revisa), con un ejemplo que los cumple y otro que no, y la diferencia entre una automatización, una tarea programada y un agente, enlazando las lecciones de los Módulos 2 y 4 que los explican

#### Scenario: Concepto y herramienta en las plataformas y el paso con LLM
- **WHEN** el módulo presenta las plataformas de flujos o el paso con LLM, en las lecciones 03 a 06
- **THEN** la lección impar lo explica como concepto, con `tipo: teoria` y `volatilidad: estable`, sin depender de un producto concreto, y la lección par siguiente muestra cómo se usa hoy en al menos dos plataformas de proveedores distintos, una de ellas europea si la hay, con `tipo: herramienta`, `volatilidad: volatil`, el plan gratuito y sus límites, y la lección de concepto en sus `prerrequisitos`

#### Scenario: Lecciones de concepto sin producto
- **WHEN** una lección del módulo no es de herramienta
- **THEN** es `volatilidad: estable`, no depende de un producto concreto y, si necesita uno como ejemplo, enlaza la lección de herramienta correspondiente

#### Scenario: Salida del LLM que el flujo puede usar
- **WHEN** una lección o la práctica configura un paso con LLM
- **THEN** el *prompt* del paso pide una salida con un formato fijo, como campos con nombre o una lista cerrada de categorías, enlazando la lección de formato de salida del Módulo 3, y el flujo comprueba esa salida antes de usarla en la acción siguiente

#### Scenario: Manejo de errores básico
- **WHEN** el alumno llega a la lección "Cuando el flujo falla"
- **THEN** encuentra los fallos habituales de un flujo (un disparador que no salta, una aplicación conectada que falla, un paso con LLM que responde fuera del formato o se equivoca, un límite del plan agotado), cómo los muestra el historial de ejecuciones y qué hacer en cada caso: avisos, reintentos, una ruta alternativa o pasar el caso a una persona

#### Scenario: Punto de control humano en un flujo
- **WHEN** un flujo del módulo toma una decisión con un paso de LLM que afecta a otras personas o que no se puede deshacer, como enviar un mensaje, publicar o borrar
- **THEN** incluye un punto de control humano antes de la acción, y la lección 08 explica dónde ponerlo y cuándo se puede quitar, enlazando el término del glosario sin redefinirlo

#### Scenario: Práctica con plan gratuito
- **WHEN** el alumno hace la práctica "Crea tu automatización"
- **THEN** la construye en una plataforma cuyo plan gratuito admite un disparador, un paso con LLM y al menos una acción; si al redactar ninguna lo admite, la práctica empieza con el aviso de plan de pago y describe la alternativa gratuita más cercana, según la regla de servicios de pago de la guía de estilo

#### Scenario: Práctica sobre una tarea propia
- **WHEN** el alumno empieza la práctica
- **THEN** elige una tarea de su vida o de su trabajo que cumple los criterios de la lección 01 y dibuja el flujo antes de construirlo; si no tiene una tarea propia a mano, construye el flujo de propuestas de criatura de *El Bestiario* que usan las lecciones como ejemplo

#### Scenario: Datos que pasan por el flujo
- **WHEN** una lección o la práctica conecta una cuenta personal o de trabajo a una plataforma, o envía datos a un paso con LLM
- **THEN** dice qué datos salen hacia qué servicio, recomienda empezar con datos de prueba o que no sean sensibles y enlaza el Módulo 6 para los criterios de privacidad

#### Scenario: Sin repetir los Módulos 2 a 4
- **WHEN** una lección del módulo necesita las tareas programadas, las piezas de un *prompt*, la biblioteca de *prompts*, el agente o el punto de control humano
- **THEN** enlaza la lección del Módulo 2, 3 o 4 que lo explica en lugar de volver a explicarlo

#### Scenario: Sin adelantar la Parte VI
- **WHEN** una lección del módulo toca los agentes dentro de un flujo, las credenciales o la automatización de procesos de negocio a gran escala
- **THEN** lo trata desde el punto de vista del usuario y enlaza el módulo correspondiente de la Parte VI (Agentes; Multiagente y automatización inteligente; Seguridad de sistemas de IA), sin explicar código ni API
