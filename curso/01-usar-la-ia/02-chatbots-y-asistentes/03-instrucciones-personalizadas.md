---
id: 01-02-03
titulo: 'Instrucciones personalizadas'
parte: 01
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-02-01]
volatilidad: estable
revisado: 2026-12
---

# Instrucciones personalizadas

## Qué vas a aprender

- Qué son las instrucciones personalizadas y qué problema resuelven.
- En qué se diferencian las instrucciones de tu cuenta y las de un proyecto, y cuál manda.
- Qué conviene escribir en ellas y qué no.

## La idea clave

Las **[instrucciones personalizadas](../../glosario.md#i)** son un texto fijo que el *chatbot* tiene
en cuenta en todas tus conversaciones, sin que lo repitas. Sirven para lo que siempre es igual,
como quién eres, en qué idioma quieres las respuestas o con qué formato, y no para describir la
tarea de hoy.

## Explicación

### El problema: repetir lo mismo en cada conversación

Hay cosas que le dirías a un *chatbot* al principio de casi cualquier conversación: "trabajo en una
gestoría", "respóndeme en castellano de España", "no uses listas si no te las pido", "explícamelo
sin tecnicismos". Si no lo dices, el *chatbot* responde con sus opciones por defecto, que pensaron
para todo el mundo y no para ti. Si lo dices, lo repites cada día.

Las instrucciones personalizadas guardan ese texto una vez y lo aplican siempre.

### Cómo funcionan vistas desde fuera

Funcionan igual que los documentos de un proyecto, que viste en la lección
[Proyectos: organizar el trabajo por temas](01-proyectos-organizar-el-trabajo-por-temas.md): el
*chatbot* recibe tu mensaje y, además, el texto de las instrucciones. No cambian el modelo ni le
enseñan nada. Si las borras, el *chatbot* vuelve a su comportamiento por defecto.

Por eso las instrucciones son una petición, no una regla que el modelo no pueda saltarse. Casi
siempre las sigue, pero en una conversación larga, o si tu mensaje pide lo contrario, puede
apartarse de ellas. Lo que pides en el mensaje del momento suele pesar más que lo que dicen las
instrucciones.

### Dos niveles: tu cuenta y cada proyecto

Casi todos los *chatbots* ofrecen instrucciones en dos sitios:

| Nivel        | Dónde se aplican                            | Qué conviene poner                                          |
| ------------ | ------------------------------------------- | ----------------------------------------------------------- |
| Tu cuenta    | En todas tus conversaciones                 | Lo que vale siempre: quién eres, idioma, tono, formato      |
| Un proyecto  | Solo en las conversaciones de ese proyecto | Lo propio de ese tema: el público, el material, las normas  |

Cuando las dos chocan, **manda la del proyecto**, porque es la más concreta. Si en tu cuenta pides
respuestas breves y en el proyecto de informes pides respuestas detalladas, en ese proyecto las
tendrás detalladas.

Algunos *chatbots* añaden un tercer recurso: asistentes personalizados con nombre propio, que
combinan instrucciones y documentos y que puedes usar o compartir como si fueran otro *chatbot*. Son
un proyecto empaquetado para usarlo una y otra vez. Cada producto los llama de una forma y cambian a
menudo, así que los verás en la lección siguiente.

### Qué escribir y qué no

Unas buenas instrucciones son cortas, concretas y estables. Responden a tres preguntas:

1. **Quién eres y qué haces.** "Soy profesora de secundaria de Biología." Ayuda al *chatbot* a elegir
   ejemplos y nivel.
2. **Cómo quieres las respuestas.** Idioma, tono, extensión y formato: "en castellano de España,
   tuteando, con frases cortas y sin emojis".
3. **Qué evitar.** "No inventes referencias bibliográficas; si no sabes algo, dilo."

Y conviene dejar fuera:

- **La tarea de hoy.** "Prepárame el examen del tema 4" va en el mensaje, no en las instrucciones.
  Si la dejas ahí, aparecerá en todas las conversaciones, aunque no venga a cuento.
- **Datos sensibles.** Las instrucciones se envían en cada conversación. No pongas contraseñas,
  datos de salud ni nada que no pegarías en un mensaje.
- **Listas interminables.** Cuantas más indicaciones, más fácil es que choquen entre sí o que el
  *chatbot* atienda solo a algunas. Si una indicación es solo para un tema, llévala a su proyecto.

Cómo redactar peticiones eficaces en general, con técnicas concretas, es el tema del
[Módulo 3](../03-prompting-de-usuario/README.md). Aquí basta con estas tres preguntas.

## Ejemplos

### En el proyecto conductor

En un proyecto para _El Bestiario_, las instrucciones podrían decir: "Responde solo con lo que diga
el documento del canon. Si algo no está en el canon, di que no lo sabes en lugar de inventarlo.
Cuando cites una criatura, indica su región". La última frase es propia de este proyecto y no tendría
sentido en tu cuenta. La primera es la que convierte el proyecto en un guardián del canon, como harás
en la práctica de este módulo.

### En el mundo real

Un abogado pone en las instrucciones de su cuenta: "Soy abogado laboralista en España. Cuando cites
una norma, indica el artículo y la fecha de la versión que usas, y avisa si puede haber cambiado".
Ya no tiene que recordarlo en cada consulta, y las respuestas llegan con la referencia que necesita
comprobar.

### Contraejemplo o caso límite

Una persona escribe en las instrucciones de su cuenta "Contesta siempre en formato de correo
electrónico formal", porque esa semana redacta muchos correos. Días después pregunta cómo se calcula
un porcentaje y recibe un correo con saludo y despedida. La indicación era de una tarea, no de todas:
su sitio era un proyecto de correos o el propio mensaje.

## Pruébalo

Calcula unos 5 minutos, otra vez sobre papel.

1. Escribe un borrador de instrucciones para tu cuenta, de no más de cinco líneas, que responda a las
   tres preguntas: quién eres, cómo quieres las respuestas y qué evitar.
2. Repasa cada línea. ¿Vale para cualquier conversación? Si no, apúntala para un proyecto.
3. Guarda el borrador: lo pondrás en un *chatbot* en la lección siguiente.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando te descubres repitiendo la misma indicación al empezar muchas conversaciones.
- Cuando quieres un idioma, un tono o un formato distinto del que da el *chatbot* por defecto.
- Cuando un tema tiene normas propias: en ese caso, en las instrucciones de su proyecto.

**Cuándo no:**

- Para la tarea concreta de hoy: va en el mensaje.
- Para datos sensibles o confidenciales.
- Si compartes la cuenta con otras personas: las instrucciones se aplicarán también a sus
  conversaciones.

## Resumen

- Las instrucciones personalizadas son un texto fijo que el *chatbot* recibe en todas tus
  conversaciones.
- No cambian el modelo: son una petición que casi siempre sigue, pero que tu mensaje puede
  contradecir.
- Hay instrucciones de cuenta y de proyecto; cuando chocan, manda la del proyecto.
- Escribe quién eres, cómo quieres las respuestas y qué evitar; deja fuera la tarea de hoy y los
  datos sensibles.

## Siguiente lección

[Instrucciones personalizadas en los chatbots de hoy](04-instrucciones-personalizadas-en-los-chatbots-de-hoy.md)
