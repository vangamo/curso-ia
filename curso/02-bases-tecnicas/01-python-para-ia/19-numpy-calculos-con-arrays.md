---
id: 02-01-19
titulo: "NumPy: cálculos con arrays"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-05, 02-01-06, 02-01-08]
volatilidad: estable
revisado: 2026-12
---

# NumPy: cálculos con arrays

## Qué vas a aprender

- Qué es un *array* de NumPy y en qué se diferencia de una lista de Python.
- Cómo hacer cálculos con todos los elementos a la vez, sin bucles, y por qué es mucho más rápido.
- Cómo representar los atributos de juego del canon como una matriz y calcular con filas y columnas.

## La idea clave

NumPy guarda muchos números del mismo tipo en un bloque compacto, el ***array***, y hace las
operaciones sobre todos ellos a la vez, con código optimizado. En lugar de un bucle que suma uno a
uno, escribes `matrix.sum(axis=1)` y obtienes el resultado de miles de filas de golpe. Es la base de
casi todo el cálculo numérico de la IA.

## Explicación

### El problema: los bucles de Python son lentos

En la lección [Condiciones y bucles](06-condiciones-y-bucles.md) sumabas los atributos de una criatura
con un `for`. Con 22 criaturas no se nota, pero la IA trabaja con millones de números: los píxeles de
una imagen, los *embeddings* de un texto, los parámetros de un modelo. Python ejecuta los bucles
instrucción a instrucción, comprobando el tipo de cada valor en cada vuelta, y con millones de
elementos eso es lento.

**NumPy** es la biblioteca que lo resuelve. Está escrita en gran parte en C, y su idea central es la
**vectorización**: describes la operación sobre el conjunto entero, y NumPy hace el bucle por dentro,
en código compilado. Es el ejemplo perfecto de Python como pegamento, del que hablaba la lección
[Qué es programar y por qué Python](01-que-es-programar-y-por-que-python.md). Por convención se importa
como `np`:

```python
import numpy as np
```

### El *array*

Un *array* se crea a partir de una lista:

```python
hydra = np.array([9, 4, 3, 10, 5])   # fuerza, agilidad, astucia, resistencia, magia
```

Se parece a una lista, pero tiene dos diferencias importantes. Todos sus elementos son del mismo tipo,
aquí enteros. Y las operaciones aritméticas se aplican **elemento a elemento**:

```text
>>> hydra * 2
array([18,  8,  6, 20, 10])
>>> hydra + np.array([1, 1, 1, 1, 1])
array([10,  5,  4, 11,  6])
>>> hydra.sum()
np.int64(31)
>>> hydra > 5
array([ True, False, False,  True, False])
```

Con una lista, `[9, 4, 3] * 2` repetiría la lista, `[9, 4, 3, 9, 4, 3]`, y sumar dos listas las
pegaría. Con *arrays*, las operaciones son las de las matemáticas. La última línea compara cada
elemento y devuelve un *array* de `True` y `False`, que sirve para filtrar: `hydra[hydra > 5]` da los
atributos mayores que 5, `[9, 10]`.

### Matrices: dos dimensiones

Un *array* puede tener varias dimensiones. Con dos es una **matriz**: una tabla de filas y columnas.
Los atributos de juego del canon encajan de forma natural: una fila por criatura y una columna por
atributo.

```python
matrix = np.array([
    [9, 4, 3, 10, 5],   # hidra
    [7, 6, 5, 7, 4],    # otra criatura
    # ...
])
matrix.shape            # (22, 5): 22 filas y 5 columnas
```

`shape`, la **forma**, dice cuántos elementos hay en cada dimensión. Es lo primero que conviene mirar
cuando trabajas con *arrays*, porque la mayoría de los errores de NumPy son formas que no encajan.

Para leer partes de la matriz se usan índices separados por comas, `[fila, columna]`, y los dos puntos
`:` significan "todas":

| Expresión | Qué devuelve |
| --- | --- |
| `matrix[0]` | La primera fila: los cinco atributos de la primera criatura |
| `matrix[0, 1]` | La agilidad de la primera criatura |
| `matrix[:, 0]` | La primera columna: la fuerza de todas las criaturas |
| `matrix[:3]` | Las tres primeras filas |

### Operar por filas o por columnas: `axis`

Las funciones de resumen, como `sum`, `mean` (media), `max` o `argmax` (la posición del máximo),
admiten el parámetro `axis`, que dice en qué dirección se agrupa:

