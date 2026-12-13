---
id: 02-02-12
titulo: "Describir datos: media, dispersión y correlación"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-06, 02-01-20]
volatilidad: estable
revisado: 2026-12
---

# Describir datos: media, dispersión y correlación

## Qué vas a aprender

- Cómo resumir una columna de datos con la media, la mediana y la desviación típica, y cuándo usar cada
  una.
- Qué mide la correlación entre dos columnas y cómo se lee.
- Por qué una correlación no demuestra que una cosa cause la otra.

## La idea clave

Antes de entrenar un modelo o sacar conclusiones, hay que mirar los datos. Tres números resumen una
columna: la **media** y la **mediana** dicen dónde está el centro, y la **desviación típica**, cuánto
se separan los valores de ese centro. La **correlación** dice si dos columnas suben y bajan juntas, con
un número de -1 a 1. Y una correlación alta solo dice que van juntas, no por qué.

## Explicación

### El centro: media y mediana

La **media** es la suma de los valores dividida entre cuántos hay, y la escribiste con NumPy en la
lección [NumPy: cálculos con arrays](../01-python-para-ia/19-numpy-calculos-con-arrays.md). La fuerza
media del canon es 6,64.

La **mediana** es el valor que queda en medio si ordenas todos los valores: la mitad está por debajo y
la otra mitad por encima. Con un número par de valores, como las 22 fichas, es la media de los dos
centrales. La fuerza mediana del canon es 8.

¿Por qué tanta diferencia? Si ordenas las fuerzas, ves que hay muchas criaturas fuertes, con 8, 9 o 10,
y unas pocas muy débiles: la bean sídhe tiene 1; el basilisco y el trasgu, 2. Esos pocos valores bajos
tiran de la media hacia abajo, pero no mueven la mediana, que solo mira la posición. La mediana resiste
los valores extremos; la media, no.

### La dispersión: desviación típica

Dos columnas con la misma media pueden ser muy distintas: todos los valores cerca del centro, o muy
repartidos. La **desviación típica** mide esa dispersión:

$$
\sigma = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (x_i - \mu)^2}
$$

Se lee: para cada valor $x_i$, calcula cuánto se aleja de la media $\mu$ y elévalo al cuadrado; haz la
media de esos cuadrados y la raíz cuadrada del resultado. Es, más o menos, la distancia típica de un
valor a la media, en las mismas unidades que los datos.

La fuerza del canon tiene una desviación típica de unos 2,7 puntos, y la astucia, de 1,5: la fuerza
varía mucho más entre criaturas. Es la misma $\sigma$ que usaste para estandarizar en la lección
[Escalar los datos antes de comparar](06-escalar-los-datos-antes-de-comparar.md).

Un detalle que verás en el código: pandas divide entre $n - 1$ en lugar de entre $n$, por motivos
estadísticos al trabajar con muestras, y NumPy divide entre $n$ si no le dices lo contrario. Por eso la
desviación típica de la fuerza sale 2,77 en pandas y 2,71 en NumPy. Con muchos datos, la diferencia es
inapreciable.

### La correlación

¿Las criaturas fuertes son también resistentes? La **[correlación](../../glosario.md#c)** responde con
un número entre -1 y 1:

| Valor | Significado |
| --- | --- |
| Cerca de 1 | Cuando una sube, la otra también |
| Cerca de 0 | No hay relación lineal entre ellas |
| Cerca de -1 | Cuando una sube, la otra baja |

La que se usa casi siempre, la correlación de Pearson, tiene una relación directa con lo que ya sabes:
es la **similitud del coseno de las dos columnas centradas**, con la media restada. Si las columnas
apuntan en la misma dirección, la correlación es alta.

$$
r = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_i (x_i - \bar{x})^2}\ \sqrt{\sum_i (y_i - \bar{y})^2}}
$$

Se lee: $\bar{x}$, "x barra", es la media de la columna $x$. Arriba, el producto escalar de las dos
columnas centradas; abajo, el producto de sus longitudes. Es la fórmula del coseno de la lección 04,
aplicada a columnas en lugar de a criaturas.

### Con pandas

