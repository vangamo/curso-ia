---
id: 02-01-21
titulo: "Aprender Python con un asistente de IA"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-06-05, 02-01-09]
volatilidad: estable
revisado: 2026-12
---

# Aprender Python con un asistente de IA

## Qué vas a aprender

- Cómo pedir a un asistente de IA que te explique código y errores en lugar de darte la solución.
- Cómo revisar el código que te propone antes de usarlo.
- Cuándo tiene sentido pedir directamente la solución y cuándo no.

## La idea clave

Un asistente de IA es el mejor profesor particular de programación que has tenido, y también la forma
más rápida de no aprender nada. La diferencia está en qué le pides: si le pides explicaciones, pistas y
revisiones, aprendes; si le pides el programa hecho, solo copias. Mientras aprendes, el trabajo de
pensar tiene que ser tuyo.

## Explicación

### El riesgo: entender al leer no es saber escribir

En la lección [Delegar sin perder práctica](../../01-usar-la-ia/06-uso-responsable/05-delegar-sin-perder-practica.md)
viste el riesgo general de delegar en la IA las tareas que quieres seguir sabiendo hacer. Con la
programación es especialmente traicionero, por una ilusión: cuando lees un programa resuelto, lo
entiendes, y te parece que podrías haberlo escrito. No es así. Escribir exige decidir la estructura,
recordar la sintaxis y equivocarse, y es al equivocarte y corregir cuando aprendes.

Si cada vez que te atascas pides el código entero, terminarás el módulo con muchos programas que
funcionan y sin ser capaz de escribir uno. Y sin esa capacidad tampoco podrás hacer lo que prometía la
lección [Agentes de código](../../01-usar-la-ia/04-agentes-desde-el-usuario/09-agentes-de-codigo.md):
revisar lo que escribe un agente.

Esta lección no repite esos riesgos: te da formas concretas de usar el asistente para aprender Python.
Sirve cualquier *chatbot* de los que conociste en la Parte I.

### Pedir explicaciones, no soluciones

La regla básica es decirle al asistente que estás aprendiendo y qué quieres de él. Por ejemplo, con las
instrucciones personalizadas o al principio de la conversación:

> Estoy aprendiendo Python desde cero. Cuando te pregunte algo, explícame la idea y dame una pista o
> un ejemplo distinto de mi problema, pero no me escribas la solución a menos que te la pida
> expresamente. Si te enseño mi código, dime qué falla y por qué, sin reescribirlo.

Con ese marco, estas son las peticiones que más ayudan:

| Para | Pide algo como |
| --- | --- |
| Entender un concepto | "Explícame qué hace `self` en una clase de Python, con un ejemplo que no sea de criaturas" |
| Entender código ajeno | "Explícame línea a línea qué hace esta función" (y pega solo la función) |
| Desatascarte | "Quiero sumar los atributos de cada criatura. No me des el código: ¿qué estructura de Python me conviene usar?" |
| Comprobar tu idea | "Pienso resolverlo con un diccionario de listas. ¿Es buena idea? ¿Qué problema puedo tener?" |
| Practicar | "Ponme tres ejercicios cortos sobre comprensiones de listas, de dificultad creciente, sin soluciones" |

Fíjate en el último: el asistente también sirve para generar práctica a tu medida, que es justo lo que
falta cuando aprendes por tu cuenta.

### Entender un error

Los errores son el momento en que más se aprende y en el que más tentador es pedir el arreglo. Antes
de preguntar, haz tu parte: lee la traza de abajo arriba, como en
[Errores y excepciones](09-errores-y-excepciones.md), localiza la línea y formula una hipótesis.
Después pregunta por la causa, no por el arreglo:

> Mi programa da este error: `KeyError: 'tamano'` en la línea `return card["tamano"]`. Creo que la
> clave no existe en el diccionario, pero la ficha sí tiene `tamano`. No me des la solución: ¿qué
> debería comprobar?

Con esa pregunta, el asistente te orienta ("mira qué claves tiene `card` con `print(card.keys())`") y
llegas tú a la causa: `tamano` está dentro de `tradicion`. La próxima vez que veas un `KeyError` en un
diccionario anidado, lo reconocerás.

Al pegar errores o código, recuerda lo que viste en
[Qué no compartir con un asistente](../../01-usar-la-ia/06-uso-responsable/01-que-no-compartir-con-un-asistente.md):
no pegues nunca tu fichero `.env`, una clave de API ni datos de tu empresa. Una traza no suele
contenerlos, pero revisa antes de pegar.

### Revisar el código que te propone

