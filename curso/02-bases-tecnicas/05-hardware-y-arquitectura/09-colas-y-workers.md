---
id: 02-05-09
titulo: "Colas y workers"
parte: 02
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-05-08]
volatilidad: estable
revisado: 2026-12
---

# Colas y workers

## Qué vas a aprender

- Qué es una cola de trabajos y por qué desacopla a quien pide un trabajo de quien lo hace.
- Qué es un *worker* y cómo varios *workers* reparten el trabajo.
- Cómo se gestionan los fallos con reintentos y con una cola de trabajos fallidos.

## La idea clave

Cuando llegan más trabajos de los que el modelo puede atender a la vez, no los rechazas ni haces esperar
a quien los pide: los apuntas en una **cola**. Unos programas, los ***workers***, van sacando trabajos de
la cola y haciéndolos, cada uno a su ritmo. Si un trabajo falla, vuelve a la cola para reintentarlo; si
falla demasiadas veces, se aparta para que alguien lo revise. Quien pide y quien hace ya no dependen el
uno del otro, y para hacer más trabajo basta con añadir *workers*.

## Explicación

### El problema

Una aplicación recibe peticiones que necesitan un LLM: resumir un documento, clasificar un correo. Si
cada petición llama al modelo directamente y espera, aparecen tres problemas:

- **Los picos.** Si llegan 500 peticiones de golpe y el modelo atiende 10 a la vez, las demás fallan o se
  quedan colgadas.
- **Los fallos.** Si el proveedor devuelve un error temporal, como los 503 que viste en algunas prácticas,
  la petición se pierde, a menos que alguien la repita.
- **El acoplamiento.** Quien pide el trabajo tiene que esperar a que termine, aunque no necesite el
  resultado en ese momento.

### Cola y *workers*

