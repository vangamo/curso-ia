---
id: 02-02-06
titulo: "Escalar los datos antes de comparar"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-04, 02-02-05]
volatilidad: estable
revisado: 2026-12
---

# Escalar los datos antes de comparar

## Qué vas a aprender

- Por qué comparar vectores con atributos en escalas distintas da resultados engañosos.
- Cómo funcionan la normalización mín-máx y la estandarización, y qué hace cada una.
- Por qué centrar los datos hace que la similitud del coseno distinga de verdad entre perfiles.

## La idea clave

Una distancia o un coseno tratan todas las componentes de un vector por igual. Si una de ellas se mide
en números mucho más grandes que las demás, decide ella sola el resultado. **Escalar** es poner todas
las columnas en una medida comparable antes de calcular: la **normalización mín-máx** las lleva al
rango de 0 a 1, y la **[estandarización](../../glosario.md#e)** las centra en 0 y las mide en desviaciones típicas.

## Explicación

### El problema: una columna que grita más que las demás

Los atributos de juego van todos de 1 a 10, pero el nivel de desafío va de 1 a 20. Imagina que añades
al vector de cada criatura una columna más: la recompensa en puntos de experiencia, que el juego
calcula como el nivel por 10. La hidra pasa a ser `[9, 4, 3, 10, 5, 160]`.

Ahora calcula las distancias. Con solo los cinco atributos, las criaturas más cercanas a la hidra son el
draugr, el cuélebre y el lindworm, tres criaturas fuertes y resistentes. Con la columna de la
recompensa, son el zmey, la quimera y el anzu: justo las tres con el nivel más cercano al de la hidra,
15 y 14. Una diferencia de un nivel son 10 puntos de recompensa, y pesa más que cualquier diferencia
posible en un atributo. La recompensa "grita" más que los demás datos, y la comparación ya no mira los
atributos.

El problema existe también con columnas en la misma escala. La fuerza del canon va de 1 a 10 y varía
mucho entre criaturas; la astucia va de 2 a 8 y varía poco. Una diferencia de 3 puntos en astucia es
muy grande, y en fuerza, normal, pero la distancia las cuenta igual.

### Normalización mín-máx

La primera solución lleva cada columna al rango de 0 a 1: el valor más bajo de la columna pasa a 0, el
más alto a 1 y el resto queda en proporción.

$$
x' = \frac{x - \min}{\max - \min}
$$

Se lee: a cada valor $x$ de una columna se le resta el mínimo de esa columna y se divide por su rango,
el máximo menos el mínimo. $x'$, "x prima", es el valor escalado. En el canon, la resistencia va de 3 a
10, así que la resistencia 10 de la hidra pasa a 1, y una resistencia de 3 pasaría a 0.

### Estandarización

La segunda solución mide cada valor en relación con lo normal en su columna: cuánto se aleja de la
media y en qué unidades de dispersión.

$$
z = \frac{x - \mu}{\sigma}
$$

Se lee: $\mu$, la letra griega *mu*, es la media de la columna, y $\sigma$, *sigma*, su **[desviación
típica](../../glosario.md#d)**, que mide cuánto se separan los valores de la media; la verás con detalle en la lección 12. El
resultado $z$ dice a cuántas desviaciones típicas está el valor de la media: 0 es justo la media, 1 es
una desviación típica por encima y -1 una por debajo.

La fuerza media del canon es 6,64, con una desviación típica de 2,71. La fuerza 9 de la hidra queda en
$(9 - 6{,}64) / 2{,}71 \approx 0{,}87$: algo más fuerte de lo normal. Su astucia 3, con una media de
5,27 y una desviación típica de 1,48, queda en -1,53: mucho menos astuta de lo normal. Sin escalar, la
fuerza parecía su rasgo más destacado; estandarizada, lo es su falta de astucia.

### Centrar cambia la similitud del coseno

La estandarización tiene un efecto más sobre la similitud del coseno. Como los atributos del canon son
todos positivos, todas las flechas apuntan hacia la misma zona y forman ángulos pequeños: los cosenos
salen todos altos y parecidos. Al restar la media, el centro pasa a ser "una criatura normal", y cada
flecha apunta hacia aquello en lo que la criatura destaca o flojea. Dos criaturas opuestas, una
fuerte y torpe y otra débil y ágil, apuntan entonces en sentidos contrarios, y su coseno es negativo.

### En NumPy

El programa
[`scaling.py`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/06-escalar-los-datos-antes-de-comparar/scaling.py)
escribe las dos fórmulas tal cual, columna a columna con `axis=0`:

```python
def min_max(matrix: np.ndarray) -> np.ndarray:
    """Lleva cada columna al rango de 0 a 1: el mínimo pasa a 0 y el máximo a 1."""
    low, high = matrix.min(axis=0), matrix.max(axis=0)
    return (matrix - low) / (high - low)


def standardize(matrix: np.ndarray) -> np.ndarray:
    """Resta a cada columna su media y la divide por su desviación típica."""
    return (matrix - matrix.mean(axis=0)) / matrix.std(axis=0)
```

`matrix.min(axis=0)` es un vector con el mínimo de cada columna. Al restarlo de una matriz de 22 × 5,
NumPy lo resta de cada fila: es lo que se llama ***broadcasting***, extender la operación a todas las
filas. Ejecutado desde `codigo/`:

```text
Columnas: ['fuerza', 'agilidad', 'astucia', 'resistencia', 'magia', 'nivel_desafio']
Hidra sin escalar:      [ 9.  4.  3. 10.  5. 16.]
Hidra con mín-máx:      [0.89 0.17 0.17 1.   0.43 1.  ]
Hidra estandarizada:    [ 0.87 -1.02 -1.53  1.45 -0.39  1.87]
sin escalar     hidra-trasgu  0.689   todas las parejas entre  0.538 y 0.998
mín-máx         hidra-trasgu  0.323   todas las parejas entre  0.073 y 0.994
estandarizados  hidra-trasgu -0.830   todas las parejas entre -0.977 y 0.965
```

Las tres primeras líneas muestran la hidra con el nivel de desafío como sexta columna: escalado, el 16
ya no es el número más grande, sino uno más. Las tres últimas comparan la similitud del coseno de los
cinco atributos. Sin escalar, la hidra y el trasgu, que no se parecen en nada, tienen 0,689, y todas
las parejas del canon quedan entre 0,54 y 1. Con mín-máx se separan algo más. Estandarizados, la hidra y
el trasgu salen opuestos, -0,830, y las parejas ocupan casi todo el rango, de -1 a 1.

## Ejemplos

### En el proyecto conductor

En la práctica del módulo vas a estandarizar los atributos antes de calcular la similitud del coseno.
Sin ese paso, casi todas las criaturas parecerían muy similares entre sí: dos de cada tres parejas
tienen un coseno por encima de 0,9, y las diferencias que decidirían el orden serían diminutas.

### En el mundo real

Una inmobiliaria quiere encontrar pisos parecidos a uno dado a partir de tres datos: la superficie, de
40 a 200 metros cuadrados; el número de habitaciones, de 1 a 5; y el precio, de 100.000 a 900.000
euros. Sin escalar, la distancia la decide casi solo el precio, y un estudio y un ático de cuatro
habitaciones al mismo precio salen "idénticos". Estandarizando las tres columnas, cada dato cuenta lo
mismo.

### Contraejemplo o caso límite

La normalización mín-máx depende de dos valores, el mínimo y el máximo, y un solo dato extremo la
estropea. Si una ficha tuviera por error una magia de 90 en lugar de 9, esa criatura pasaría a tener
magia 1 y todas las demás quedarían apretadas entre 0 y 0,1: la magia dejaría de distinguir entre
ellas. La estandarización también se ve afectada por los datos extremos, pero menos. Antes de escalar,
revisa que no haya valores imposibles.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Escala siempre antes de calcular distancias o similitudes entre vectores cuyas columnas miden cosas
  distintas.
- Usa la estandarización con la similitud del coseno cuando todos los datos son positivos: centra los
  datos y separa los perfiles.
- Usa mín-máx cuando necesitas valores en un rango fijo, por ejemplo de 0 a 1.

**Cuándo no:**

- No escales columnas que ya son comparables y en las que la diferencia de escala tiene sentido, como
  píxeles de una imagen que ya van todos de 0 a 255.
- No uses mín-máx con datos que tienen valores extremos o errores sin limpiarlos antes.

## Resumen

- Si una columna se mide en números mucho más grandes, decide ella sola las distancias.
- La normalización mín-máx lleva cada columna al rango de 0 a 1.
- La estandarización resta la media y divide por la desviación típica: el resultado dice cuánto se
  aleja cada valor de lo normal.
- Centrar los datos permite que la similitud del coseno distinga perfiles opuestos.
- En NumPy, las dos fórmulas se escriben en una línea con `axis=0` y *broadcasting*.

## Siguiente lección

[Derivadas: cuánto cambia una función](07-derivadas-cuanto-cambia-una-funcion.md)