Cuando sí le pides código, al asistente o a un agente de código, revísalo antes de usarlo. Con lo que
sabes al final de este módulo, estas comprobaciones están a tu alcance:

1. **¿Lo entiendes línea a línea?** Si hay una línea que no sabrías explicar, pregunta por ella antes
   de seguir. Código que no entiendes es código que no puedes arreglar.
2. **¿Hace lo que pediste, y solo eso?** Los asistentes tienden a añadir cosas: opciones que no
   pediste, comprobaciones de más o cambios en partes que no tocaban.
3. **¿Usa lo que ya tienes?** A veces reinventa algo que ya está en tu código o en la biblioteca
   estándar, o importa una biblioteca que no tienes instalada.
4. **¿Sigue funcionando?** Ejecútalo con un caso que conozcas y, si el programa tiene pruebas, ejecuta
   `uv run pytest`, como en [Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md).
5. **¿Se inventa algo?** Los modelos pueden usar funciones o parámetros que no existen en la versión
   de la biblioteca que tienes, con total seguridad. Si te suena raro, búscalo en la documentación.

Cómo encaja un asistente o un agente de código en el flujo de trabajo de un proyecto, con ramas,
revisión del diff y pruebas antes de cada *commit*, lo verás en
[Desarrollo asistido por IA](../03-entorno-de-desarrollo/13-desarrollo-asistido-por-ia.md), en el
Módulo 3.

### Cuándo pedir la solución

Pedir la solución no está prohibido. Tiene sentido cuando:

- **Ya lo has intentado de verdad** y llevas un rato atascado: ver la solución entonces enseña, porque
  sabes exactamente qué te faltaba. Después, cierra la solución y vuelve a escribirlo tú.
- **No es lo que estás aprendiendo.** Si tu práctica trata de herramientas para un LLM y necesitas una
  expresión para quitar las tildes de un texto, pedirla es razonable.
- **Ya sabes hacerlo** y solo quieres ahorrar tiempo: es el uso profesional normal, como verás en el
  Módulo 3.

Y no tiene sentido cuando el ejercicio existe precisamente para que aprendas eso, como las prácticas y
el repaso de este módulo.

## Ejemplos

### En el proyecto conductor

En la práctica [Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md) tendrás que añadir una
herramienta nueva. Un buen uso del asistente es preguntarle: "Tengo dos herramientas que leen las
fichas del canon y quiero añadir una que busque criaturas por rasgo. ¿Qué tendría que cambiar en mi
programa, en general? No me escribas el código". Te responderá que necesitas la función, su
descripción en la lista de herramientas y su entrada en el diccionario que las relaciona con su nombre.
Eso te da el mapa; el código lo escribes tú, y luego puedes pedirle que lo revise.

### En el mundo real

Una persona del equipo de análisis de datos aprende pandas para dejar de hacer informes a mano.
Durante un mes se pone una regla: primero lo intenta por su cuenta, como mucho veinte minutos, y
después pregunta al asistente por el concepto, no por el código. Al final del mes escribe sin ayuda
los informes habituales, y usa el asistente para lo que no sabe, como leer un formato de fichero
nuevo, y para revisar su código antes de compartirlo.

### Contraejemplo o caso límite

Imagina que resuelves todas las lecciones del módulo pegando cada enunciado en un *chatbot*. Todos
tus programas funcionan. En la prueba de nivel, sin asistente, no consigues escribir un bucle que
recorra un diccionario. Lo que has practicado durante semanas es copiar y pegar, y eso es lo que sabes
hacer.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Pide explicaciones de conceptos, de código ajeno y de errores, después de intentar entenderlos tú.
- Pide pistas, ejercicios de práctica y revisiones de tu código.
- Pide la solución cuando ya lo has intentado, cuando no es lo que estás aprendiendo o cuando ya sabes
  hacerlo.

**Cuándo no:**

- No pidas la solución de un ejercicio cuyo objetivo es que aprendas a escribirla.
- No uses código que no entiendes línea a línea.
- No pegues claves, ficheros `.env` ni datos de tu trabajo en el asistente.

## Resumen

- Leer código resuelto da la ilusión de saber escribirlo; se aprende al escribir y equivocarse.
- Dile al asistente que estás aprendiendo y pídele explicaciones, pistas, ejercicios y revisiones.
- Ante un error, lee tú la traza primero y pregunta por la causa, no por el arreglo.
- Revisa todo código propuesto: que lo entiendes, que hace solo lo pedido y que las pruebas pasan.

## Siguiente lección

[Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md)
