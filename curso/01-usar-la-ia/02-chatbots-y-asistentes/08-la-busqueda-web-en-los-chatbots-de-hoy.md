---
id: 01-02-08
titulo: 'La búsqueda web en los chatbots de hoy'
parte: 01
modulo: 02
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-02-07]
volatilidad: volatil
revisado: 2026-12
---

# La búsqueda web en los chatbots de hoy

## Qué vas a aprender

- Cómo se activa la búsqueda web en varios *chatbots* actuales.
- Cómo muestra cada uno sus fuentes y en qué planes está.
- Cómo forzar una búsqueda cuando el *chatbot* no la hace solo.

## La idea clave

Los grandes *chatbots* buscan en internet por su cuenta cuando creen que hace falta, y además
permiten pedírselo con un botón. Todos muestran las fuentes con enlaces, y la búsqueda está también
en los planes gratuitos.

## Explicación

Esta lección es de tipo herramienta: los nombres y los menús cambian cada pocos meses. Los datos
están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo no
coincide con lo que ves, manda la ayuda oficial. Qué hace la búsqueda web y cómo leer sus fuentes lo
tienes en la lección [Búsqueda web](07-busqueda-web.md).

### La búsqueda web en tres chatbots

Los nombres de los botones están tomados de la interfaz en inglés. Si usas el *chatbot* en
castellano, aparecen traducidos.

| *Chatbot*          | Nombre de la función      | Dónde está                                                                     | Plan                                                         | Límites principales                                                                                        |
| ------------------ | ------------------------- | ------------------------------------------------------------------------------ | ------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------- |
| ChatGPT (OpenAI)   | Búsqueda ("Web search")   | Botón "+" > "Web search", o escribir "@" y elegir "Web search". También busca solo | Todos los planes, e incluso sin iniciar sesión               | Cuenta dentro de los límites de uso del plan. Usa una ubicación aproximada para las búsquedas locales      |
| Claude (Anthropic) | Búsqueda ("Web search")   | Botón "+", abajo a la izquierda > "Web search". También busca solo cuando le parece útil | Todos los planes, también el gratuito                        | Cuenta dentro de los límites de uso, que en el plan gratuito se renuevan cada cinco horas                  |
| Vibe (Mistral AI)  | Búsqueda ("Web search")   | Botón "+" o "/" > "Tools" > activar "Web search"                              | La ayuda no distingue entre planes                           | Sin límite publicado                                                                                       |

Gemini, de Google, también busca en internet, apoyado en el buscador de Google, pero en la ayuda
oficial consultada no hay una página propia que describa cómo activarlo, y por eso no está en la
tabla.

No hay esquema de pantalla: la búsqueda se activa con una opción del botón "+", el mismo que
conoces para adjuntar archivos, y la columna "Dónde está" basta.

### Cómo muestran las fuentes

- **ChatGPT** pone citas con enlace dentro del texto. Para ver todas, usa "Sources" bajo la
  respuesta o "View sources" en el menú "•••".
- **Claude** incluye citas en todas las respuestas que usan la búsqueda, con enlaces a las páginas.
- **Vibe** marca la búsqueda con un icono de globo, pone enlaces en el texto y reúne las referencias
  en un botón "Sources".

En los tres, el gesto útil es el mismo: abre la fuente del dato que te importa y comprueba que dice
lo que dice la respuesta.

### Cuándo buscan solos y cuándo hay que pedirlo

ChatGPT y Claude deciden solos si buscar. Si ves que no lo han hecho y la pregunta lo necesitaba,
tienes dos opciones: activar la búsqueda antes de enviar el mensaje o pedirlo en el propio mensaje
("busca en internet...", "según fuentes de este año..."). En Vibe la búsqueda es una herramienta que
activas tú para la conversación.

Una pista para saber si ha buscado: si no hay enlaces ni lista de fuentes, la respuesta sale solo de
lo que el modelo aprendió en su entrenamiento.

### Ayuda oficial

Para el detalle de cada menú, consulta la ayuda de cada producto:

- [Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt), de OpenAI.
- [Enable and use web search](https://support.claude.com/en/articles/10684626-enable-and-use-web-search), de Anthropic.
- [Web search and open URL](https://docs.mistral.ai/vibe/work/web/web-search-open-url), de Mistral AI.

## Ejemplos

### En el proyecto conductor

Pide a Claude, con la búsqueda activada, "criaturas del folclore asturiano con fuentes". Responderá
con enlaces a páginas sobre el trasgu o la xana. Si quieres comprobar si una criatura podría entrar
en el canon de _El Bestiario_, que solo admite folclore de dominio público, las fuentes te dicen de
dónde procede cada una.

### En el mundo real

Una gestora pregunta a ChatGPT por el plazo de presentación de un impuesto este trimestre. La
respuesta enlaza la página de la Agencia Tributaria. Antes de avisar a sus clientes, abre el enlace y
comprueba la fecha.

### Contraejemplo o caso límite

Alguien activa la búsqueda en Vibe para pedirle que mejore la redacción de un correo. La respuesta
tarda más y llega con fuentes sobre "cómo escribir correos" que no le hacían falta. Para una tarea
que no necesita datos de fuera, la búsqueda sobra.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de ChatGPT o de Claude.

1. Pregunta, sin activar nada, por algo de esta semana. Fíjate en si ha buscado solo.
2. Abre una conversación nueva, activa la búsqueda desde el botón "+" y pregunta por un dato que
   puedas comprobar, como el horario de un museo.
3. Abre la fuente que cita y comprueba el dato. ¿Coincide? ¿De cuándo es la página?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Activa la búsqueda a mano cuando necesitas un dato reciente y el *chatbot* no ha buscado solo.
- Pide en el mensaje el tipo de fuente que quieres, por ejemplo "fuentes oficiales", y la fecha del
  dato.

**Cuándo no:**

- No la actives en Vibe para tareas de redacción o de razonamiento sobre tus propios textos.
- No te quedes con la respuesta si el dato importa: abre la fuente.

## Resumen

- ChatGPT, Claude y Vibe permiten activar la búsqueda desde el botón "+"; ChatGPT y Claude también
  buscan solos.
- Los tres citan sus fuentes con enlaces, y la búsqueda está en los planes gratuitos.
- Si no hay enlaces, el *chatbot* no ha buscado.
- Abre la fuente del dato que te importa antes de usarlo.

## Siguiente lección

[Análisis de archivos](09-analisis-de-archivos.md)