El programa
[`describe_canon.py`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/12-describir-datos-media-dispersion-y-correlacion/describe_canon.py)
pone los atributos y el nivel de desafío en una tabla de pandas y la resume:

```python
def summary(table: pd.DataFrame) -> pd.DataFrame:
    """Media, mediana y desviación típica de cada columna."""
    return table.agg(["mean", "median", "std"]).T.round(2)
```

`agg` calcula varias funciones de resumen a la vez, y `.T` traspone la tabla para tener una fila por
columna. Para la correlación, `table.corr()` calcula la de todas las parejas de columnas. Ejecutado
desde `codigo/`:

```text
                mean  median   std
fuerza          6.64     8.0  2.77
agilidad        5.64     6.0  1.65
astucia         5.27     5.0  1.52
resistencia     6.86     7.5  2.21
magia           5.73     6.0  1.93
nivel_desafio  10.91    11.0  2.79

Correlación con el nivel de desafío:
fuerza         0.70
agilidad      -0.22
astucia       -0.12
resistencia    0.71
magia         -0.02

Correlación entre fuerza y resistencia: 0.92
Correlación entre fuerza y magia: -0.50
```

## Ejemplos

### En el proyecto conductor

La tabla de correlaciones explica lo que viste en la lección [El gradiente](08-el-gradiente.md): la
fuerza y la resistencia, con 0,70 y 0,71, son los atributos más relacionados con el nivel de desafío, y
por eso el descenso de gradiente les daba más peso. La magia, en cambio, apenas se relaciona con el
nivel, -0,02, aunque la fórmula de la plantilla la suma igual que los demás atributos. ¿Cómo puede
ser? En el canon, la magia alta va con poca fuerza: su correlación es -0,50. Las dos criaturas con más
magia, el basilisco y la bean sídhe, tienen fuerza 2 y 1. Lo que la magia suma a su nivel, la falta de
fuerza lo resta. La correlación mira cada columna por separado, no la fórmula completa.

Las fichas tienen otra relación muy marcada: la fuerza y la resistencia, 0,92. En el canon, quien es
fuerte casi siempre es resistente. Dos atributos tan correlacionados dicen casi lo mismo, y al comparar
criaturas cuentan casi como uno solo repetido.

### En el mundo real

En una ciudad costera, las ventas de helados y el número de rescates en la playa tienen una correlación
alta: los días que se venden más helados hay más rescates. Pero los helados no hacen que nadie se meta
en apuros en el agua. Las dos cosas suben por una tercera causa, el calor, que lleva a más gente a la
playa. Es el caso clásico de por qué **correlación no es causalidad**.

### Contraejemplo o caso límite

La correlación de Pearson solo detecta relaciones **lineales**, en las que una columna sube en
proporción a la otra. Si en un juego el peligro de una criatura fuera alto para las muy pequeñas, por
escurridizas, y para las muy grandes, y bajo para las medianas, la relación entre tamaño y peligro
sería fuerte, pero en forma de U, y la correlación podría salir cerca de 0. Una correlación cercana a 0
no garantiza que no haya relación: mira también los datos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Resume siempre los datos antes de usarlos para entrenar o comparar: un vistazo a la media, la mediana
  y la desviación típica detecta errores y escalas distintas.
- Usa la correlación para encontrar columnas relacionadas entre sí o con lo que quieres predecir.

**Cuándo no:**

- No uses la media para describir datos con valores extremos, como salarios o precios de viviendas: la
  mediana representa mejor el caso típico.
- No concluyas que una cosa causa otra porque estén correlacionadas: hace falta un experimento o un
  razonamiento que lo justifique.

## Resumen

- La media y la mediana describen el centro; la mediana resiste los valores extremos.
- La desviación típica mide cuánto se separan los valores de la media.
- La correlación, de -1 a 1, mide si dos columnas suben y bajan juntas; es el coseno de las columnas
  centradas.
- Correlación no es causalidad, y una correlación cercana a 0 no descarta relaciones no lineales.
- En pandas: `agg(["mean", "median", "std"])` y `corr()`.

## Siguiente lección

[Qué criaturas se parecen](13-que-criaturas-se-parecen.md)
