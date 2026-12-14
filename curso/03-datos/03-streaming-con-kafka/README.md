# Módulo 3. Streaming con Kafka

[Parte III. Datos](../README.md)

## Qué vas a conseguir

Al terminar este módulo, sabes cuándo un sistema de IA necesita datos en tiempo real.

## Temas

En este módulo verás el procesamiento por lotes frente al *streaming*, los eventos y el registro de solo anexado, la diferencia entre una cola y un registro, la arquitectura de Kafka (*brokers*, *topics*, particiones, réplicas y KRaft), los productores y los grupos de consumidores, el tiempo de evento, las ventanas y la marca de agua, las entregas repetidas y el desorden, Spark Structured Streaming, las plataformas de *streaming* que se usan hoy y los casos de uso del *streaming* en los sistemas de IA. Ejecutarás Kafka en tu equipo con Docker y, si quieres, el plan gratuito de un Kafka en la nube.

## Términos clave

Estos son algunos de los términos más importantes del módulo. Los tienes todos en el
[glosario](../../glosario.md).

- [*Streaming*](../../glosario.md#s), [evento](../../glosario.md#e) y [registro de solo anexado](../../glosario.md#r)
- [Kafka](../../glosario.md#k), [*broker*](../../glosario.md#b), [*topic*](../../glosario.md#t), [partición](../../glosario.md#p) y [*offset*](../../glosario.md#o)
- [Réplica](../../glosario.md#r), [líder](../../glosario.md#l) y [KRaft](../../glosario.md#k)
- [Productor](../../glosario.md#p), [consumidor](../../glosario.md#c), [grupo de consumidores](../../glosario.md#g), [reequilibrio](../../glosario.md#r) y [retraso del consumidor](../../glosario.md#r)
- [Tiempo de evento](../../glosario.md#t), [tiempo de proceso](../../glosario.md#t), [ventana](../../glosario.md#v) y [marca de agua](../../glosario.md#m)
- [Garantía de entrega](../../glosario.md#g) y [*topic* compactado](../../glosario.md#t)
- [Cola de mensajes](../../glosario.md#c), [RabbitMQ](../../glosario.md#r) y [característica](../../glosario.md#c)

## Práctica

Al completar la práctica del módulo, envías a Kafka un día de partidas de *El Bestiario* como si se jugara en directo. Un consumidor en Python mantiene las características de cada grupo de jugadores en un *topic* compactado, para el recomendador de la Parte IV, y un trabajo de Spark Structured Streaming avisa cuando una criatura se desequilibra, comparando cada hora con el historial de grupos del Módulo 2. Al final compruebas que el flujo da lo mismo que un cálculo por lotes. Puedes llevar el productor y las características a un Kafka gratuito en la nube.

## Lecciones

### El problema

1. [Lotes y flujos](01-lotes-y-flujos.md)
2. [Eventos y el registro de solo anexado](02-eventos-y-el-registro-de-solo-anexado.md)

### Kafka

3. [La arquitectura de Kafka](03-la-arquitectura-de-kafka.md)
4. [Kafka en tu equipo](04-kafka-en-tu-equipo.md)
5. [Productores](05-productores.md)
6. [Consumidores y grupos de consumidores](06-consumidores-y-grupos-de-consumidores.md)

### Procesar el flujo

7. [El tiempo, las ventanas y el estado](07-el-tiempo-las-ventanas-y-el-estado.md)
8. [Entregas repetidas y desorden](08-entregas-repetidas-y-desorden.md)
9. [Spark Structured Streaming](09-spark-structured-streaming.md)
10. [Las plataformas de streaming hoy](10-las-plataformas-de-streaming-hoy.md)
11. [El streaming en los sistemas de IA](11-el-streaming-en-los-sistemas-de-ia.md)

### Práctica y repaso

12. [Características y alertas en tiempo real](12-caracteristicas-y-alertas-en-tiempo-real.md)
13. [Repaso](13-repaso.md)

## Después de este módulo

Este módulo trata el *streaming* de datos y menciona otros temas sin desarrollarlos. Las cuentas de la nube y los Kafka gestionados de pago se ven en el [Módulo 4, Cloud para IA](../04-cloud-para-ia/README.md); el registro de esquemas y su evolución, en el [Módulo 5, Gobierno del dato](../05-gobierno-del-dato/README.md). El recomendador que usa las características de la práctica se construye en [Sistemas de recomendación](../../04-fundamentos-ml/03-sistemas-de-recomendacion/README.md), en la Parte IV. Una práctica con una cola de mensajes real, que reparte llamadas a un LLM entre *workers*, llega en la Parte VI, como la ingesta continua de documentos en [RAG: ingesta y recuperación](../../06-construir-aplicaciones/05-rag-ingesta-y-recuperacion/README.md). El servicio de modelos, los almacenes de características y la detección de deriva en producción están en la Parte VII, en [MLOps y LLMOps](../../07-produccion-negocio/01-mlops-y-llmops/README.md) y [Observabilidad](../../07-produccion-negocio/03-observabilidad/README.md). El *streaming* de las respuestas de un LLM, que comparte nombre pero es otra cosa, se ve en la Parte V y en [Rendimiento y coste](../../07-produccion-negocio/04-rendimiento-y-coste/README.md).

## Código

El código del módulo está en [`codigo/03-datos/03-streaming-con-kafka/`](../../../codigo/03-datos/03-streaming-con-kafka/):

- [`04-kafka-en-tu-equipo/`](../../../codigo/03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo/): El `compose.yaml` con Kafka y los perfiles opcionales (Spark con el conector de Kafka, un clúster de tres *brokers*, la interfaz web y RabbitMQ), el `Dockerfile` de Spark y el primer mensaje desde Python.
- [`05-productores/`](../../../codigo/03-datos/03-streaming-con-kafka/05-productores/): Con clave y sin clave, las confirmaciones, los lotes y el productor idempotente, medidos.
- [`06-consumidores-y-grupos-de-consumidores/`](../../../codigo/03-datos/03-streaming-con-kafka/06-consumidores-y-grupos-de-consumidores/): Tres consumidores en un grupo, sus reequilibrios con los dos protocolos y el retraso.
- [`07-el-tiempo-las-ventanas-y-el-estado/`](../../../codigo/03-datos/03-streaming-con-kafka/07-el-tiempo-las-ventanas-y-el-estado/): Ventanas por hora con marca de agua, escritas a mano, por tiempo de evento y de proceso.
- [`08-entregas-repetidas-y-desorden/`](../../../codigo/03-datos/03-streaming-con-kafka/08-entregas-repetidas-y-desorden/): Un consumidor que se cae y tres formas de contar: sumar, quitar repetidos y escribir de forma idempotente.
- [`09-spark-structured-streaming/`](../../../codigo/03-datos/03-streaming-con-kafka/09-spark-structured-streaming/): Las mismas ventanas con Spark, en flujo o hasta el final.
- [`10-las-plataformas-de-streaming-hoy/`](../../../codigo/03-datos/03-streaming-con-kafka/10-las-plataformas-de-streaming-hoy/): Los mismos mensajes en una cola de RabbitMQ y en un *topic* de Kafka.
- [`11-el-streaming-en-los-sistemas-de-ia/`](../../../codigo/03-datos/03-streaming-con-kafka/11-el-streaming-en-los-sistemas-de-ia/): Cuántas decisiones cambian con características por lotes, y la latencia real del flujo.
- [`12-caracteristicas-y-alertas-en-tiempo-real/`](../../../codigo/03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/): La preparación, el consumidor de características, las alertas de Spark, la comprobación y la referencia.

El código compartido está en [`codigo/comun/`](../../../codigo/comun/): el productor que reproduce un día de partidas como un flujo (`flujo.py`), el cálculo de las características, igual en flujo y por lotes (`caracteristicas.py`), y la conexión con Kafka, en tu equipo o en la nube (`kafka.py`). Los programas de Spark y sus pruebas se ejecutan en el contenedor de la lección 04. Cómo hacerlo está en el [`README.md` de `codigo/`](../../../codigo/README.md).

---

Anterior: [Módulo 2. Big Data con Hadoop y Spark](../02-big-data-hadoop-y-spark/README.md) · Siguiente: [Módulo 4. Cloud para IA](../04-cloud-para-ia/README.md)
