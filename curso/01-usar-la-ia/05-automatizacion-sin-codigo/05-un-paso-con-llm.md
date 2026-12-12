---
id: 01-05-05
titulo: 'Un paso con LLM'
parte: 01
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-05-02, 01-03-05]
volatilidad: estable
revisado: 2026-12
---

# Un paso con LLM

## Qué vas a aprender

- Qué tareas hace bien un modelo de lenguaje dentro de un flujo.
- Cómo escribir el *prompt* de un paso para que el resto del flujo pueda usar su respuesta.
- Por qué la misma entrada puede dar respuestas distintas y cómo protege eso tu flujo.

## La idea clave

Un paso con LLM es un *prompt* que se ejecuta solo, cada vez que salta el disparador, con los datos del
flujo dentro. Como nadie lee la respuesta antes del paso siguiente, el *prompt* tiene que pedir un
formato fijo, y el flujo tiene que comprobar que la respuesta lo cumple antes de usarla.

## Explicación

Hasta ahora has escrito *prompts* para leer tú la respuesta. Si el *chatbot* se iba por las ramas, lo
corregías en el mensaje siguiente. Dentro de un flujo no hay mensaje siguiente: la respuesta del
modelo va directa al paso de después, que espera algo concreto. Si el paso siguiente tiene que poner
la decisión en una columna de la hoja de cálculo, necesita una palabra, no un párrafo amable.

### Qué hace bien un paso con LLM

Los pasos con LLM brillan en cuatro tareas, las mismas que viste en la lección
[Qué tareas se pueden automatizar](01-que-tareas-se-pueden-automatizar.md):

- **Clasificar** un texto en una lista cerrada de categorías.
- **Extraer** datos concretos de un texto libre: nombres, fechas, importes.
- **Resumir** un texto largo en un formato fijo.
- **Redactar un borrador** que alguien revisará.

Y lo hacen peor en otras: calcular con exactitud, recordar datos que no están en el *prompt* o
decidir algo que exige información que el modelo no tiene. Si un paso necesita sumar importes, usa
las funciones de la plataforma, no el modelo.

### El *prompt* de un paso

Se escribe con las mismas piezas que aprendiste en el
[Módulo 3](../03-prompting-de-usuario/01-anatomia-de-un-buen-prompt.md): rol, tarea, contexto, ejemplos
y formato de salida. Dos piezas pesan más que en un chat:

- **El contexto fijo.** Todo lo que el modelo necesita para decidir tiene que ir en el *prompt*: las
  reglas, las categorías, los criterios. El modelo no puede preguntarte.
- **El formato de salida.** Como viste en
  [Formato de salida](../03-prompting-de-usuario/05-formato-de-salida.md), puedes pedir campos con
  nombre y una lista cerrada de valores. En un flujo es obligatorio: pide exactamente los campos que
  usarán los pasos siguientes, con sus valores posibles, y nada más.

Los datos del flujo se insertan en el *prompt* como campos del disparador o de pasos anteriores. En el
editor de la plataforma, el *prompt* es un texto fijo con huecos que se rellenan en cada ejecución.

Si tienes una [biblioteca de *prompts*](../03-prompting-de-usuario/08-tu-biblioteca-de-prompts.md),
guarda allí también los *prompts* de tus flujos: son los que más vale la pena tener versionados, porque
se ejecutan sin que los mires.

### La misma entrada, respuestas distintas

Un modelo de lenguaje no responde siempre lo mismo a la misma entrada. En un chat apenas importa; en
un flujo, sí. Un día devuelve `aceptable` y otro, `Aceptable.` con mayúscula y un punto, y la
condición del paso siguiente, que esperaba `aceptable`, ya no se cumple. Tres defensas:

1. **Pide valores cerrados** y dilos exactamente como los quieres, en minúsculas y sin puntos.
2. **Da una salida para la duda.** Si el modelo no está seguro, que pueda responder `revisar` en lugar
   de forzar una decisión.
3. **Comprueba la respuesta en el flujo.** Una condición después del paso deja pasar solo las
   respuestas con un valor de la lista; las demás van a una ruta de error, como verás en la lección
   [Cuando el flujo falla](07-cuando-el-flujo-falla.md).

