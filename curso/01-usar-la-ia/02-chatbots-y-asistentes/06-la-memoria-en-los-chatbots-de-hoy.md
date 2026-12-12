---
id: 01-02-06
titulo: 'La memoria en los chatbots de hoy'
parte: 01
modulo: 02
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-02-05]
volatilidad: volatil
revisado: 2026-12
---

# La memoria en los chatbots de hoy

## Qué vas a aprender

- Cómo se llama la memoria en varios *chatbots* actuales y dónde se controla.
- Qué recuerda cada uno, en qué planes y cómo se apaga o se borra.
- Cómo abrir una conversación que no deje recuerdos.

## La idea clave

Los grandes *chatbots* tienen memoria, casi siempre activada por defecto, y todos permiten verla,
borrarla y apagarla. Se diferencian en qué recuerdan, en dónde están los controles y en si la
memoria se separa por proyecto.

## Explicación

Esta lección es de tipo herramienta: los nombres y los menús cambian cada pocos meses. Los datos
están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo no
coincide con lo que ves, manda la ayuda oficial. Qué es la memoria y cómo funciona lo tienes en la
lección [Memoria entre conversaciones](05-memoria-entre-conversaciones.md).

### La memoria en cuatro chatbots

Los nombres de los menús están tomados de la interfaz en inglés. Si usas el *chatbot* en castellano,
aparecen traducidos.

| *Chatbot*          | Nombre de la función                 | Dónde está                                                                    | Plan                                                                                     | Límites principales                                                                                       |
| ------------------ | ------------------------------------ | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| ChatGPT (OpenAI)   | Memoria ("Memory")                   | "Settings" > "Personalization" > "Memory"                                     | Varía según el plan, la región y la plataforma; la ayuda no da la lista                  | Combina notas guardadas ("Reference saved memories") y consulta del historial ("Reference chat history") |
| Claude (Anthropic) | Memoria ("Memory")                   | "Settings" > "Your Claude", con "Manage" junto a "Your memory"                | Activada por defecto en el plan gratuito y en los de pago. Buscar en conversaciones pasadas, solo de pago | Memoria propia para cada proyecto. Excluye los temas sensibles salvo que los actives                       |
| Gemini (Google)    | Memoria ("Memory")                   | "Settings" > "Personal context"                                              | Exige ser mayor de 18 años, cuenta personal y la actividad guardada activada             | Lo que le pides que recuerde se guarda un máximo de 18 meses. No funciona en las conversaciones de voz    |
| Vibe (Mistral AI)  | Recuerdos ("Memories")               | Menú "Intelligence" > "Memories", en el modo de conversación antiguo          | La ayuda no distingue entre planes                                                       | Es una función del modo antiguo, que se está retirando. El modo de trabajo nuevo usa "Knowledge"           |

No hay esquema de pantalla: en los cuatro, la memoria se controla con interruptores y una lista en
los ajustes, y la columna "Dónde está" basta para encontrarlos.

### Ver, borrar y apagar

- **ChatGPT** muestra un resumen de lo que recuerda y deja borrar notas una a una. Apagar
  "Reference chat history" programa el borrado de lo recordado de tus conversaciones en un plazo de
  30 días. Si borras una conversación, la nota que se sacó de ella no desaparece necesariamente.
- **Claude** permite pausar o reiniciar la memoria, borrar temas concretos desde "Manage" o pedirle
  que olvide algo. Avisa también de que borrar una conversación no borra lo que se recordó de ella.
  Además, puedes desactivar la memoria para una sola conversación desde el botón "+", antes del
  primer mensaje.
- **Gemini** gestiona lo que le pides recordar en "Your instructions for Gemini" y las
  conversaciones pasadas en la actividad de tu cuenta de Google. Cada cosa se apaga con su propio
  interruptor en "Personal context".
- **Vibe** permite editar, borrar uno a uno o borrar todos los recuerdos ("Clear all Memories").
  Apagar la función no borra los recuerdos ya guardados.

### Conversaciones que no dejan recuerdos

| *Chatbot* | Cómo se llama                          | Cómo se abre                                                                         |
| --------- | -------------------------------------- | ------------------------------------------------------------------------------------ |
| ChatGPT   | Conversación temporal ("Temporary chat") | Opción "Unpersonalized" antes de empezar; no se puede cambiar después              |
| Claude    | Incógnito                              | Icono del fantasma, arriba a la derecha de una conversación nueva fuera de un proyecto |
| Vibe      | Conversación temporal ("Temporary Chat") | Al empezar una conversación; no se guarda en el historial ni se usa para entrenar   |

En la ayuda de Gemini consultada no aparece una opción equivalente.

### Ayuda oficial

Para el detalle de cada menú, consulta la ayuda de cada producto:

- [Memory in ChatGPT](https://help.openai.com/en/articles/8590148-memory-in-chatgpt), de OpenAI.
- [Use Claude's chat search and memory](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context), de Anthropic.
- [Memoria de conversaciones pasadas en Gemini](https://support.google.com/gemini/answer/16598469) y
  [lo que guardas e instrucciones](https://support.google.com/gemini/answer/16598625), de Google.
- [Memories](https://docs.mistral.ai/vibe/chat-legacy/memories), de Mistral AI.

## Ejemplos

### En el proyecto conductor

En Claude, cada proyecto tiene su propia memoria. Si trabajas _El Bestiario_ en un proyecto, lo que
el *chatbot* recuerde de tu versión del mundo se queda allí y no aparece en tus otras
conversaciones. Es la solución práctica al basilisco asturiano de la lección anterior.

### En el mundo real

Una persona de un despacho usa ChatGPT para consultas de clientes. Antes de preguntar por el caso de
uno de ellos abre una conversación temporal, para que los datos del cliente no queden en su memoria
ni aparezcan en la consulta del siguiente.

### Contraejemplo o caso límite

Alguien borra en Vibe una conversación en la que contó un problema de salud, convencido de que así
el *chatbot* lo olvida. Días después, el dato sigue apareciendo. Lo que se guardó como recuerdo hay
que borrarlo en "Memories", no en el historial.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de ChatGPT o de Claude.

1. Abre los ajustes de memoria de tu *chatbot* y revisa lo que recuerda de ti. ¿Hay algo que no
   esperabas?
2. Borra un recuerdo que ya no sea cierto o que no quieras que use.
3. Abre una conversación temporal o de incógnito y pregúntale qué sabe de ti. Compara la respuesta
   con la de una conversación normal.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Deja la memoria activada en el *chatbot* que uses a diario, y revísala de vez en cuando.
- Si trabajas temas que no deben mezclarse, aprovecha la memoria por proyecto de Claude o lleva cada
  tema a su propio proyecto.

**Cuándo no:**

- Para datos de clientes, de salud o confidenciales, usa una conversación temporal o de incógnito.
- Cuando quieras comparar *chatbots* en igualdad de condiciones, como en la práctica del Módulo 1,
  usa conversaciones temporales: la memoria de cada uno cambiaría las respuestas.

## Resumen

- ChatGPT, Claude, Gemini y Vibe tienen memoria, con controles en los ajustes.
- Todos permiten ver, borrar y apagar lo que recuerdan; borrar una conversación no basta.
- Claude separa la memoria por proyecto; en Vibe es una función del modo antiguo.
- ChatGPT, Claude y Vibe ofrecen conversaciones que no dejan recuerdos.

## Siguiente lección

[Búsqueda web](07-busqueda-web.md)
