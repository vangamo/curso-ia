---
id: 02-02-05
titulo: "Matrices: muchas criaturas a la vez"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-03]
volatilidad: estable
revisado: 2026-12
---

# Matrices: muchas criaturas a la vez

## Qué vas a aprender

- Qué es una matriz y qué dice su forma.
- Qué significa multiplicar una matriz por un vector: muchos productos escalares a la vez.
- Por qué la IA consiste, sobre todo, en multiplicar matrices.

## La idea clave

Una **matriz** es una tabla de números: con una fila por criatura y una columna por atributo, el canon
entero cabe en una matriz de 22 × 5. Multiplicar esa matriz por un vector de pesos hace el producto
escalar de **cada fila** con los pesos, de una vez: el nivel base de las 22 criaturas en una sola
operación. Una capa de una red neuronal hace exactamente eso, con matrices enormes, y por eso la IA
necesita *hardware* que multiplique matrices muy deprisa.

## Explicación

### Una matriz es una tabla

En la lección [NumPy: cálculos con arrays](../01-python-para-ia/19-numpy-calculos-con-arrays.md)
construiste la matriz de los atributos del canon. Cada fila es el vector de una criatura, en orden
alfabético, y cada columna, un atributo:

```text
              fuerza  agilidad  astucia  resistencia  magia
anzu        [    8       8        7          7          8  ]
basilisco   [    2       5        4          3          9  ]
bean-sidhe  [    1       5        6          5          9  ]
...
```

Una **matriz** con $m$ filas y $n$ columnas tiene **forma** $m \times n$, que se
lee "$m$ por $n$". La del canon es de 22 × 5. Un vector es un caso particular: una matriz con una sola
fila o una sola columna. Las matrices se escriben con mayúscula, como $X$, y el número de la fila $i$
y la columna $j$ se escribe $X_{ij}$.

### Multiplicar una matriz por un vector

En la lección anterior viste que el nivel base de la hidra es un producto escalar: su vector por un
vector de pesos, `[0,3, 0,3, 0,3, 0,3, 0,3]`. Para calcularlo para todo el canon, harías ese producto
escalar fila a fila. Eso es, exactamente, **multiplicar la matriz por el vector**:

$$
X \mathbf{w} = \begin{bmatrix} \mathbf{x}_1 \cdot \mathbf{w} \\ \mathbf{x}_2 \cdot \mathbf{w} \\ \vdots \\ \mathbf{x}_m \cdot \mathbf{w} \end{bmatrix}
$$

Se lee: $X$ es la matriz de las criaturas, $\mathbf{w}$ el vector de pesos, y $\mathbf{x}_1$ la primera
fila de $X$, es decir, la primera criatura. El resultado es un vector con un número por fila: el
producto escalar de cada criatura con los pesos. En otras palabras, **una suma ponderada por fila**.

Para que la multiplicación funcione, las formas tienen que encajar: el vector debe tener tantas
componentes como columnas tiene la matriz. Una matriz de 22 × 5 por un vector de 5 da un vector de 22.

### Varias sumas ponderadas a la vez

Si en lugar de un vector de pesos usas una **matriz** de pesos, cada fila de pesos da un resultado
distinto. Imagina que el juego calcula dos puntuaciones para cada criatura: el ataque, fuerza más
agilidad, y la defensa, resistencia más magia. Las dos sumas se escriben como una matriz de pesos de
2 × 5:

$$
W = \begin{bmatrix} 1 & 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 \end{bmatrix}
$$

La primera fila suma la fuerza y la agilidad; la segunda, la resistencia y la magia. Multiplicada por
la hidra, `[9, 4, 3, 10, 5]`, da `[13, 15]`: ataque 13 y defensa 15. La matriz ha transformado un
vector de cinco atributos en un vector de dos puntuaciones.

### Por qué la IA es, sobre todo, multiplicar matrices

