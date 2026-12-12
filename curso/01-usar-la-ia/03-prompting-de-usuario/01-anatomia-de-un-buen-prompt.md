---
id: 01-03-01
titulo: 'Anatomía de un buen prompt'
parte: 01
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Anatomía de un buen prompt

## Qué vas a aprender

- Por qué un *chatbot* responde mal a muchas peticiones, aunque el modelo sea bueno.
- Cuáles son las cinco piezas de un buen *prompt*: rol, tarea, contexto, ejemplos y formato.
- Cómo usarlas como lista de comprobación antes de enviar una petición.

## La idea clave

Un **[*prompt*](../../glosario.md#p)** es el texto con el que le pides algo a un modelo. Cuando la
respuesta es pobre, casi siempre es porque al *prompt* le falta alguna de sus cinco piezas: **[rol](../../glosario.md#r)**,
**tarea**, **[contexto](../../glosario.md#c)**, **ejemplos** y **formato**. No hace falta usarlas todas siempre, pero sí
saber cuál falta.

## Explicación

### Por qué un buen modelo da respuestas pobres

En el Módulo 1 viste que un modelo de lenguaje genera la continuación más probable del texto que
recibe. Si le escribes "hazme un resumen", no sabe de qué, para quién, con qué extensión ni con qué
fin. Rellena todo eso con lo más habitual, y lo más habitual es una respuesta genérica, correcta y
poco útil.

El modelo no puede preguntarte lo que necesita saber antes de responder, salvo que se lo pidas. Lo que
no está en el *prompt* lo inventa o lo supone. Por eso escribir un buen *prompt* consiste, sobre todo,
en **no dejar al modelo adivinando**.

### Las cinco piezas

| Pieza | Pregunta a la que responde | Ejemplo |
| --- | --- | --- |
| **Rol** | ¿Desde qué punto de vista o con qué experiencia debe responder? | "Actúa como editor de una revista de divulgación" |
| **Tarea** | ¿Qué tiene que hacer exactamente? | "Resume este artículo en un párrafo para el boletín" |
| **Contexto** | ¿Qué información necesita y no tiene? | El artículo, quién lee el boletín y para qué |
| **Ejemplos** | ¿Cómo es un resultado bueno? | Un resumen de un número anterior del boletín |
| **Formato** | ¿Qué forma tiene la respuesta? | "Un párrafo de 80 palabras como máximo, sin títulos" |

Las cinco piezas no son una fórmula que haya que escribir en orden ni con esas etiquetas. Son una
**lista de comprobación**. Un *prompt* de una línea puede tener las cinco, y uno de una página puede
tener solo dos.

Cada pieza tiene su propia lección en este módulo, porque cada una tiene criterios de uso y errores
propios:

- [Rol y tarea](02-rol-y-tarea.md): para quién habla el modelo y qué tiene que hacer.
- [Contexto](03-contexto.md): qué información dar y cómo separarla de las instrucciones.
- [Ejemplos](04-ejemplos.md): cuándo un ejemplo ayuda y cuándo hace que el modelo copie.
- [Formato de salida](05-formato-de-salida.md): cómo pedir tablas, listas o estructuras fijas.

### No todas las piezas pesan lo mismo

La **tarea** no puede faltar nunca: sin ella no hay petición. El **contexto** es la pieza que más
cambia el resultado, porque es lo único que el modelo no puede suponer. El **formato** es la más fácil
de olvidar y la más rápida de añadir. El **rol** y los **ejemplos** son opcionales: ayudan en unas
tareas y sobran en otras.

Una regla práctica: si tuvieras que encargar el trabajo a una persona competente que no te conoce y
que no puede hacerte preguntas, ¿qué le dirías? Lo que le dirías a ella es lo que le falta al
*prompt*.

### El *prompt* es más que tu mensaje

Lo que recibe el modelo no es solo lo que escribes en la caja de texto. También recibe la
conversación anterior, los documentos que has subido y las instrucciones que tengas guardadas, como
las [instrucciones personalizadas](../02-chatbots-y-asistentes/03-instrucciones-personalizadas.md) o
las de un [proyecto](../02-chatbots-y-asistentes/01-proyectos-organizar-el-trabajo-por-temas.md).
Todo eso forma parte del *prompt*.

En la práctica, eso significa que algunas piezas pueden estar ya puestas. Si tus instrucciones dicen
que respondas en castellano y sin emojis, no hace falta repetirlo. Si el documento ya está en el
proyecto, no hace falta pegarlo. Las piezas que cambian de una petición a otra, como la tarea, van en
el mensaje.

## Ejemplos

### En el proyecto conductor

Un *prompt* pobre para _El Bestiario_:

> Descríbeme un kappa.

El *chatbot* devuelve una descripción enciclopédica del kappa del folclore japonés, con datos de
muchas fuentes mezclados y sin relación con tu mundo de juego. El mismo *prompt* con las cinco piezas:

> Eres el redactor del bestiario de un mundo de rol de fantasía basado en mitologías de dominio
> público **(rol)**. Escribe la descripción del kappa para el bestiario **(tarea)**. El kappa vive en
> la región de las Islas del Alba, que procede del folclore japonés. Usa solo los rasgos tradicionales:
> es una criatura de los ríos con un hueco lleno de agua en la cabeza y, si el agua se derrama, pierde
> su fuerza **(contexto)**. Sigue el estilo de esta descripción del basilisco: "Serpiente pequeña con
> una mancha blanca en la cabeza, como una corona. Mata con la mirada…" **(ejemplo)**. Escribe un solo
> párrafo de tres o cuatro frases, sin títulos **(formato)**.

El resultado es más corto, encaja con el resto del bestiario y no añade rasgos de otras fuentes.

### En el mundo real

Una responsable de recursos humanos pide: "Escribe una oferta de empleo para un administrativo". El
*chatbot* devuelve una oferta genérica. Al revisar las piezas, ve que falta el contexto (empresa,
jornada, requisitos reales, salario) y el formato (el que usa su portal de empleo, con su longitud
máxima). Añade esas dos piezas y la oferta ya se puede publicar con pocos cambios.

### Contraejemplo o caso límite

Una persona pregunta "¿Cuál es la capital de Australia?". No necesita rol, ni contexto, ni ejemplos,
ni formato: la tarea basta. Añadir "Actúa como un experto en geografía y responde en una tabla" no
mejora la respuesta y la hace más larga. Las cinco piezas son para las peticiones en las que el
resultado depende de tu situación, no para las preguntas de dato.

## Pruébalo

Calcula unos 10 minutos con cualquier *chatbot*, con su plan gratuito.

1. Busca en tu historial una petición que te diera una respuesta pobre. Si no tienes ninguna, usa
   "Escríbeme un correo para pedir un presupuesto".
2. Marca qué piezas tiene y cuáles faltan.
3. Reescríbela añadiendo las piezas que falten y envía las dos versiones en conversaciones distintas.
4. Compara las respuestas. ¿Qué pieza ha cambiado más el resultado?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando la respuesta depende de tu situación: tu público, tu material, tu objetivo.
- Cuando vas a usar el resultado tal cual o con pocos cambios.
- Cuando una respuesta te ha decepcionado y quieres saber por qué.

**Cuándo no:**

- Para preguntas de dato o de definición: basta con la tarea.
- Para explorar una idea sin un objetivo claro: empieza con una pregunta abierta y añade piezas
  después.

## Resumen

- Un *prompt* es todo el texto que recibe el modelo, no solo tu mensaje.
- Lo que falta en el *prompt*, el modelo lo supone, y lo que supone es lo más genérico.
- Las cinco piezas son rol, tarea, contexto, ejemplos y formato; úsalas como lista de comprobación.
- La tarea no puede faltar; el contexto es la pieza que más cambia el resultado.

## Siguiente lección

[Rol y tarea](02-rol-y-tarea.md)
