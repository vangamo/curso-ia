---
id: 01-02-04
titulo: 'Instrucciones personalizadas en los chatbots de hoy'
parte: 01
modulo: 02
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-02-03]
volatilidad: volatil
revisado: 2026-12
---

# Instrucciones personalizadas en los chatbots de hoy

## Qué vas a aprender

- Dónde se escriben las instrucciones de tu cuenta en varios *chatbots* actuales.
- Qué límites tienen y cómo conviven con las instrucciones de los proyectos.
- Qué pasa con los asistentes personalizados, que cambian más deprisa que el resto.

## La idea clave

Todos los grandes *chatbots* permiten escribir instrucciones para tu cuenta en sus ajustes, también
con el plan gratuito. Lo que cambia es dónde están, cuánto texto admiten y cómo se combinan con las
de cada proyecto.

## Explicación

Esta lección es de tipo herramienta: los menús y los límites cambian cada pocos meses. Los datos están
comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo no coincide con
lo que ves, manda la ayuda oficial. Qué son las instrucciones y qué escribir en ellas lo tienes en la
lección [Instrucciones personalizadas](03-instrucciones-personalizadas.md).

### Las instrucciones de tu cuenta en tres chatbots

Los nombres de los menús están tomados de la interfaz en inglés. Si usas el *chatbot* en castellano,
aparecen traducidos.

| *Chatbot*          | Nombre de la función                                  | Dónde está                                                                     | Plan                                   | Límites principales                                                             |
| ------------------ | ----------------------------------------------------- | ------------------------------------------------------------------------------ | -------------------------------------- | ------------------------------------------------------------------------------- |
| ChatGPT (OpenAI)   | Instrucciones personalizadas (*Custom instructions*)  | "Settings" > "Personalization" > "Custom instructions". En el móvil, "Customize ChatGPT" | Todos los planes, también el gratuito | 1.500 caracteres en el gratuito y en Go; 5.000 en los demás planes              |
| Claude (Anthropic) | Instrucciones para Claude (*Instructions*)            | Tus iniciales, abajo a la izquierda > "Settings" > "Your Claude" > "Instructions" | La ayuda no distingue entre planes    | La ayuda no indica un límite de longitud                                         |
| Vibe (Mistral AI)  | Instrucciones personalizadas (*Custom instructions*)  | Barra lateral > "Context" > "Instructions", con un selector de tono ("Tone")    | La ayuda no distingue entre planes    | Sin límite publicado; la ayuda recomienda que sean breves. Solo se aplican a las conversaciones nuevas |

Para esta lección no hay esquema de pantalla: en los tres casos la función es un único cuadro de
texto dentro de los ajustes, y la columna "Dónde está" basta para encontrarlo.

### Cómo conviven con las instrucciones de los proyectos

Los tres siguen la regla que viste en la lección anterior: las instrucciones de la cuenta se aplican
siempre, y las de un proyecto, solo dentro de él.

- **ChatGPT** lo dice de forma explícita: las instrucciones de un proyecto se aplican solo en ese
  proyecto y mandan sobre las de tu cuenta.
- **Claude** recomienda poner en la cuenta lo que vale para todo y en el proyecto la guía propia de
  ese tema.
- **Vibe** aplica juntas las instrucciones de la cuenta y las del proyecto. Además, el tono del
  proyecto puede heredar el de tu cuenta si lo dejas en "Default (Global)".

Un detalle práctico de Vibe: si cambias las instrucciones, las conversaciones que ya tenías no se
enteran. El cambio vale a partir de la siguiente conversación. En la práctica, conviene hacer lo
mismo en cualquier *chatbot*: después de cambiar las instrucciones, abre una conversación nueva para
probarlas.

### Los asistentes personalizados: la parte que más cambia

En la lección anterior viste que algunos *chatbots* empaquetan instrucciones y documentos en un
asistente con nombre propio. Es la parte de esta función que más deprisa cambia, y un buen ejemplo
de por qué el curso separa concepto y herramienta. En diciembre de 2026, los dos más conocidos
están desapareciendo a la vez:

- **ChatGPT** retiró sus GPT personalizados (*GPTs*) el 11 de diciembre de 2026, salvo en algunos
  espacios de empresa, que los mantienen hasta 2027. Los sustituye por complementos (*plugins*),
  que reúnen instrucciones, archivos de referencia y aplicaciones conectadas. Para un trabajo en
  curso, la propia ayuda de OpenAI recomienda usar un proyecto.
