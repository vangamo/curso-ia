---
id: 01-02-19
titulo: 'Tareas programadas'
parte: 01
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Tareas programadas

## Qué vas a aprender

- Qué es una tarea programada y qué problema resuelve.
- Cómo funciona vista desde fuera: qué se programa, cuándo se ejecuta y cómo te llega el resultado.
- Dónde acaba lo que puede hacer un *chatbot* solo y empieza la automatización.

## La idea clave

Una **[tarea programada](../../glosario.md#t)** es una petición que el *chatbot* ejecuta solo, a una
hora fijada, una vez o de forma periódica, y cuyo resultado te avisa de que está listo. Es la forma
más sencilla de que el *chatbot* trabaje sin que estés delante.

## Explicación

### El problema: el *chatbot* solo responde cuando le escribes

Hasta ahora, todo lo que has visto en este módulo empieza contigo: escribes, el *chatbot* responde.
Pero muchas tareas útiles se repiten: un resumen de noticias de tu sector cada mañana, un recordatorio
del plazo de un trámite, una propuesta de menú para la semana cada domingo. Si tienes que acordarte de
pedirlas, pierden la mitad de su valor.

Las tareas programadas le dan la vuelta: le dices una vez qué quieres y cuándo, y el *chatbot* lo hace
solo.

### Cómo funciona vista desde fuera

Una tarea programada tiene tres piezas:

1. **Qué hacer.** La petición, igual que la escribirías en una conversación: "busca las noticias más
   importantes sobre energía renovable en España de las últimas 24 horas y resúmelas en cinco
   puntos".
2. **Cuándo.** Una vez, en una fecha y hora, o de forma periódica: cada día a las 8, cada lunes, el
   primer día de cada mes.
3. **Cómo te llega.** Una notificación en el móvil, un correo o un aviso en el propio *chatbot*, con
   un enlace a la conversación donde está el resultado.

Normalmente se crean de dos formas: pidiéndolo en la conversación ("recuérdame cada viernes...") o
desde una página de tareas, donde también se ven, se pausan, se editan y se borran.

Lo que hace el *chatbot* a esa hora es lo mismo que haría si se lo pidieras tú en ese momento: puede
buscar en internet, escribir un texto o usar la memoria y las instrucciones que tengas configuradas.
Por eso la tarea es tan buena como la petición: si la escribes vaga, recibirás cada día algo vago.

### Dónde está el límite

Una tarea programada de un *chatbot* es sencilla a propósito:

- **Se dispara por la hora, no por un suceso.** "Cada día a las 8" sí; "cuando llegue un correo de
  este cliente" es otra cosa, aunque algunos productos empiezan a ofrecerlo en sus planes de pago.
- **Hace un solo encargo y te entrega el resultado.** No encadena pasos en distintas aplicaciones,
  como guardar el resumen en una hoja de cálculo y enviarlo a tu equipo.

Cuando necesitas disparadores por sucesos o varios pasos entre aplicaciones, ya no es una tarea
programada, sino una automatización. La verás en el
[Módulo 5](../05-automatizacion-sin-codigo/README.md). Y cuando el *chatbot* decide por sí mismo una
serie de pasos para cumplir un objetivo, es un agente, el tema del
[Módulo 4](../04-agentes-desde-el-usuario/README.md).

### Qué conviene vigilar

- **Que siga teniendo sentido.** Una tarea olvidada sigue ejecutándose y gastando tu cuota de uso.
  Revisa de vez en cuando tu lista de tareas.
- **La frescura de los datos.** Algunos productos preparan el resultado un rato antes de la hora de
  entrega, y un dato que cambia muy deprisa puede llegarte desfasado.
- **Que nadie revisa antes que tú.** El resultado no lo comprueba nadie: léelo con el mismo cuidado
  que una respuesta normal.

## Ejemplos

### En el proyecto conductor

Si diriges una partida semanal en el mundo de _El Bestiario_, programa una tarea para cada jueves:
"Propón una criatura del canon para la partida de esta semana, con una idea de encuentro". El viernes
llegas a la partida con material nuevo. Para que la criatura sea del canon y no inventada, la
petición tiene que incluir la lista de criaturas, porque la tarea solo sabe lo que le das.

### En el mundo real

Una persona que trabaja en comunicación de una empresa de energía programa una tarea diaria a las
7:30: "Resume en cinco puntos las noticias de las últimas 24 horas sobre el sector eléctrico en
España, con enlaces". A las 8, cuando abre el portátil, tiene el resumen esperando en el móvil.

### Contraejemplo o caso límite

Alguien programa una tarea para que "cuando un cliente me escriba quejándose, le respondas pidiendo
disculpas". La tarea no puede leer su correo ni dispararse cuando llega un mensaje: solo se ejecuta a
una hora. Lo que busca es una automatización, con un disparador y varios pasos, y además una que
conviene que revise una persona.

## Pruébalo

Calcula unos 5 minutos, sobre papel.

1. Piensa en algo que te gustaría recibir de forma periódica: un resumen, un recordatorio, una
   propuesta.
2. Escribe la petición completa, el momento ("cada lunes a las 9") y cómo quieres recibirlo.
3. Comprueba que no necesita un suceso ni varios pasos entre aplicaciones. Si los necesita, guárdala
   para el Módulo 5.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para resúmenes periódicos de noticias, precios o novedades de un tema.
- Para recordatorios que necesitan algo de contexto, no solo una alarma.
- Para propuestas recurrentes: menús, ideas, preguntas de repaso.

**Cuándo no:**

- Cuando la tarea depende de un suceso, como un correo o un cambio en un documento: es una
  automatización.
- Cuando el resultado tiene que ser exacto y nadie lo va a revisar.
- Para un simple aviso sin contenido: la alarma del móvil es más fiable.

## Resumen

- Una tarea programada es una petición que el *chatbot* ejecuta solo a una hora fijada.
- Tiene tres piezas: qué hacer, cuándo y cómo te llega el resultado.
- Se dispara por la hora y hace un solo encargo; los sucesos y los varios pasos son automatización.
- Revisa tus tareas de vez en cuando y lee sus resultados con cuidado.

## Siguiente lección

[Las tareas programadas en los chatbots de hoy](20-las-tareas-programadas-en-los-chatbots-de-hoy.md)
