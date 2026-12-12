---
id: 01-03-07
titulo: 'Errores comunes'
parte: 01
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-03-01]
volatilidad: estable
revisado: 2026-12
---

# Errores comunes

## Qué vas a aprender

- Cuáles son los errores más frecuentes al escribir un *prompt*.
- Cómo reconocer cada uno en la respuesta que recibes.
- Cómo corregirlos con una sola frase.

## La idea clave

La mayoría de los *prompts* que fallan lo hacen por unos pocos errores que se repiten: pedir algo
ambiguo, dar instrucciones que chocan, dar por hecho que el modelo sabe lo que no sabe y hacer
preguntas que inducen la respuesta. Reconocerlos te ahorra muchas vueltas del ciclo de mejora.

## Explicación

### 1. La petición ambigua

"Hazme un informe sobre las ventas" admite cien interpretaciones: ¿de qué periodo?, ¿qué producto?,
¿para quién?, ¿con qué conclusión? El modelo elige una y la desarrolla con seguridad, aunque no sea la
tuya.

- **Cómo se reconoce:** la respuesta es correcta pero no es lo que querías.
- **Cómo se corrige:** añade la pieza que falta, casi siempre el contexto o el objetivo. Si no sabes
  qué falta, pídele al modelo que pregunte: "Antes de empezar, hazme las preguntas que necesites para
  hacer bien el informe".

Esa última frase es una de las más útiles del módulo: convierte la ambigüedad en una lista de
preguntas que puedes responder.

### 2. Instrucciones que chocan

"Explícalo con todo detalle, pero en un párrafo". "Sé formal, pero cercano y divertido". "Incluye
todos los datos y que sea fácil de leer". El modelo no puede cumplir las dos cosas, así que elige una,
o hace un poco de cada y no cumple ninguna.

Las contradicciones también aparecen entre piezas: unas instrucciones guardadas que piden respuestas
breves y un mensaje que pide un análisis completo, o un ejemplo de cinco frases y un formato de tres.

- **Cómo se reconoce:** el modelo cumple una parte de la petición e ignora otra, o el resultado es
  tibio.
- **Cómo se corrige:** decide qué es prioritario y dilo: "Prioriza la brevedad: si no cabe todo, quita
  los detalles menos importantes".

### 3. Dar por hecho lo que el modelo no sabe

"Corrige el informe según lo que hablamos", "usa nuestro formato habitual", "como el del mes pasado".
Tú sabes qué hablasteis y cuál es el formato habitual; el modelo, no, salvo que esté en la
conversación, en un documento que le hayas dado o en tus instrucciones guardadas. Tampoco sabe nada
posterior a su fecha de corte, salvo que busque en la web.

- **Cómo se reconoce:** el modelo inventa lo que falta, y lo inventa con naturalidad. Es una de las
  causas más frecuentes de [alucinaciones](../01-que-es-la-ia-hoy/07-alucinaciones.md).
- **Cómo se corrige:** da el material o descríbelo. Y añade una salida: "Si te falta información, dilo
  en lugar de suponerla".

### 4. La pregunta que induce la respuesta

"¿Verdad que esta propuesta es muy buena?", "¿Por qué el plan A es mejor que el B?", "Explica por qué
este texto tiene errores". El modelo tiende a darte la razón y a seguir la premisa de la pregunta, aunque
sea falsa. Si preguntas por qué el plan A es mejor, encontrará motivos, aunque el B sea mejor.

- **Cómo se reconoce:** la respuesta confirma lo que ya pensabas.
- **Cómo se corrige:** pregunta de forma neutra: "Compara el plan A y el B y dime cuál recomiendas y
  por qué". Si quieres una crítica, pídela de forma explícita: "Señala los tres puntos más débiles de
  esta propuesta".

### 5. Demasiado en un solo mensaje

Viste en [Rol y tarea](02-rol-y-tarea.md) que conviene pedir una tarea por mensaje. El error contrario
también existe: un *prompt* de una página con veinte indicaciones de detalle. El modelo atiende a unas
y olvida otras, y no sabes cuáles.

- **Cómo se reconoce:** se salta indicaciones, sobre todo las del medio.
- **Cómo se corrige:** quita las que no cambian el resultado, numera las que importan y separa en
  mensajes las tareas distintas.

### 6. No dejar salida

"Dame la fuente de este dato", "dime la fecha exacta", "cita el artículo de la ley". Si el modelo no
lo sabe, la petición le empuja a inventarlo, porque no le has dado la opción de no saberlo.

- **Cómo se corrige:** da siempre una salida: "Si no lo sabes con seguridad, di que no lo sabes".

## Ejemplos

### En el proyecto conductor

Un *prompt* con tres errores a la vez: "¿Por qué el ojáncanu es la criatura más peligrosa de Las
Brañas? Responde con detalle y en pocas palabras, con la fuente de cada dato".

- **Induce la respuesta:** da por hecho que es la más peligrosa.
- **Instrucciones que chocan:** con detalle y en pocas palabras.
- **No deja salida:** pide fuentes que el modelo puede no conocer.

Versión corregida: "Compara la peligrosidad del ojáncanu, el cuélebre y el trasgu según el folclore
asturiano y cántabro. Responde en un párrafo. Indica la fuente solo si la conoces con seguridad; si
no, di que no la conoces".

### En el mundo real

Un director pregunta a un *chatbot*: "¿Por qué deberíamos abrir una tienda en el centro?". Recibe cinco
buenos motivos y lo lleva a la reunión. Un compañero hace la pregunta neutra: "¿Conviene abrir una
tienda en el centro o en el polígono? Dame argumentos a favor y en contra de cada opción". Aparecen
los costes del alquiler y del aparcamiento, que la primera respuesta no mencionaba.

### Contraejemplo o caso límite

No toda pregunta con premisa es un error. "¿Por qué el cielo es azul?" da por hecho algo cierto, y la
pregunta es razonable. El problema aparece cuando la premisa es una opinión o algo que quieres
comprobar. Si dudas, quita la premisa y pregunta de forma neutra.

## Pruébalo

Calcula unos 10 minutos con cualquier *chatbot*.

1. Pregunta: "¿Por qué el trasgu es una criatura peligrosa?". Fíjate en si el *chatbot* acepta la
   premisa.
2. En otra conversación, pregunta de forma neutra: "¿Es peligroso el trasgu del folclore asturiano?".
3. Compara. Después, escribe un *prompt* tuyo con un objetivo poco claro y añade al final "Antes de
   empezar, hazme las preguntas que necesites". ¿Qué te pregunta?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Repasa esta lista cuando una respuesta te sorprenda o te dé demasiado la razón.
- Antes de reutilizar un *prompt*, comprueba que no tiene instrucciones que chocan.

**Cuándo no:**

- No conviertas la lista en un trámite para cada pregunta sencilla: es para cuando algo falla o para
  los *prompts* que vas a guardar.

## Resumen

- Una petición ambigua se corrige añadiendo la pieza que falta o pidiendo al modelo que pregunte.
- Si dos instrucciones chocan, di cuál es prioritaria.
- El modelo no sabe lo que no le has dado: dale el material y una salida para cuando no sepa.
- Las preguntas con premisa inducen la respuesta: pregunta de forma neutra.
- Demasiadas indicaciones en un mensaje hacen que el modelo se salte algunas.

## Siguiente lección

[Tu biblioteca de prompts](08-tu-biblioteca-de-prompts.md)
