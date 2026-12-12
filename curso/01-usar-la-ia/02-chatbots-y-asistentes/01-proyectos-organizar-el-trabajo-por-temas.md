---
id: 01-02-01
titulo: 'Proyectos: organizar el trabajo por temas'
parte: 01
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Proyectos: organizar el trabajo por temas

## Qué vas a aprender

- Qué problema resuelven los proyectos de un *chatbot* y qué reúnen.
- Cómo funciona un proyecto visto desde fuera: qué recibe el *chatbot* en cada conversación.
- Cuándo merece la pena crear un proyecto y cuándo basta con una conversación suelta.

## La idea clave

Un **[proyecto](../../glosario.md#p)** es una carpeta de trabajo dentro del *chatbot*: agrupa las
conversaciones de un mismo tema y les da a todas los mismos documentos y las mismas instrucciones.
Así no tienes que repetir en cada conversación quién eres, qué quieres y con qué material trabajas.

## Explicación

Si todavía no has usado un *[chatbot](../../glosario.md#c)*, empieza por la lección
[Si nunca has usado un chatbot...](../01-que-es-la-ia-hoy/00-si-nunca-has-usado-un-chatbot.md) del
Módulo 1, que explica cómo abrir una conversación y adjuntar un archivo. Aquí partimos de ahí.

### El problema: cada conversación empieza de cero

Cuando usas un *chatbot* para algo más que una pregunta suelta, pronto aparece un patrón molesto.
Preparas un informe a lo largo de una semana, y cada vez que abres una conversación nueva tienes que
volver a pegar el borrador, volver a explicar para quién es y volver a pedir el mismo tono. Si no lo
haces, el *chatbot* responde como si no supiera nada del tema, porque, en esa conversación, no lo
sabe.

Además, el historial se llena de conversaciones mezcladas: la del informe, la de la receta de la
cena, la de la duda de la hoja de cálculo. Encontrar la que buscas se vuelve difícil.

Los proyectos resuelven las dos cosas a la vez: ordenan y dan [contexto](../../glosario.md#c).

### Qué reúne un proyecto

Cada producto lo presenta a su manera, pero casi todos los proyectos tienen tres piezas:

| Pieza                 | Qué es                                                              | Para qué sirve                                      |
| --------------------- | ------------------------------------------------------------------- | --------------------------------------------------- |
| Conversaciones        | Las conversaciones que abres dentro del proyecto                    | Tener junto todo lo que has hablado sobre un tema   |
| Documentos o fuentes  | Archivos o textos que subes una vez al proyecto                     | Que el *chatbot* trabaje con tu material, no solo con lo que aprendió |
| Instrucciones         | Un texto con indicaciones que valen para todas las conversaciones   | No repetir quién eres, qué buscas ni cómo lo quieres |

Las instrucciones tienen tanto peso que les dedicamos la lección
[Instrucciones personalizadas](03-instrucciones-personalizadas.md). Aquí basta con saber que un
proyecto puede tener las suyas.

### Cómo funciona visto desde fuera

No hace falta saber cómo está construido un *chatbot* por dentro para entender un proyecto. Desde
fuera, funciona así: cada vez que escribes en una conversación del proyecto, el *chatbot* recibe tu
mensaje **y además** las instrucciones del proyecto y el contenido de sus documentos, o los
fragmentos de esos documentos que vienen al caso. Es como si alguien pegara por ti, en cada
conversación, la misma carpeta de material antes de tu pregunta.

De ahí salen tres consecuencias prácticas:

- **El proyecto no le enseña nada al modelo.** El modelo no aprende tus documentos ni cambia con
  ellos. Solo los recibe como contexto cada vez. Si quitas un documento, deja de tenerlo.
- **Los documentos ocupan sitio.** Todo lo que recibe el modelo cabe en un espacio limitado, la
  [ventana de contexto](../../glosario.md#v) que viste en la lección
  [La ventana de contexto](../01-que-es-la-ia-hoy/06-la-ventana-de-contexto.md) del Módulo 1. Muchos documentos largos pueden no caber enteros, y entonces el *chatbot* consulta solo las
  partes que le parecen relevantes. Por eso conviene subir lo necesario, no todo lo que tengas.
- **Las conversaciones siguen siendo independientes.** Que dos conversaciones estén en el mismo
  proyecto no significa que una sepa lo que se dijo en la otra. Comparten el material y las
  instrucciones, no lo hablado. Algunos productos empiezan a ofrecer que una conversación consulte
  las demás del proyecto, pero no lo des por hecho: lo verás en la lección siguiente.

### Tres formas de usar un proyecto

Los proyectos sirven para casi cualquier tema que vaya a durar más de una conversación. Estos son
los tres usos más frecuentes:

1. **Un trabajo con principio y fin.** Un informe, una mudanza, la preparación de un examen. El
   proyecto guarda el material y las conversaciones mientras dura, y luego lo archivas.
2. **Un área que se repite.** Tus correos de atención al cliente, las clases que preparas cada
   semana, la contabilidad de casa. El proyecto tiene las instrucciones de siempre, como el tono o
   el formato, y los documentos de referencia, como una política o una plantilla.
3. **Una base de consulta.** Un manual, un reglamento, el material de un curso. El proyecto sirve
   para hacer preguntas sobre esos documentos y obtener respuestas que se apoyan en ellos.

## Ejemplos

### En el proyecto conductor

En el Módulo 1 preguntaste por el basilisco de _El Bestiario_ y tuviste que pegar la descripción del
mundo en cada conversación para que el *chatbot* no se inventara la respuesta. Con un proyecto, subes
una vez el [canon](../../../proyectos/el-bestiario/README.md) como documento, añades una instrucción
como "responde solo con lo que diga el canon", y cualquier conversación nueva del proyecto ya
conoce Confluencia. Es exactamente lo que harás en la práctica de este módulo,
[Configura tu asistente](22-configura-tu-asistente.md).

### En el mundo real

Una persona de recursos humanos crea un proyecto "Dudas de la plantilla" con el convenio colectivo,
el calendario laboral y la política de vacaciones. Cuando un compañero le pregunta cuántos días le
quedan por un permiso, abre una conversación en el proyecto y pide la respuesta con la cita del
artículo del convenio. No tiene que buscar ni pegar el convenio cada vez.

### Contraejemplo o caso límite

Una persona sube a un proyecto cuarenta informes anuales completos para preguntar "¿cómo ha
evolucionado la empresa?". Las respuestas salen vagas y a veces mezclan años. El material no cabe
entero en lo que el modelo puede atender a la vez, y la pregunta es tan amplia que el *chatbot* no
sabe qué partes consultar. Con los cinco informes que importan y una pregunta concreta, el resultado
mejora mucho.

## Pruébalo

Calcula unos 5 minutos. No necesitas ningún *chatbot*: es un ejercicio de papel.

1. Repasa tus últimas diez conversaciones con un *chatbot*, o piensa en las tareas para las que
   quieres usarlo.
2. Agrúpalas por tema. ¿Cuáles serían un proyecto? ¿Qué documentos y qué instrucciones tendría cada
   uno?
3. Quédate con un proyecto candidato. Lo crearás de verdad en la lección siguiente.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando un tema va a ocupar varias conversaciones, a lo largo de días o semanas.
- Cuando trabajas siempre con los mismos documentos de referencia.
- Cuando repites las mismas indicaciones de tono, formato o público al empezar cada conversación.

**Cuándo no:**

- Para una pregunta suelta que no tiene continuación: una conversación normal es más rápida.
- Cuando el material es enorme y quieres preguntas que lo abarquen todo: el proyecto no hace que el
  modelo lea más de lo que cabe. Elige los documentos que importan.
- Cuando los documentos tienen datos personales o confidenciales que no debes subir al servicio.
  Subirlos a un proyecto es igual que pegarlos en una conversación.

## Resumen

- Un proyecto agrupa conversaciones de un tema y les da los mismos documentos e instrucciones.
- Desde fuera, el *chatbot* recibe ese material junto a tu mensaje en cada conversación del proyecto.
- El modelo no aprende nada: si quitas el material, deja de tenerlo, y lo que subes ocupa sitio en
  el contexto.
- Las conversaciones del proyecto comparten material, no lo que se habló en cada una.
- Sirve para trabajos con principio y fin, áreas que se repiten y bases de consulta.

## Siguiente lección

[Proyectos en los chatbots de hoy](02-proyectos-en-los-chatbots-de-hoy.md)
