# Spec Delta

## MODIFIED Requirements

### Requirement: Módulo Streaming con Kafka
El módulo SHALL cubrir el procesamiento por lotes frente a *streaming*, Kafka (*topics*, particiones, productores, consumidores y sus grupos), el tiempo, las ventanas y el estado, las entregas repetidas, el procesamiento con un motor de *streaming* y los casos de uso de *streaming* en sistemas de IA. SHALL presentar las plataformas de *streaming* del sector, de código abierto y gestionadas.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe cuándo un sistema de IA necesita datos en tiempo real

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** produce y consume un flujo de eventos de combate de *El Bestiario* en tiempo real

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Lotes y flujos", 02 "Eventos y el registro de solo anexado", 03 "La arquitectura de Kafka", 04 "Kafka en tu equipo" (`herramienta`), 05 "Productores", 06 "Consumidores y grupos de consumidores", 07 "El tiempo, las ventanas y el estado", 08 "Entregas repetidas y desorden", 09 "Spark Structured Streaming", 10 "Las plataformas de streaming hoy" (`herramienta`), 11 "El streaming en los sistemas de IA", 12 "Características y alertas en tiempo real" (`practica`) y 13 "Repaso"

#### Scenario: Kafka sin instalar Java
- **WHEN** el alumno sigue "Kafka en tu equipo"
- **THEN** ejecuta un *broker* de Kafka en un contenedor con la versión fijada, igual en Windows, macOS y Linux, sin instalar Java en su equipo; la lección dice cuánta memoria y disco necesita, explica cómo instalar Kafka sin Docker sin guiarlo paso a paso, y crea, escribe y lee un *topic* desde la consola

#### Scenario: Reparto en particiones visible
- **WHEN** una lección explica cómo Kafka reparte los mensajes en particiones y los consumidores de un grupo se reparten las particiones
- **THEN** el alumno lo ve en su equipo con una ejecución real: qué partición recibe cada clave, qué consumidor lee cada partición, qué pasa al añadir o quitar un consumidor y cuánto retraso acumula cada uno

#### Scenario: Procesar primero a mano
- **WHEN** el módulo explica las ventanas, el estado y el tiempo de evento
- **THEN** el alumno los programa primero en un consumidor en Python, sin motor de *streaming*, y después hace lo mismo con Spark Structured Streaming, reutilizando el contenedor de Spark del Módulo 2, y compara los dos

#### Scenario: Entregas repetidas y desorden
- **WHEN** el alumno llega a "Entregas repetidas y desorden"
- **THEN** ve en su equipo que un consumidor que se reinicia puede procesar dos veces el mismo evento y que los eventos llegan desordenados, y aplica la deduplicación por identificador, las operaciones idempotentes y un margen para los eventos tardíos

#### Scenario: Cola frente a registro
- **WHEN** el alumno llega a "Eventos y el registro de solo anexado"
- **THEN** distingue una cola de mensajes de un registro de solo anexado y se lleva un criterio para elegir: la cola para repartir trabajos entre *workers*, con reintentos, prioridades y mensajes apartados; el registro para releer eventos, tener consumidores independientes y conservar el historial

#### Scenario: Una cola real como contraste
- **WHEN** el alumno lee "Las plataformas de streaming hoy"
- **THEN** encuentra RabbitMQ entre las plataformas de mensajería, y puede levantarlo en Docker de forma opcional para ver que un mensaje confirmado desaparece de la cola, mientras que en Kafka sigue disponible para otro grupo de consumidores

#### Scenario: Concepto y herramienta
- **WHEN** el módulo necesita productos concretos de *streaming*, con sus versiones, licencias, planes o precios
- **THEN** los da en "Kafka en tu equipo" o en "Las plataformas de streaming hoy", con `volatilidad: volatil`, y las lecciones de concepto explican la idea sin depender de un producto y enlazan esas lecciones

#### Scenario: Panorama de plataformas
- **WHEN** el alumno lee "Las plataformas de streaming hoy"
- **THEN** encuentra:
  - los tipos de plataforma de mensajería y de motor de procesamiento de flujos, y para qué sirve cada uno;
  - varias opciones de código abierto y varios servicios gestionados, con su licencia y su forma de pago;
  - cómo se instala o se contrata cada uno y cómo se usa;
  - la fecha en que se comprobaron los datos, en fuentes oficiales.

#### Scenario: Criterio de elección de las herramientas
- **WHEN** una lección de herramientas del módulo elige qué herramienta de código abierto explica a fondo
- **THEN** elige la más pedida en las ofertas de empleo entre las que funcionan en un portátil de 8 GB de RAM, y la ficha de la lección anota las fuentes de demanda consultadas y su fecha

#### Scenario: Camino en la nube condicionado
- **WHEN** un servicio gestionado de Kafka se puede usar gratis y sin dar una tarjeta, comprobado en sus fuentes oficiales al redactar el módulo
- **THEN** la práctica lo ofrece guiado como camino paralelo para la parte en Python, junto al camino local, y dice qué cuenta hay que crear, qué límites y condiciones de uso tiene y cómo borrar lo creado; si ninguno cumple, la práctica es solo local y la lección de herramientas los describe sin crear cuenta

#### Scenario: Flujo de partidas reproducible
- **WHEN** el alumno envía a Kafka los eventos de partidas de un día
- **THEN** salen de los mismos registros sintéticos del Módulo 2, a una velocidad que puede elegir, con un desorden y unas repeticiones controlados por una semilla, y con la opción de desequilibrar una criatura a partir de una hora fija; ningún evento identifica a una persona real

#### Scenario: Características y alertas en tiempo real
- **WHEN** el alumno hace "Características y alertas en tiempo real"
- **THEN** calcula, mientras llegan los eventos, las características de cada grupo de jugadores y las publica en Kafka, y recibe una alerta cuando la tasa de victorias de una criatura se desvía de su valor habitual

#### Scenario: Resultados comprobables
- **WHEN** termina la práctica del módulo
- **THEN** el alumno comprueba que las características calculadas sobre el flujo coinciden con las mismas calculadas por lotes sobre el mismo día, aunque los eventos hayan llegado desordenados o repetidos, y que la alerta salta para la criatura desequilibrada y no para las demás

#### Scenario: Cuándo no hace falta streaming
- **WHEN** el alumno llega a "El streaming en los sistemas de IA"
- **THEN** conoce casos de uso de *streaming* en sistemas de IA, distingue el *streaming* de datos del *streaming* de las respuestas de un LLM, y se lleva reglas para decidir entre un flujo, un lote frecuente o un lote diario según la latencia que necesita la decisión, el volumen y el coste de operarlo

#### Scenario: Límites con el resto del curso
- **WHEN** una lección del módulo toca las colas de trabajos, los *pipelines* por lotes, Spark, las cuentas de la nube, el gobierno de los esquemas, el entrenamiento o el servicio de modelos, o la detección de deriva en producción
- **THEN** da la idea general y enlaza el lugar que lo desarrolla: la Parte II, Módulo 5, los Módulos 1, 2, 4 o 5 de esta parte, la Parte IV o la Parte VII