- **Gemini**, de Google, sustituye sus Gems por habilidades (*skills*) en las cuentas personales:
  desde el 17 de noviembre de 2026 los Gems son de solo lectura, y el 17 de diciembre desaparecen.
  Las cuentas de empresa y de educación pasan en 2027.

Si un producto retira su asistente personalizado, lo que sabes de la lección de concepto sigue
valiendo: unas instrucciones claras y los documentos necesarios. Solo cambia dónde los guardas.

### Ayuda oficial

Para el detalle de cada menú, consulta la ayuda de cada producto:

- [Custom instructions for ChatGPT](https://help.openai.com/en/articles/8096356-custom-instructions-for-chatgpt), de OpenAI.
- [Understanding Claude's personalization features](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features), de Anthropic.
- [Set custom instructions](https://docs.mistral.ai/le-chat/knowledge-integrations/custom-instructions), de Mistral AI.
- [Custom GPT retirement and migration FAQ](https://help.openai.com/articles/20001519), de OpenAI.
- [About the transition from Gems to skills](https://support.google.com/gemini/answer/18560919), de Google.

## Ejemplos

### En el proyecto conductor

En ChatGPT, con el plan gratuito, las instrucciones de tu cuenta caben en 1.500 caracteres, unas
veinte líneas. Para _El Bestiario_ no las necesitas: las indicaciones del canon van en las
instrucciones de su proyecto, que solo se aplican allí y no estorban en tus otras conversaciones.

### En el mundo real

Una consultora trabaja con Claude para clientes de varios países. En las instrucciones de su cuenta
pone su perfil y que responda en castellano. En el proyecto de un cliente británico, las
instrucciones del proyecto piden los entregables en inglés. Como manda la del proyecto, no tiene que
cambiar nada al pasar de un cliente a otro.

### Contraejemplo o caso límite

Alguien cambia las instrucciones de Vibe para pedir respuestas más cortas y sigue escribiendo en la
conversación de ayer. Las respuestas siguen igual de largas y piensa que no funciona. Las
instrucciones solo se aplican a las conversaciones nuevas: basta con abrir una.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de cualquiera de los tres *chatbots*.

1. Abre los ajustes de uno de los *chatbots* de la tabla y pega el borrador de instrucciones que
   escribiste en la lección anterior. Comprueba que cabe en el límite.
2. Abre una conversación nueva y pregunta algo de tu trabajo. ¿Se nota el tono, el formato o el
   idioma que pediste?
3. Ve al proyecto que creaste en la lección
   [Proyectos en los chatbots de hoy](02-proyectos-en-los-chatbots-de-hoy.md), que tenía la
   instrucción de responder en menos de cien palabras, y pregunta allí lo mismo. Comprueba que se
   aplican las dos instrucciones y que, si chocan, gana la del proyecto.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Escribe las instrucciones de tu cuenta en el *chatbot* que más uses: en los tres funcionan con el
  plan gratuito.
- Si usas el plan gratuito de ChatGPT, céntrate en lo esencial: 1.500 caracteres dan para unas
  pocas indicaciones bien escogidas.
- Usa los asistentes personalizados o sus sustitutos si vas a compartir la configuración con otras
  personas, sabiendo que es lo que más puede cambiar.

**Cuándo no:**

- No dupliques en la cuenta lo que ya está en un proyecto: si chocan, te costará saber cuál se está
  aplicando.
- No construyas tu forma de trabajar sobre una función que el producto puede retirar sin guardar
  aparte tus instrucciones y documentos. Si pasa, tendrás que rehacerlas en el sustituto.

## Resumen

- ChatGPT, Claude y Vibe tienen instrucciones de cuenta en sus ajustes, también en el plan gratuito.
- ChatGPT limita su longitud según el plan; Claude y Vibe no publican un límite.
- Las instrucciones de un proyecto se aplican solo en él, y en ChatGPT mandan sobre las de tu cuenta.
- Después de cambiar las instrucciones, pruébalas en una conversación nueva.
- Los asistentes personalizados son lo que más cambia: a finales de 2026, ChatGPT retira sus GPT
  personalizados y Gemini sustituye sus Gems por *skills*.

## Siguiente lección

[Memoria entre conversaciones](05-memoria-entre-conversaciones.md)
