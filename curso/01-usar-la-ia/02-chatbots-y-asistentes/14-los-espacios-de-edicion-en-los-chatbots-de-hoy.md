---
id: 01-02-14
titulo: 'Los espacios de edición en los chatbots de hoy'
parte: 01
modulo: 02
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-02-13]
volatilidad: volatil
revisado: 2026-12
---

# Los espacios de edición en los chatbots de hoy

## Qué vas a aprender

- Cómo se llaman y dónde se abren los espacios de edición en varios *chatbots* actuales.
- Qué se puede crear en cada uno y cómo se comparte o se exporta.
- Qué diferencias de plan te vas a encontrar.

## La idea clave

Claude los llama artefactos; Gemini y Vibe, lienzo (*Canvas*); y ChatGPT los integra en bloques de
texto y de código que se abren en un editor. Los cuatro funcionan con el plan gratuito, y se
diferencian en qué pueden crear y en cómo se comparte el resultado.

## Explicación

Esta lección es de tipo herramienta: los nombres, los menús y los límites cambian cada pocos meses.
Los datos están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo
no coincide con lo que ves, manda la ayuda oficial. Qué es un espacio de edición y para qué sirve lo
tienes en la lección [Espacios de edición](13-espacios-de-edicion.md).

### Los espacios de edición en cuatro chatbots

Los nombres de los botones están tomados de la interfaz en inglés. Si usas el *chatbot* en
castellano, aparecen traducidos.

| *Chatbot*          | Nombre de la función                                   | Dónde está                                                                       | Plan                                                                      | Límites principales                                                                                            |
| ------------------ | ------------------------------------------------------ | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| ChatGPT (OpenAI)   | Bloques de texto y de código ("writing blocks", "code blocks") | Aparecen en la conversación; "Open editor" abre el texto en un editor; "Preview" y "Run" en el código | La ayuda no distingue entre planes; las acciones dependen del plan y del dispositivo | Vista previa de HTML, React, SVG y diagramas. Ejecuta Python                                                    |
| Claude (Anthropic) | Artefactos ("Artifacts")                               | Se abren al pedirlos en la conversación; también desde la pestaña "Artifacts"     | Todos los planes. Algunas plantillas, como las de datos, solo de pago     | Requiere "Create and edit files" en "Settings" > "Capabilities". Nacen privados                                  |
| Gemini (Google)    | Lienzo ("Canvas")                                      | Botón "Add files" > "Canvas", debajo del cuadro de texto                          | Todos los planes, también el gratuito                                     | No se ve en la aplicación del móvil. Los enlaces de aplicaciones compartidas son públicos                       |
| Vibe (Mistral AI)  | Lienzo ("Canvas")                                      | Botón "+" o "/" > "Tools" > "Canvas", o escribir "/canvas"                        | Todos los planes, con límites de uso según el plan                        | Exporta a PDF, imagen, PowerPoint, Excel, Markdown o código                                                     |

ChatGPT tuvo una función llamada Canvas, lanzada en 2024; su ayuda actual ya no la describe como tal y
habla de bloques de texto y de código que se editan en la conversación o en un editor.

### Cómo se ve un lienzo

El esquema muestra el lienzo de Gemini, el ejemplo principal de esta lección porque está en el plan
gratuito. Los demás siguen una disposición parecida: la conversación a un lado y el resultado al
otro.

![Esquema de la interfaz de Gemini con el lienzo abierto. A la izquierda, la conversación con la petición del usuario y la respuesta del asistente. A la derecha, el panel del lienzo con un documento, y en su barra superior los botones "Share & export" y "Code". Sobre un párrafo seleccionado aparece la opción "Select & ask", para pedir un cambio solo en esa parte. El panel del lienzo y la opción de cambiar una parte están destacados porque son lo que distingue un espacio de edición de una respuesta normal.](img/14-lienzo-gemini.svg)

_Esquema de la interfaz de Gemini, diciembre de 2026._

### Qué puede crear cada uno

