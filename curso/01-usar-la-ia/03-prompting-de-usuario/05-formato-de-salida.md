---
id: 01-03-05
titulo: 'Formato de salida'
parte: 01
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-03-01]
volatilidad: estable
revisado: 2026-12
---

# Formato de salida

## Qué vas a aprender

- Qué aspectos del formato puedes pedir: forma, longitud, tono y estructura.
- Cómo pedir una estructura fija, como una tabla o una ficha, y que el modelo la respete.
- Por qué conviene decir lo que quieres en lugar de lo que no quieres.

## La idea clave

El **[formato de salida](../../glosario.md#f)** es la forma que tiene la respuesta: si es un párrafo,
una lista o una tabla, cuánto ocupa, en qué tono está escrita y qué partes tiene. Si no lo pides, el
modelo elige el suyo, que suele ser largo y lleno de listas. Pedirlo es la mejora más rápida que puedes
hacer a un *prompt*.

## Explicación

### El formato por defecto

Los *chatbots* tienen un estilo por defecto: respuestas largas, con títulos, listas con viñetas,
negritas y una frase final que ofrece más ayuda. Es un formato pensado para leer en pantalla una
respuesta a una pregunta general. No sirve si vas a pegar el resultado en un correo, en una hoja de
cálculo o en un documento con otro estilo.

El modelo no sabe dónde vas a usar la respuesta. Si se lo dices, puede adaptarla.

### Qué puedes pedir

| Aspecto | Ejemplos de petición |
| --- | --- |
| **Forma** | "Un párrafo", "una lista numerada", "una tabla con estas columnas", "un correo" |
| **Longitud** | "En tres frases", "un máximo de 100 palabras", "una línea por punto" |
| **Tono y registro** | "Formal, de usted", "cercano, tuteando", "sin tecnicismos" |
| **Estructura** | "Empieza por la conclusión", "con estos tres apartados: …" |
| **Lo que va dentro** | "Incluye la fuente de cada dato", "marca con un asterisco lo que no sepas seguro" |

La longitud es la que el modelo respeta con menos precisión: "100 palabras" puede convertirse en 80 o
en 130. Si importa, pide una unidad que se cuente mejor, como frases, puntos o líneas.

### Estructuras fijas

Cuando necesitas que muchas respuestas tengan exactamente la misma forma, describe la estructura
campo por campo o, mejor aún, da una plantilla vacía y pide que la rellene. Una plantilla es un
ejemplo sin contenido: fija la forma sin que el modelo copie el contenido de otro ejemplo.

```text
Rellena esta ficha para el producto que describo abajo. No añadas campos ni comentarios.

Nombre:
Categoría: (una de: hogar, jardín, cocina)
Precio en euros:
Descripción: (una frase)
```

Fíjate en dos detalles:

- **Los valores cerrados se dan como lista.** "Una de: hogar, jardín, cocina" evita que el modelo
  invente una categoría nueva, como "decoración".
- **"No añadas campos ni comentarios"** evita la frase de introducción ("¡Claro! Aquí tienes la
  ficha:") y la de cierre, que estorban si vas a copiar el resultado.

Los programas usan formatos más estrictos, como JSON, que también puedes pedir a un *chatbot*. Cómo se
obliga a un modelo a devolver siempre un formato válido desde un programa se ve en el módulo de
[*prompt engineering* programático](../../05-ia-generativa/04-prompt-engineering-programatico/README.md)
de la Parte V.

### Pide lo que quieres, no lo que no quieres

"No uses listas" funciona peor que "escribe en párrafos". "No seas tan largo" funciona peor que "en tres
frases". Cuando dices lo que no quieres, el modelo sabe qué evitar, pero no qué hacer en su lugar. Y
mencionar algo, aunque sea para prohibirlo, a veces hace que aparezca.

Si hay algo que de verdad tiene que evitar, combina las dos cosas: "Escribe en párrafos, sin listas".

## Ejemplos

### En el proyecto conductor

Cada criatura de _El Bestiario_ tiene una [ficha](../../../proyectos/el-bestiario/criaturas/_plantilla.md)
con una estructura fija: unos datos con valores cerrados, como el tipo, el tamaño o el hábitat, y una
descripción. Si pides a un *chatbot* "Hazme una ficha del kappa", inventará su propia estructura, con
campos distintos de los del canon y valores que no admite la plantilla.

Si en cambio le das la plantilla vacía, con la lista de valores admitidos de cada campo, y le pides
que la rellene sin añadir nada, el resultado tiene la misma forma que la
[ficha del kappa](../../../proyectos/el-bestiario/criaturas/kappa.md) del canon y puedes compararlas
campo por campo. Es lo que harás en la práctica de este módulo.

### En el mundo real

Un comercial pide cada semana un resumen de las llamadas con clientes y lo pega en el CRM. Al principio
recibe textos con títulos y negritas que tiene que limpiar. Cambia el *prompt*: "Resume la llamada en
este formato, sin nada más: Cliente: / Interés: (alto, medio o bajo) / Próximo paso: / Fecha del
próximo paso:". Ahora puede copiar el resultado tal cual.

### Contraejemplo o caso límite

Una persona pide "Explícame en una tabla las causas de la Primera Guerra Mundial". Recibe una tabla
con celdas llenas de frases largas, difícil de leer. Las causas de una guerra se relacionan entre sí, y
una tabla las presenta como datos sueltos. El formato tiene que encajar con el contenido: una tabla
sirve para comparar elementos con los mismos atributos, no para explicar un proceso.

## Pruébalo

Calcula unos 10 minutos con cualquier *chatbot*.

1. Pide: "Dame información sobre la hidra de la mitología griega".
2. En otra conversación, pide lo mismo con un formato: "Describe la hidra de la mitología griega en
   esta ficha, sin añadir nada más: Nombre: / Tipo: (bestia, serpiente, dragón o híbrido) / Hábitat: /
   Rasgos: (máximo tres) / Fuente antigua:".
3. Compara las dos respuestas. ¿Cuál podrías pegar directamente en un documento? ¿Ha respetado los
   valores cerrados del tipo?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Siempre que vayas a usar la respuesta en otro sitio: un correo, un documento, una hoja de cálculo.
- Cuando necesitas muchas respuestas con la misma estructura.
- Cuando el formato por defecto te obliga a editar cada respuesta.

**Cuándo no:**

- No fuerces una estructura que no encaja con el contenido, como una tabla para explicar un proceso.
- No fijes una longitud estricta cuando no sabes cuánto hace falta: pide brevedad y ajusta después.

## Resumen

- Si no pides un formato, el modelo usa el suyo, largo y con listas.
- Puedes pedir la forma, la longitud, el tono, la estructura y qué incluir.
- Para estructuras fijas, da una plantilla vacía con los valores cerrados en lista.
- Pide lo que quieres en lugar de lo que no quieres.

## Siguiente lección

[Iterar sobre las respuestas](06-iterar-sobre-las-respuestas.md)