Una capa de una red neuronal es esto mismo a gran escala: recibe un vector, lo
multiplica por una matriz de pesos y devuelve otro vector, que pasa a la capa siguiente. Los pesos de
todas esas matrices son los parámetros del modelo. Un LLM con miles de millones
de parámetros hace, para cada [*token*](../../glosario.md#t) que genera, multiplicaciones de matrices
con miles de filas y columnas.

Cada producto escalar de una fila es independiente de los demás, así que se pueden calcular todos a la
vez. Los procesadores gráficos, las GPU, están hechos para hacer miles de operaciones así en paralelo.
Lo verás en la lección
[Por qué la IA necesita hardware especial](../05-hardware-y-arquitectura/01-por-que-la-ia-necesita-hardware-especial.md).

### En NumPy

El operador `@` que usaste para el producto escalar multiplica también matrices por vectores y matrices
por matrices:

```python
import numpy as np

from comun.canon import load_canon

ids, matrix, _ = load_canon()          # matriz de 22 × 5, con decimales
```

```text
>>> matrix.shape
(22, 5)
>>> (matrix @ np.full(5, 0.3))[:3]
array([11.4,  6.9,  7.8])
>>> weights = np.array([[1, 1, 0, 0, 0], [0, 0, 0, 1, 1]])
>>> weights @ matrix[ids.index("hidra")]
array([13., 15.])
>>> (matrix @ weights.T)[:3]
array([[16., 15.],
       [ 7., 12.],
       [ 6., 14.]])
```

La función `load_canon`, del código común del curso, lee las fichas y devuelve los identificadores, la
matriz y las fichas, como hacías en la lección 19. La segunda línea calcula el nivel base de todas las
criaturas a la vez; la tercera, el ataque y la defensa de la hidra. La última calcula el ataque y la
defensa de todo el canon con una multiplicación de matrices. `weights.T` es la **traspuesta** de la
matriz de pesos: la misma tabla con las filas convertidas en columnas, de 5 × 2, para que las formas
encajen: 22 × 5 por 5 × 2 da 22 × 2.

## Ejemplos

### En el proyecto conductor

Para la práctica del módulo necesitas la similitud de cada criatura con todas las demás: 22 × 22
números. Con bucles, serían 484 productos escalares. Con matrices es una sola operación:
`matrix @ matrix.T` multiplica la matriz de 22 × 5 por su traspuesta, de 5 × 22, y da una matriz de
22 × 22 en la que el número de la fila $i$ y la columna $j$ es el producto escalar de la criatura $i$
con la criatura $j$. Dividiendo por las longitudes, se convierte en la matriz de similitudes del coseno.

### En el mundo real

Un filtro de fotos del móvil que convierte una imagen en blanco y negro multiplica, para cada píxel, su
vector de color, rojo, verde y azul, por un vector de pesos, por ejemplo `[0,30, 0,59, 0,11]`. Una
foto de 12 millones de píxeles es una matriz de 12 millones × 3, y aplicar el filtro es una
multiplicación de esa matriz por el vector. Por eso el filtro es instantáneo: el móvil tiene un
procesador que hace estas multiplicaciones en paralelo.

### Contraejemplo o caso límite

Multiplicar la matriz por el vector de la hidra da el producto escalar de la hidra con cada criatura.
Podrías pensar que el valor más alto señala la criatura más parecida a la hidra, pero no: el más alto es
el del [zmey](../../../proyectos/el-bestiario/criaturas/zmey.md), 248, por encima de la propia hidra
consigo misma, 231. El zmey tiene atributos más altos en general, y el producto escalar premia el
tamaño. Para buscar parecidos necesitas dividir por las longitudes, es decir, la similitud del coseno.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa una matriz cuando tienes muchos vectores de la misma dimensión: muchas criaturas, muchos
  documentos, muchos píxeles.
- Sustituye los bucles de productos escalares por una multiplicación de matrices: es más corta y mucho
  más rápida.

**Cuándo no:**

- No multipliques matrices cuyas formas no encajan: NumPy da un error, y suele significar que falta una
  traspuesta o que las filas no son lo que crees. Mira `shape` antes de nada.
- No confundas `@`, que multiplica matrices, con `*`, que multiplica elemento a elemento.

## Resumen

- Una matriz es una tabla de números con forma filas × columnas; la del canon es de 22 × 5.
- Multiplicar una matriz por un vector hace el producto escalar de cada fila: una suma ponderada por
  fila.
- Una matriz de pesos transforma un vector en otro, como una capa de una red neuronal.
- La IA multiplica matrices enormes, y por eso necesita *hardware* que lo haga en paralelo.
- En NumPy, `@` multiplica matrices, `.T` da la traspuesta y las formas tienen que encajar.

## Siguiente lección

[Escalar los datos antes de comparar](06-escalar-los-datos-antes-de-comparar.md)
