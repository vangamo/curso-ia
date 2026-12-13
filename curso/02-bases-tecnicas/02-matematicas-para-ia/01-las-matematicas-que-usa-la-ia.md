---
id: 02-02-01
titulo: "Las matemáticas que usa la IA"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-19]
volatilidad: estable
revisado: 2026-12
---

# Las matemáticas que usa la IA

## Qué vas a aprender

- Las cuatro ideas matemáticas que sostienen la IA: datos como vectores, modelos como funciones,
  aprender como optimizar y respuestas como probabilidades.
- Cuánta matemática necesitas para seguir el curso y cuánta no.
- Cómo se va a explicar cada operación en este módulo: intuición, fórmula y código.

## La idea clave

La IA trabaja con números. Convierte los datos en listas de números, los **[vectores](../../glosario.md#v)**; los transforma
con una función que tiene unos números ajustables, los [parámetros](../../glosario.md#p); ajusta esos
parámetros para equivocarse lo menos posible; y, en el caso de un [LLM](../../glosario.md#l), devuelve una probabilidad para
cada palabra posible. Con esas cuatro ideas entiendes qué pasa dentro de casi cualquier sistema de IA,
sin necesidad de demostrar ningún teorema.

## Explicación

### Por qué hacen falta matemáticas

En el Módulo 1 programaste con datos de *El Bestiario*: leías fichas, sumabas atributos y le
preguntabas a un LLM. Para usar un modelo desde Python no te hizo falta ninguna fórmula. Pero en cuanto
quieres entender por qué un sistema de búsqueda encuentra textos parecidos, cómo aprende un
[modelo](../../glosario.md#m) o por qué un LLM no responde dos veces igual, aparecen siempre las mismas
cuatro ideas.

### 1. Los datos son vectores

Un ordenador no entiende "una serpiente de muchas cabezas que vive en una ciénaga". Lo que sí puede
manejar son números. La ficha de la [hidra](../../../proyectos/el-bestiario/criaturas/hidra.md) ya
tiene sus atributos de juego como números: fuerza 9, agilidad 4, astucia 3, resistencia 10 y magia 5.
Escritos en orden, `[9, 4, 3, 10, 5]`, son un **vector**: una lista de números en la que cada
posición significa algo.

Todo lo que procesa la IA acaba así: una imagen es un vector con el valor de cada píxel, y un texto,
después de pasar por un modelo, es un vector de cientos de números que resume su significado. Con los
vectores se puede medir cuánto se parecen dos cosas, y eso es lo que hace un buscador semántico. Lo
verás en las lecciones 02 a 06.

### 2. Un modelo es una función

Una **función**, en matemáticas como en Python, recibe unos valores y devuelve un resultado. La
plantilla de las fichas calcula el nivel de desafío con una: suma los cinco atributos y multiplica
por 0,3, más unos ajustes. Ese 0,3 es un **peso**: un número que decide cuánto cuenta cada cosa.

Un modelo de IA es lo mismo a lo bestia. Recibe un vector y devuelve otro, haciendo por el camino
millones de multiplicaciones por pesos. Una forma ordenada de hacer muchas multiplicaciones a la vez
es multiplicar **[matrices](../../glosario.md#m)**, y por eso la IA necesita *hardware* especial. Lo verás en la lección 05.

### 3. Aprender es optimizar

¿De dónde sale el 0,3 de la plantilla? Lo eligió quien diseñó el juego. En la IA, en cambio, los pesos
no los escribe nadie: se **aprenden**. El sistema prueba unos pesos, mide cuánto se equivoca con
ejemplos conocidos y los corrige un poco en la dirección en la que el error baja. Repite hasta que el
error deja de bajar. Eso es el [entrenamiento](../../glosario.md#e).

Para saber en qué dirección baja el error hace falta el cálculo: la **[derivada](../../glosario.md#d)** dice cuánto cambia el
error al mover un peso, y el **[gradiente](../../glosario.md#g)** lo dice para todos los pesos a la vez. En la lección 09
harás que un programa aprenda solo el peso de la fórmula del nivel de desafío a partir de las 22
fichas, y lo compararás con el 0,3.

### 4. La salida es una probabilidad

Un LLM no "sabe" la siguiente palabra: calcula una probabilidad para cada palabra posible y elige una.
Lo viste en la lección
[Predecir la siguiente palabra](../../01-usar-la-ia/01-que-es-la-ia-hoy/04-predecir-la-siguiente-palabra.md),
con "El basilisco petrifica con su...". La probabilidad también sirve para describir datos: ¿qué
probabilidad hay de que una criatura sea hostil si es de los Fiordos Grises? Las lecciones 10 a 12
tratan la probabilidad y la estadística que necesitas.

### Cuánta matemática necesitas

Para el curso necesitas **entender** estas ideas, no calcularlas a mano. Cuando leas que un sistema
"compara *embeddings* con la [similitud del coseno](../../glosario.md#s)" o que "la
[tasa de aprendizaje](../../glosario.md#t) era demasiado alta",
tienes que saber qué significa y qué consecuencias tiene. No hace falta que sepas derivar, demostrar
ni invertir una matriz: de eso se encarga NumPy.

Por eso cada operación del módulo se explica siempre en el mismo orden:

1. **Intuición**, con un ejemplo de *El Bestiario*: qué significa y para qué sirve.
2. **Fórmula**, con la lectura de cada término en palabras.
3. **Código** en NumPy, que hace el cálculo por ti y que puedes ejecutar.

Si las fórmulas te imponen, quédate con la intuición y el código: es lo que más vas a usar. Las
fórmulas sirven para leer documentación y artículos sin perderte.

## Ejemplos

### En el proyecto conductor

Las cuatro ideas aparecen ya en lo que has hecho con el canon:

| Idea | En *El Bestiario* | Lección |
| --- | --- | --- |
| Datos como vectores | La hidra es `[9, 4, 3, 10, 5]` | 02 |
| Modelo como función | Nivel base = suma de atributos × 0,3 | 05 |
| Aprender es optimizar | Buscar el peso que mejor reproduce los niveles de las fichas | 09 |
| Salida como probabilidad | 10 de las 22 criaturas son hostiles: un 45 % | 10 |

Al final del módulo, en la práctica, representarás todas las criaturas como vectores y calcularás
cuáles se parecen más entre sí.

### En el mundo real

Un servicio de música recomienda canciones parecidas a las que escuchas. Cada canción es un vector con
números que describen su ritmo, su energía o su estilo (datos como vectores). Un modelo predice cuánto
te gustará cada canción (una función), con pesos aprendidos de lo que escucharon millones de personas
(optimizar). Y en lugar de ponerte siempre la canción con mejor puntuación, elige al azar entre las
mejores, según su probabilidad, para que la lista no se repita.

### Contraejemplo o caso límite

Las matemáticas explican cómo funciona un modelo, pero no si lo que dice es cierto. Que un LLM le dé
una probabilidad del 74 % a "mirada" en "El basilisco petrifica con su..." solo significa que esa
palabra aparece mucho detrás de esa frase en sus textos de entrenamiento. En la tradición que sigue a
Plinio el Viejo, el basilisco no petrifica: mata con la mirada. Una probabilidad alta no es una
garantía de verdad.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Aprende estas ideas si vas a construir sistemas con IA: buscar textos parecidos, evaluar un modelo o
  ajustar su comportamiento las usa todas.
- Vuelve a este módulo cuando una documentación hable de vectores, gradientes o probabilidades y no
  sepas qué implican.

**Cuándo no:**

- No intentes memorizar fórmulas ni calcular a mano: NumPy y las bibliotecas de IA lo hacen por ti.
- Si solo vas a usar la IA como usuario, como en la Parte I, este módulo es opcional.

## Resumen

- Los datos se representan como vectores: listas de números en las que cada posición significa algo.
- Un modelo es una función con pesos, y aplicarlo es, sobre todo, multiplicar matrices.
- Aprender es ajustar los pesos para equivocarse menos, siguiendo la pendiente del error.
- Un LLM devuelve probabilidades, no certezas.
- En el curso necesitas entender estas ideas, no calcularlas a mano.

## Siguiente lección

[Vectores: una criatura en números](02-vectores-una-criatura-en-numeros.md)