- **ChatGPT** escribe borradores en bloques de texto que se pueden editar seleccionando texto y
  pidiendo cambios ("Ask for changes"). En los bloques de código, muestra una vista previa de páginas
  y diagramas y ejecuta Python.
- **Claude** crea documentos, código, páginas de una sola pantalla, diagramas, paneles de datos y
  pequeñas herramientas interactivas, y ofrece plantillas para documentos, presentaciones y diseños.
  Los documentos se exportan a Word, PDF, Markdown o Google Docs, y las presentaciones, a PowerPoint.
- **Gemini** crea documentos, código, aplicaciones y presentaciones, y desde el menú "Create" los
  convierte en un resumen en audio, un cuestionario, una infografía o una página web. Exporta a
  Google Docs y Slides.
- **Vibe** crea textos, tablas de datos, código, presentaciones, páginas y diagramas.

### Compartir

- **Claude**: los artefactos empiezan siendo privados y se comparten desde el propio artefacto.
- **Gemini**: "Share & export" > "Share" crea un enlace. En las aplicaciones, quien tenga el enlace
  puede verlas y modificar sus datos.
- **Vibe**: "Share" crea un enlace a una copia fija, que se actualiza con "Update link".

### Ayuda oficial

Para el detalle de cada menú, consulta la ayuda de cada producto:

- [Working with writing blocks and code blocks in ChatGPT](https://help.openai.com/en/articles/20001246-working-with-writing-blocks-and-code-blocks-in-chatgpt), de OpenAI.
- [What are artifacts and how do I use them?](https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them), de Anthropic.
- [Canvas en Gemini](https://support.google.com/gemini/answer/16047321), de Google.
- [Files and Canvas](https://docs.mistral.ai/vibe/work/web/files-and-canvas), de Mistral AI.

## Ejemplos

### En el proyecto conductor

Pide a Gemini, con el plan gratuito, que abra un lienzo con "un cuestionario de diez preguntas sobre
las regiones de _El Bestiario_" y pégale el canon. Gemini crea la aplicación. Si la compartes con
amigos, recuerda que cualquiera con el enlace puede modificar sus datos.

### En el mundo real

Un consultor prepara con Claude unas diapositivas para un cliente usando un artefacto de
presentación. Pide cambios en la conversación y corrige él los títulos. Al terminar, las exporta a
PowerPoint para darles el formato de su empresa.

### Contraejemplo o caso límite

Alguien prepara en el móvil, con la aplicación de Gemini, un documento largo que empezó en el
ordenador con el lienzo, y no encuentra el lienzo. No ha desaparecido: el lienzo no se muestra en la
aplicación del móvil. Para seguir, tiene que volver al navegador.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de Gemini, de Claude o de Vibe.

1. Abre un espacio de edición en uno de ellos y pide "una página web sencilla que presente a tu
   equipo de trabajo, con un apartado por persona" con nombres inventados.
2. Mira la vista previa. Selecciona un apartado y pide un cambio solo para él.
3. Exporta o descarga el resultado en el formato que ofrezca.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Si quieres compartir una aplicación con un enlace, Claude y Gemini lo permiten; revisa antes quién
  podrá ver y modificar qué.
- Si trabajas en el ecosistema de Google, Gemini exporta a Docs y Slides; si usas Microsoft Office,
  Claude exporta a Word y PowerPoint.

**Cuándo no:**

- No cuentes con el lienzo de Gemini en el móvil.
- No busques en ChatGPT una función llamada Canvas: hoy el trabajo se hace en sus bloques de texto y
  de código.

## Resumen

- Claude los llama artefactos; Gemini y Vibe, lienzo; ChatGPT, bloques de texto y de código.
- Los cuatro funcionan con el plan gratuito, con algunas plantillas o límites de pago.
- Todos crean documentos y código con vista previa; Claude y Gemini, también aplicaciones
  interactivas que se comparten.
- Antes de compartir un enlace, comprueba quién puede verlo y modificarlo.

## Siguiente lección

[Generación de imágenes](15-generacion-de-imagenes.md)