- **`axis=0`** recorre las filas y devuelve un resultado por columna: `matrix.mean(axis=0)` es la
  media de cada atributo en todo el canon.
- **`axis=1`** recorre las columnas y devuelve un resultado por fila: `matrix.sum(axis=1)` es la suma
  de atributos de cada criatura.

Así, la parte principal de la fórmula del nivel de desafío, que en la lección
[Funciones](07-funciones.md) calculabas criatura a criatura, se calcula para todas en una línea:

```python
levels = matrix.sum(axis=1) * 0.3   # un nivel base por criatura
```

`matrix.sum(axis=1)` devuelve 22 sumas, y multiplicar el *array* por 0,3 multiplica cada una. Esta
forma de operar con tablas enteras es exactamente lo que harás en el Módulo 2, cuando una criatura sea
un vector y el canon una matriz.

## Ejemplos

### En el proyecto conductor

El programa [`game_matrix.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/19-numpy-calculos-con-arrays/game_matrix.py)
lee las fichas con lo que aprendiste en [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md) y
construye la matriz con una comprensión de listas dentro de otra:

```python
ATTRIBUTES = ["fuerza", "agilidad", "astucia", "resistencia", "magia"]


def game_matrix(cards: list[dict[str, Any]]) -> np.ndarray:
    """Devuelve una matriz con una fila por criatura y una columna por atributo de juego."""
    return np.array([[card["juego"][a] for a in ATTRIBUTES] for card in cards])
```

La comprensión de dentro construye la fila de una criatura; la de fuera, una fila por ficha. Después
calcula con la matriz entera. Ejecutado desde `codigo/`:

```text
Forma de la matriz: (22, 5)
Media de cada atributo: {'fuerza': 6.6, 'agilidad': 5.6, 'astucia': 5.3, 'resistencia': 6.9, 'magia': 5.7}
Criatura más fuerte: ojancanu
Niveles base de las tres primeras: [11.4, 6.9, 7.8]
Un millón de criaturas: bucles 0.45 s, NumPy 0.018 s
```

La criatura más fuerte sale de `matrix[:, 0].argmax()`, la posición del máximo de la columna de fuerza.
Si hay empate, `argmax` devuelve la primera: el
[zmey](../../../proyectos/el-bestiario/criaturas/zmey.md) también tiene fuerza 10, pero va después del
[ojáncanu](../../../proyectos/el-bestiario/criaturas/ojancanu.md) en orden alfabético. La última línea
compara los dos métodos con un millón de criaturas inventadas: NumPy es unas 25 veces más rápido en
este equipo, y la diferencia crece con operaciones más complejas.

### En el mundo real

Una empresa de comercio electrónico guarda, para cada uno de sus 200.000 productos, un vector de 768
números que resume su descripción, un *embedding*. Para recomendar productos parecidos a uno dado,
compara su vector con todos los demás. Con bucles de Python, cada recomendación tardaría segundos; con
una operación de NumPy entre un vector y una matriz de 200.000 × 768, tarda milisegundos. Los
*embeddings* los verás en la Parte IV.

### Contraejemplo o caso límite

Mezclar tipos rompe la ventaja de NumPy. Si construyes un *array* con números y textos, como
`np.array([9, "hidra"])`, NumPy convierte todo en texto: `array(['9', 'hidra'])`, y `.sum()` ya no
funciona. Un *array* es para números del mismo tipo. Para una tabla con columnas de tipos distintos,
como nombres, regiones y atributos, usa pandas, en la próxima lección.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa NumPy cuando calculas con muchos números del mismo tipo: vectores, matrices, series de medidas.
- Sustituye los bucles que hacen la misma operación con cada elemento por una operación vectorizada.

**Cuándo no:**

- Para unos pocos valores, una lista y un bucle son más sencillos y la diferencia de velocidad no se
  nota.
- Para tablas con columnas de distintos tipos y nombres, usa pandas, que está construido sobre NumPy.

## Resumen

- Un *array* de NumPy guarda números del mismo tipo y opera con todos a la vez, elemento a elemento.
- La vectorización sustituye los bucles de Python por código compilado, decenas de veces más rápido.
- Una matriz es un *array* de dos dimensiones; `shape` da su forma, y `[fila, columna]` lee sus partes.
- `axis=0` resume por columnas y `axis=1` por filas.

## Siguiente lección

[pandas: tablas de datos](20-pandas-tablas-de-datos.md)