### Cuánto cuesta

Un paso con LLM gasta según el texto que envía y el que recibe. Un *prompt* con dos páginas de reglas
gasta más en cada ejecución que uno con cinco líneas. Pon en el *prompt* lo que el modelo necesita y no
más, y pide respuestas cortas.

## Ejemplos

### En el proyecto conductor

El paso del flujo de propuestas de criatura. Lo que va entre llaves son los campos del formulario, que
la plataforma rellena en cada ejecución:

```text
Revisas propuestas de criaturas para El Bestiario, un mundo de fantasía con
criaturas de la mitología y el folclore.

Regiones del canon:
- Las Islas Áureas (tradición grecorromana)
- Los Fiordos Grises (tradición nórdica)
- Las Brumas Verdes (tradición celta)
- Las Brañas (folclore del norte de la península ibérica)
- Los Bosques de Abedul (tradición eslava)
- Las Islas del Alba (tradición japonesa)
- La Tierra entre Ríos (tradición mesopotámica)

Reglas. Se rechaza una propuesta si:
- es una figura sagrada de una religión que hoy se practica;
- procede de un juego, una película o una saga moderna, no de la tradición;
- no indica ninguna fuente antigua o folclórica.

Propuesta:
- Nombre: {nombre}
- Tradición: {tradicion}
- Fuente: {fuente}
- Descripción: {descripcion}

Responde solo con estas tres líneas, sin nada más:
region: <nombre exacto de una región de la lista, o ninguna>
decision: <aceptable, revisar o rechazar>
motivo: <una frase>

Si no estás seguro de alguna regla, la decisión es revisar.
```

Una propuesta del *nuberu*, el señor de las tormentas, con fuente "folclore asturiano", debería
devolver la región de Las Brañas y `aceptable`. Una de un personaje de un videojuego, `rechazar`.

### En el mundo real

Un servicio técnico recibe correos de clientes. Un paso con LLM devuelve tres campos: el producto, de
una lista de doce; la urgencia, `alta`, `media` o `baja`; y un resumen de una línea. El flujo usa la
urgencia para decidir a quién avisar, y el resumen para el asunto de la tarea que crea. Nadie lee el
correo completo hasta que coge la tarea.

### Contraejemplo o caso límite

Alguien escribe el *prompt* de un paso como lo escribiría en un chat: "Lee esta propuesta y dime qué
te parece". El modelo devuelve tres párrafos bien escritos. El paso siguiente, que tenía que copiar la
decisión en una columna, copia los tres párrafos. El flujo no falla, pero la hoja de revisión se
vuelve inútil. Sin formato fijo, un paso con LLM no sirve dentro de un flujo.

## Pruébalo

Escribe el *prompt* del paso con LLM de la tarea que dibujaste en la lección
[Disparadores, pasos y acciones](02-disparadores-pasos-y-acciones.md). Pruébalo antes en un *chatbot*,
pegando a mano tres entradas distintas en los huecos: una normal, una rara y una que no tenga nada que
ver. Comprueba que las tres respuestas tienen exactamente el formato pedido. Calcula unos 15 minutos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para clasificar, extraer, resumir o preparar borradores dentro de un flujo.
- Cuando puedes escribir en el *prompt* todo lo que el modelo necesita para decidir.

**Cuándo no:**

- Para cálculos exactos o para transformar datos que la plataforma ya sabe transformar.
- Para decisiones que no tolerarían un error sin una persona que revise.

## Resumen

- Un paso con LLM es un *prompt* fijo con huecos que se rellenan en cada ejecución.
- Todo el contexto necesario va en el *prompt*, porque el modelo no puede preguntar.
- Pide campos con nombre y valores cerrados, con una salida para la duda.
- La misma entrada puede dar respuestas distintas: comprueba la respuesta antes de usarla.
- Cada ejecución gasta según el texto: escribe *prompts* ajustados y pide respuestas cortas.

## Siguiente lección

[El paso con LLM en las plataformas de hoy](06-el-paso-con-llm-en-las-plataformas-de-hoy.md)
