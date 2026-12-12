---
id: 01-02-05
titulo: 'Memoria entre conversaciones'
parte: 01
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-06, 01-02-03]
volatilidad: estable
revisado: 2026-12
---

# Memoria entre conversaciones

## Qué vas a aprender

- Qué es la memoria de un *chatbot* y en qué se diferencia de la ventana de contexto.
- Cómo funciona vista desde fuera: qué se guarda, cuándo y cómo se usa.
- Cuándo te conviene tenerla activada, cuándo apagarla y cómo controlar lo que recuerda.

## La idea clave

La **[memoria](../../glosario.md#m)** de un *chatbot* guarda datos sobre ti sacados de tus
conversaciones y los añade al contexto de las conversaciones nuevas. El modelo no recuerda nada por
sí mismo: es el producto el que toma notas y se las vuelve a dar.

## Explicación

### El modelo no recuerda: el producto toma notas

En la lección [La ventana de contexto](../01-que-es-la-ia-hoy/06-la-ventana-de-contexto.md) del
Módulo 1 viste que el modelo solo tiene en cuenta lo que cabe en su ventana de contexto, y que una
conversación nueva empieza de cero. Es una limitación del modelo, y la memoria no la cambia.

Lo que hace la memoria es rodearla. El *chatbot* guarda, fuera del modelo, notas sobre ti: que eres
profesora, que prefieres las respuestas en tablas, que estás preparando una mudanza a Valencia.
Cuando abres una conversación nueva, añade esas notas al contexto junto a tu mensaje, igual que hace
con las [instrucciones personalizadas](03-instrucciones-personalizadas.md). El modelo las lee como
si se las hubieras escrito tú, y por eso parece que se acuerda.

### Memoria e instrucciones: parecidas, pero no iguales

Las dos llegan al modelo de la misma forma, pero se diferencian en quién escribe:

| Rasgo             | Instrucciones personalizadas                   | Memoria                                                    |
| ----------------- | ---------------------------------------------- | ---------------------------------------------------------- |
| Quién las escribe | Tú, a propósito                                | El *chatbot*, a partir de lo que hablas                     |
| Qué contienen     | Cómo quieres que responda                      | Hechos sobre ti y sobre tu trabajo                          |
| Cuándo cambian    | Cuando las editas                              | Cada vez que el *chatbot* decide que algo merece recordarse |
| Cómo las revisas  | Las lees en los ajustes                        | Tienes que ir a buscarlas, y no siempre se ven todas         |

Esa diferencia lo explica casi todo: la memoria es cómoda porque no tienes que escribir nada, y es
delicada porque guarda cosas sin que se lo pidas.

### Dos formas de recordar

Los productos combinan dos mecanismos, visto desde fuera:

1. **Notas guardadas.** El *chatbot* escribe frases breves sobre ti, como "trabaja en una gestoría"
   o "su hija se llama Lucía", y las añade a cada conversación. Suelen poder verse y borrarse una a
   una. A veces las guarda solo, y a veces porque se lo pides: "recuerda que...".
2. **Consulta del historial.** En lugar de tomar notas, el *chatbot* busca en tus conversaciones
   anteriores lo que venga al caso y trae los fragmentos útiles. Es más amplia, pero menos
   previsible: no sabes de antemano qué va a encontrar.

En los dos casos, lo recordado ocupa sitio en el contexto. Y en los dos, el *chatbot* puede
equivocarse: recordar algo que ya no es cierto o mezclar datos de temas distintos.

### Los controles que conviene conocer

Cualquier producto con memoria ofrece, con nombres distintos, estos controles:

- **Ver lo que recuerda** y borrar notas concretas.
- **Apagar la memoria**, del todo o solo la consulta del historial.
- **[Conversaciones temporales](../../glosario.md#c)** o de incógnito, que no se guardan en el historial ni crean
  recuerdos. Sirven para una consulta que no quieres que influya en las siguientes.
- **Memoria separada por proyecto**, en algunos productos, para que lo de un tema no se cuele en otro.

Un detalle importante: borrar una conversación no siempre borra lo que el *chatbot* recordó de ella.
Si quieres que olvide algo, bórralo de la memoria, no solo del historial.

### Memoria y privacidad

La memoria convierte tus conversaciones en un perfil sobre ti. Eso tiene consecuencias: si cuentas
algo personal en una conversación, puede aparecer semanas después en otra, y según el servicio y el
plan esos datos pueden usarse para mejorar los modelos. Qué información no compartir y cómo
protegerla lo verás en el [Módulo 6](../06-uso-responsable/01-que-no-compartir-con-un-asistente.md). Aquí basta con una regla:
antes de contar algo, piensa si te importaría que el *chatbot* lo recordara.

## Ejemplos

### En el proyecto conductor

Mientras trabajas en _El Bestiario_ le cuentas a un *chatbot* que en tu versión del mundo el
basilisco vive en Las Brañas, no en Las Islas Áureas. Semanas después, en una conversación sobre
mitología griega real, el *chatbot* te dice que el basilisco es una criatura asturiana. La memoria ha
mezclado tu mundo inventado con la mitología de verdad. Con la memoria separada por proyecto, o
trabajando el canon dentro de su proyecto, no habría pasado.

### En el mundo real

Un autónomo usa el mismo *chatbot* para sus facturas desde hace meses. Gracias a la memoria, ya no
tiene que explicar que está en el régimen de estimación directa ni que factura con IVA reducido: el
*chatbot* lo tiene en cuenta en cada consulta nueva. Cuando cambia de régimen, entra en la memoria y
corrige la nota, porque si no, seguiría usando la antigua.

### Contraejemplo o caso límite

Alguien pide en una conversación ideas para el regalo sorpresa de su pareja. Días después, comparte
la pantalla con su pareja para enseñarle cómo usa el *chatbot* y este propone "incluir algo
relacionado con el regalo que estás preparando". Para una consulta así, una conversación temporal
habría evitado el recuerdo.

## Pruébalo

Calcula unos 5 minutos, de nuevo sobre papel.

1. Piensa en tres cosas que te gustaría que un *chatbot* recordara de ti siempre.
2. Piensa en tres cosas que nunca querrías que recordara.
3. Decide: ¿las primeras irían mejor en la memoria o en las instrucciones personalizadas? En la
   lección siguiente verás dónde se controla cada una.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando usas el *chatbot* a menudo para temas relacionados y te cansa repetir tu situación.
- Cuando revisas de vez en cuando lo que recuerda y corriges lo que ha cambiado.
- Cuando el producto te deja separarla por proyecto y trabajas con temas que no deben mezclarse.

**Cuándo no:**

- Para consultas sensibles o puntuales: usa una conversación temporal.
- Si compartes la cuenta o la pantalla con otras personas.
- Si necesitas que cada respuesta dependa solo de lo que le das en esa conversación, por ejemplo al
  comparar *chatbots* o al comprobar un documento: la memoria añade contexto que no controlas.

## Resumen

- El modelo no recuerda entre conversaciones: el producto guarda notas y las añade al contexto.
- La memoria se parece a las instrucciones personalizadas, pero la escribe el *chatbot*, no tú.
- Puede funcionar con notas guardadas o consultando tu historial, y en ambos casos puede
  equivocarse.
- Conoce los controles: ver y borrar recuerdos, apagarla y usar conversaciones temporales.
- Borrar una conversación no siempre borra lo que se recordó de ella.

## Siguiente lección

[La memoria en los chatbots de hoy](06-la-memoria-en-los-chatbots-de-hoy.md)