Una **[cola](../../glosario.md#c)** es una lista de trabajos pendientes, en orden de llegada. Quien pide
un trabajo lo añade a la cola y sigue con lo suyo. Un **[*worker*](../../glosario.md#w)** es un programa
que repite siempre lo mismo: saca el siguiente trabajo de la cola, lo hace y guarda el resultado.

```mermaid
flowchart LR
    app["Aplicación"] -- "añade trabajos" --> cola[("Cola")]
    cola --> w1["Worker 1"]
    cola --> w2["Worker 2"]
    cola --> w3["Worker 3"]
    w1 & w2 & w3 -- "llaman" --> llm["LLM"]
    w1 & w2 & w3 -- "guardan" --> res[("Resultados")]
    w1 & w2 & w3 -. "fallo: reintento" .-> cola
    w1 & w2 & w3 -. "falla demasiadas veces" .-> dlq[("Trabajos fallidos")]
```

Esta forma de organizarlo tiene tres ventajas:

- **Absorbe los picos.** Si llegan 500 trabajos de golpe, la cola crece y los *workers* la vacían a su
  ritmo. Nada se pierde; solo se tarda más.
- **Escala con facilidad.** Para hacer más trabajo, arrancas más *workers*. Para no saturar al proveedor,
  limitas cuántos hay.
- **Desacopla.** La aplicación no sabe qué *worker* hará el trabajo ni cuándo, y los *workers* no saben
  quién lo pidió. Puedes cambiar unos sin tocar los otros.

Es la pieza natural del trabajo por lotes de la lección anterior, y también sirve en tiempo real cuando
el trabajo tarda: la aplicación responde "recibido" y avisa cuando el resultado está listo.

### Reintentos y trabajos fallidos

Un *worker* que falla no debe perder el trabajo. Lo habitual es:

1. **Reintentar** los fallos temporales, como un error de red o un 503, devolviendo el trabajo a la cola.
   Entre intento e intento se espera cada vez más, para no insistir sobre un servicio caído.
2. **Apartar** el trabajo cuando falla demasiadas veces, en una **cola de trabajos fallidos**, para que
   alguien vea qué pasa. Un trabajo que falla siempre, por ejemplo porque el documento está mal, no debe
   bloquear a los demás reintentándose sin fin.

Hay un detalle importante: si un trabajo puede repetirse, hacerlo dos veces no debe causar daño. Si un
*worker* envía un correo y falla justo después, el reintento enviará otro. Los trabajos se diseñan para
que repetirlos dé el mismo resultado.

### Un ejemplo en Python

El programa
[`queue_workers.py`](../../../codigo/02-bases-tecnicas/05-hardware-y-arquitectura/09-colas-y-workers/queue_workers.py)
mete en una cola nueve criaturas de *El Bestiario*, y tres *workers* piden su descripción a un LLM
simulado: tarda 0,2 segundos y falla el 30 % de las veces. Desde `codigo/`:

```bash
uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/09-colas-y-workers/queue_workers.py
```

```text
worker 1: hidra falló (intento 1), vuelve a la cola
worker 2: harpías hecho
worker 3: quimera hecho
worker 1: basilisco hecho
worker 3: troles hecho
worker 2: draugr falló (intento 1), vuelve a la cola
worker 1: lindworm falló (intento 1), vuelve a la cola
worker 2: trasgu hecho
worker 3: cuélebre falló (intento 1), vuelve a la cola
worker 3: lindworm falló (intento 2), vuelve a la cola
worker 1: hidra hecho
worker 2: draugr hecho
worker 1: lindworm hecho
worker 3: cuélebre hecho

Hechos: 9. Apartados: 0. Workers: 3. Tiempo: 1.0 s
```

El lindworm falló dos veces y salió a la tercera; si hubiera fallado tres, se habría apartado. Con
`--workers 1`, el mismo trabajo tardó 2,8 segundos. El orden de las líneas puede cambiar de una ejecución a
otra, porque los *workers* trabajan a la vez. Usa la cola de la biblioteca estándar de Python y varios
hilos de un mismo programa: sirve para entender la idea y para trabajos sencillos.

### Colas de verdad

En producción, la cola es un servicio aparte, para que los trabajos no se pierdan si un programa se cae
y para que los *workers* puedan estar en otros equipos. Hay servicios de colas en todas las nubes y
programas que puedes instalar tú. Una versión más potente de la idea, en la que los mensajes se
guardan y se pueden volver a leer, son las plataformas de *streaming* como Kafka, que verás en la
Parte III, en [*Streaming* con Kafka](../../03-datos/03-streaming-con-kafka/README.md). Y cuando los
trabajos los hacen agentes que se reparten tareas, la Parte VI lo trata en
[Multiagente y automatización inteligente](../../06-construir-aplicaciones/12-multiagente-y-automatizacion-inteligente/README.md).

## Ejemplos

### En el proyecto conductor

Generar una descripción para cada criatura de Confluencia con el modelo local del Módulo 4 llevaría más
de un minuto por criatura. Con una cola y un *worker*, lanzas el trabajo y sigues con lo tuyo. Con el
modelo local no ganarías nada añadiendo *workers*, porque la CPU ya va al límite con uno; con un proveedor
en la nube, tres o cuatro *workers* terminarían varias veces antes.

### En el mundo real

Un despacho de abogados sube cada día cientos de contratos escaneados. Cada contrato entra en una cola, y
unos *workers* lo leen, lo resumen con un LLM y extraen las fechas clave. Cuando el proveedor tiene una
caída de media hora, los trabajos se acumulan en la cola y se reintentan; al volver el servicio, los
*workers* los terminan sin que nadie haga nada. Los tres contratos que fallan siempre, porque el escaneo
es ilegible, acaban en la cola de fallidos y los revisa una persona.

### Contraejemplo o caso límite

Una cola no ayuda si el trabajo es rápido y alguien espera la respuesta. Si el chatbot de una web pone
cada mensaje en una cola, la persona espera lo mismo o más, y el sistema es más complicado. Usa una cola
cuando el trabajo tarda, cuando llega a picos o cuando puede fallar; para una pregunta y una respuesta
inmediata, una llamada directa basta.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa una cola cuando llegan más trabajos de los que puedes atender a la vez, o a picos.
- Úsala cuando los trabajos tardan y quien los pide no necesita esperar.
- Pon reintentos para los fallos temporales y una cola de fallidos para los que no se arreglan solos.

**Cuándo no:**

- No la uses para peticiones rápidas en las que alguien espera la respuesta.
- No reintentes sin límite: un trabajo que falla siempre bloquea a los demás.

## Resumen

- Una cola guarda los trabajos pendientes; los *workers* los sacan y los hacen.
- La cola absorbe los picos, permite escalar con más *workers* y desacopla a quien pide de quien hace.
- Los fallos temporales se reintentan; los que fallan demasiadas veces se apartan en una cola de
  fallidos.
- Un trabajo que puede repetirse debe dar el mismo resultado si se hace dos veces.
- En producción, la cola es un servicio aparte, para no perder trabajos.

## Siguiente lección

[Local o en la nube](10-local-o-en-la-nube.md)
