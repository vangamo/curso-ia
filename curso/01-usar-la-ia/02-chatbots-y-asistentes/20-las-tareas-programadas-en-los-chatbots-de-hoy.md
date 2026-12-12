---
id: 01-02-20
titulo: 'Las tareas programadas en los chatbots de hoy'
parte: 01
modulo: 02
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-02-19]
volatilidad: volatil
revisado: 2026-12
---

# Las tareas programadas en los chatbots de hoy

## Qué vas a aprender

- Qué *chatbots* actuales tienen tareas programadas y dónde se gestionan.
- Cuántas tareas puedes tener y con qué frecuencia, según el plan.
- Cómo te llegan los resultados.

## La idea clave

ChatGPT, Gemini y Vibe tienen una página "Scheduled" en la barra lateral para crear y gestionar
tareas programadas. ChatGPT las ofrece en el plan gratuito, con un máximo de tres tareas activas y
una ejecución al día. Claude no tiene tareas programadas en su ayuda.

## Explicación

Esta lección es de tipo herramienta: los nombres, los menús y los límites cambian cada pocos meses.
Los datos están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo
no coincide con lo que ves, manda la ayuda oficial. Qué es una tarea programada y dónde está su límite
lo tienes en la lección [Tareas programadas](19-tareas-programadas.md).

### Las tareas programadas en tres chatbots

Los nombres de los botones están tomados de la interfaz en inglés. Si usas el *chatbot* en
castellano, aparecen traducidos.

| *Chatbot*         | Nombre de la función                | Dónde está                                                                 | Plan                                                                       | Límites principales                                                                                                                    |
| ----------------- | ----------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| ChatGPT (OpenAI)  | Tareas programadas ("Scheduled tasks") | Barra lateral > "Scheduled" > "New task", o pidiéndolo en la conversación | Todos los planes, también el gratuito                                      | Tareas activas: 3 en el gratuito y en Go, 5 en Plus, 15 en Pro. En el gratuito, como mucho una vez al día; en los de pago, hasta cada hora |
| Gemini (Google)   | Programaciones ("Schedules")        | Barra lateral > "Scheduled", o pidiéndolo en la conversación               | Cuentas personales con el historial activado; se está extendiendo poco a poco | Hasta 10 programaciones activas. El resultado se prepara en la hora anterior a la entrega                                              |
| Vibe (Mistral AI) | Tareas programadas ("Schedule tasks") | Barra lateral > "Scheduled" > "New Task", o pidiéndolo en la conversación | En prueba pública; la ayuda remite a la página de precios para los límites | Una vez, a diario, semanal, mensual o anual. Solo en el modo de trabajo y solo por hora                                                |

En la ayuda de Claude consultada no hay tareas programadas.

### Cómo se ve la página de tareas

El esquema muestra la página de tareas de ChatGPT, el ejemplo principal de esta lección porque
admite tareas en el plan gratuito. Gemini y Vibe tienen una página parecida con el mismo nombre.

![Esquema de la página de tareas programadas de ChatGPT. A la izquierda, la barra lateral con la entrada "Scheduled" seleccionada. En el centro, el botón "New task" y una lista de tareas, cada una con su nombre, su frecuencia y un menú para pausarla, editarla o borrarla. La entrada "Scheduled", el botón "New task" y la frecuencia de cada tarea están destacados porque son lo que distingue una tarea programada de una conversación.](img/20-tareas-programadas-chatgpt.svg)

_Esquema de la interfaz de ChatGPT, diciembre de 2026._

### Cómo te llegan los resultados

- **ChatGPT** avisa por notificación en el móvil, por correo o por ambos, según elijas en "Settings" >
  "Notifications". Para recibir avisos en el móvil, la tarea tiene que crearse desde la aplicación
  del móvil.
- **Gemini** marca la tarea como no leída en la barra lateral y en la página "Scheduled", y envía una
  notificación al móvil.
- **Vibe** marca el resultado con un punto en la barra lateral.

### Más allá de la hora

ChatGPT permite, en los planes de pago desde Plus, tareas que se disparan por un suceso en otras
aplicaciones, como un correo de Gmail o un mensaje de Slack. Es el primer paso hacia la
automatización que verás en el [Módulo 5](../05-automatizacion-sin-codigo/README.md). Vibe pide,
además, autorizar de antemano las acciones delicadas en aplicaciones conectadas, porque la tarea se
ejecuta sin que estés delante.

### Ayuda oficial

Para el detalle de cada menú, consulta la ayuda de cada producto:

- [Scheduled tasks in ChatGPT](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt), de OpenAI.
- [Programaciones en Gemini](https://support.google.com/gemini/answer/16316416), de Google.
- [Schedule tasks](https://docs.mistral.ai/vibe/work/web/scheduled-tasks), de Mistral AI.

## Ejemplos

### En el proyecto conductor

Con la cuenta gratuita de ChatGPT, programa la propuesta semanal de criatura de la lección anterior
para cada jueves. Ocupa una de tus tres tareas activas. Si después quieres un recordatorio diario de
otra cosa, te quedan dos.

### En el mundo real

Un autónomo programa en Gemini un resumen cada lunes a las 8 con las novedades fiscales de la semana.
Como Gemini prepara el resultado en la hora anterior, una noticia publicada a las 7:45 no aparece
hasta la semana siguiente. Para lo urgente, sigue consultando la fuente oficial.

### Contraejemplo o caso límite

Alguien con el plan gratuito de ChatGPT intenta programar un aviso cada hora sobre el precio de la
luz. ChatGPT no se lo permite: en el gratuito, las tareas se ejecutan como mucho una vez al día. O
reduce la frecuencia, o usa la aplicación de su compañía eléctrica, que avisa de los precios.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de ChatGPT.

1. Crea una tarea programada con la petición que escribiste en la lección anterior, para que se
   ejecute mañana una sola vez.
2. Revisa en "Settings" > "Notifications" cómo quieres recibirla.
3. Cuando llegue el resultado, léelo y decide si la conviertes en periódica, la ajustas o la borras.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para tareas diarias o semanales con un plan gratuito, ChatGPT.
- Si ya usas Gemini y quieres más tareas activas, Gemini admite hasta diez.

**Cuándo no:**

- No esperes tareas programadas en Claude.
- No uses las tareas para datos que cambian minuto a minuto: se preparan antes de la entrega y, en el
  plan gratuito de ChatGPT, no pueden repetirse más de una vez al día.

## Resumen

- ChatGPT, Gemini y Vibe gestionan las tareas desde una página "Scheduled" en la barra lateral.
- ChatGPT gratuito admite tres tareas activas, como mucho una vez al día.
- Gemini admite hasta diez; Vibe está en prueba pública; Claude no las ofrece.
- Los resultados llegan como notificación, correo o aviso en la barra lateral.

## Siguiente lección

[Elegir el asistente y la función](21-elegir-el-asistente-y-la-funcion.md)
