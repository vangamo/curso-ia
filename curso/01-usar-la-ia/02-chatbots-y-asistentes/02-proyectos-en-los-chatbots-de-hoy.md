---
id: 01-02-02
titulo: 'Proyectos en los chatbots de hoy'
parte: 01
modulo: 02
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-02-01]
volatilidad: volatil
revisado: 2026-12
---

# Proyectos en los chatbots de hoy

## Qué vas a aprender

- Cómo se llaman los proyectos en varios *chatbots* actuales y dónde están.
- Qué permite cada uno en su plan gratuito y qué límites tiene.
- Cómo crear tu primer proyecto con documentos e instrucciones.

## La idea clave

Los grandes *chatbots* ya tienen proyectos, y en todos ellos se pueden usar con una cuenta gratuita.
Cambian el nombre, el sitio donde están y los límites, sobre todo cuántos proyectos o cuántos
documentos admite cada plan.

## Explicación

Esta lección es de tipo herramienta: los nombres, los menús y los límites cambian cada pocos meses.
Los datos están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`. Si algo
no coincide con lo que ves, manda la ayuda oficial, que tienes enlazada al final. Qué es un proyecto
y para qué sirve lo tienes en la lección
[Proyectos: organizar el trabajo por temas](01-proyectos-organizar-el-trabajo-por-temas.md).

### Los proyectos en cuatro chatbots

Los nombres de los botones están tomados de la interfaz en inglés. Si usas el *chatbot* en
castellano, aparecen traducidos.

| *Chatbot*         | Nombre de la función     | Dónde está                                                         | Plan                                   | Límites principales                                                                 |
| ----------------- | ------------------------ | ------------------------------------------------------------------ | -------------------------------------- | ----------------------------------------------------------------------------------- |
| ChatGPT (OpenAI)  | Proyectos (*Projects*)   | Barra lateral, apartado "Projects", botón "+" o "New project"      | Todos los planes, también el gratuito  | Proyectos ilimitados. Archivos por proyecto: 5 en el gratuito, 25 en Go y Plus, 40 en Pro |
| Claude (Anthropic) | Proyectos (*Projects*)  | Barra lateral, "Projects", y botón "+ New Project"                 | Todos los planes, también el gratuito  | Hasta 5 proyectos en el gratuito. En los de pago, sin ese tope y con búsqueda en documentos largos |
| Gemini (Google)   | Cuadernos (*notebooks*)  | Panel lateral, botón "New notebook"                                | Todos los planes, también el gratuito  | Número de fuentes por cuaderno según el plan. Se sincronizan con NotebookLM          |
| Vibe (Mistral AI) | Proyectos (*Projects*)   | Barra lateral, botón "New Project" junto al título "Projects"      | Todos los planes                       | La ayuda avisa de límites de proyectos y de conversaciones por proyecto según el plan, sin dar cifras |

Tres de los cuatro son de Estados Unidos. Vibe, antes llamado Le Chat, es de una empresa francesa,
y su ayuda lo presenta dentro de la parte de trabajo del producto.

### Qué tienen en común

Los cuatro ofrecen las tres piezas que viste en la lección anterior:

- **Conversaciones agrupadas.** Las que abres dentro del proyecto quedan en él. En la mayoría puedes
  también mover una conversación que ya tenías.
- **Documentos.** Se suben desde la página del proyecto. ChatGPT los llama fuentes ("Add sources"),
  Claude los llama conocimiento del proyecto (*project knowledge*), Gemini los llama fuentes y Vibe
  los incluye en el contexto adicional del proyecto ("Additional context").
- **Instrucciones del proyecto.** Un campo de texto que se aplica a todas las conversaciones del
  proyecto y que manda sobre las instrucciones generales de tu cuenta. En ChatGPT está en el menú
  "•••" del proyecto, "Project settings"; en Claude, en "Set project instructions"; en Vibe, en
  "Instructions" dentro de los ajustes del proyecto.

### En qué se diferencian

- **Cuántos proyectos y cuántos documentos.** Es la diferencia que más notarás con un plan
  gratuito. ChatGPT no limita los proyectos pero sí los archivos, cinco por proyecto. Claude limita
  los proyectos, cinco. Gemini y Vibe ajustan sus límites según el plan.
- **Qué pasa cuando los documentos no caben.** Claude lo explica en su ayuda: en los planes de pago,
  cuando el conocimiento del proyecto se acerca al límite de la ventana de contexto, pasa a
  consultar solo los fragmentos relevantes. En el plan gratuito, el material tiene que caber.
- **Si una conversación sabe de las otras.** Claude guarda por separado lo que recuerda de cada
  proyecto, sin mezclarlo con el resto de tu cuenta. Vibe tiene un interruptor para usar como
  contexto las conversaciones de otros proyectos. Lo verás con calma en la lección
  [Memoria entre conversaciones](05-memoria-entre-conversaciones.md) y en la siguiente.
- **Compartir.** ChatGPT permite compartir proyectos incluso en el plan gratuito, con un número
  limitado de colaboradores. En Claude, compartir proyectos es solo para los planes de equipo y de
  empresa.

### Cómo se ve un proyecto

El esquema muestra la página de un proyecto en ChatGPT, el ejemplo principal de esta lección. Los
demás *chatbots* siguen una disposición parecida: la lista de proyectos en la barra lateral y, en la
página del proyecto, el cuadro de conversación, sus documentos y sus instrucciones.

![Esquema de la página de un proyecto en ChatGPT. A la izquierda, la barra lateral con el apartado "Projects" y el botón para crear uno nuevo. En el centro, el nombre del proyecto, el cuadro para escribir y la lista de conversaciones del proyecto. Arriba a la derecha, el menú "•••" que abre "Project settings", donde están las instrucciones, y junto a las conversaciones, las fuentes del proyecto con el botón "Add sources". Los proyectos, las instrucciones y las fuentes están destacados porque son lo que distingue un proyecto de una conversación normal.](img/02-proyectos-chatgpt.svg)

_Esquema de la interfaz de ChatGPT, diciembre de 2026._

### Ayuda oficial

Para el detalle de cada menú, consulta la ayuda de cada producto:

- [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt), de OpenAI.
- [How can I create and manage projects?](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects), de Anthropic.
- [Notebooks in Gemini](https://blog.google/innovation-and-ai/products/gemini-app/notebooks-gemini-notebooklm/), de Google.
- [Group tasks with Projects](https://docs.mistral.ai/le-chat/knowledge-integrations/projects), de Mistral AI.

## Ejemplos

### En el proyecto conductor

Con una cuenta gratuita de ChatGPT, un proyecto "El Bestiario" admite hasta cinco archivos. El canon
de [`proyectos/el-bestiario/`](../../../proyectos/el-bestiario/README.md) es un único documento corto,
así que cabe de sobra en cualquiera de los cuatro. Lo usarás en la práctica del módulo.

### En el mundo real

Un equipo de marketing usa ChatGPT para preparar campañas. Crea un proyecto por cliente con su guía
de marca y sus últimas campañas como fuentes, y lo comparte con las personas que trabajan en esa
cuenta. Cada una abre sus conversaciones en el proyecto, con el mismo material.

### Contraejemplo o caso límite

Alguien con la cuenta gratuita de Claude crea un proyecto para cada asignatura del curso. Al llegar
a la sexta asignatura, no puede crear otro. Tiene que reorganizarlos, por ejemplo en un proyecto por
trimestre, o borrar uno que ya no use. Conocer los límites del plan antes de organizarse ahorra
rehacer el trabajo.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de cualquiera de los cuatro *chatbots*.

1. Elige uno de los *chatbots* de la tabla y crea un proyecto para el tema candidato que escogiste en
   la lección anterior.
2. Sube un documento relacionado. Si no tienes ninguno a mano, sube el canon de
   [_El Bestiario_](../../../proyectos/el-bestiario/README.md).
3. Escribe en las instrucciones del proyecto una sola indicación, por ejemplo "responde siempre en
   menos de cien palabras".
4. Abre dos conversaciones en el proyecto y haz en cada una una pregunta sobre el documento.
   Comprueba que las dos usan el documento y respetan la instrucción sin que la repitas.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Elige el *chatbot* que ya uses para ese tema: los cuatro tienen proyectos en su plan gratuito.
- Si vas a trabajar con muchos documentos, mira primero el límite de archivos o de fuentes de tu
  plan.
- Si quieres compartir el proyecto con otras personas, comprueba que tu plan lo permite.

**Cuándo no:**

- Si con el plan gratuito necesitas más proyectos de los que admite, agrupa temas en lugar de
  repartirlos en varios *chatbots*: tendrás el material disperso.
- Si los documentos son confidenciales, no los subas sin comprobar antes qué permite tu empresa y la
  política de privacidad del servicio. Lo verás en el [Módulo 6](../06-uso-responsable/02-los-controles-de-privacidad-en-los-chatbots-de-hoy.md).

## Resumen

- ChatGPT, Claude y Vibe los llaman proyectos, y Gemini, cuadernos.
- Los cuatro los ofrecen en el plan gratuito, con límites distintos: de archivos en ChatGPT, de
  proyectos en Claude y según el plan en Gemini y Vibe.
- Todos reúnen conversaciones, documentos e instrucciones del proyecto, que mandan sobre las
  generales.
- Se diferencian en cómo tratan los documentos que no caben, en si una conversación sabe de las
  otras y en si se pueden compartir.

## Siguiente lección

[Instrucciones personalizadas](03-instrucciones-personalizadas.md)
