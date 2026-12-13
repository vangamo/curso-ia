---
id: 02-01-20
titulo: "pandas: tablas de datos"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-08, 02-01-19]
volatilidad: estable
revisado: 2026-12
---

# pandas: tablas de datos

## Qué vas a aprender

- Qué es un `DataFrame` y cómo crear uno a partir de las fichas del canon.
- Cómo seleccionar columnas y filtrar filas con condiciones.
- Cómo agrupar por una columna y calcular medias, recuentos y máximos de cada grupo.

## La idea clave

pandas trabaja con **tablas**, como una hoja de cálculo dentro de tu programa: cada columna tiene un
nombre y su propio tipo, y cada fila es un registro. Filtrar, agrupar y resumir una tabla entera se
escribe en una línea, y por debajo calcula con NumPy.

## Explicación

### Por qué otra biblioteca

En la lección anterior, la matriz de NumPy solo tenía números, y para saber qué fila era cada criatura
llevabas una lista aparte con los nombres. Los datos reales mezclan tipos: el nombre y la región son
texto, los atributos son números, y quieres preguntar cosas como "¿cuál es el nivel medio de las
criaturas de cada región?". Con listas y diccionarios, eso es un bucle con un diccionario acumulador;
con NumPy, un ejercicio de índices.

**pandas** añade lo que faltaba: columnas con nombre, tipos distintos por columna y operaciones
pensadas para tablas. Es la biblioteca estándar de facto para analizar datos en Python. Por convención
se importa como `pd`:

```python
import pandas as pd
```

### El `DataFrame`

La estructura central es el **`DataFrame`**, una tabla. La forma más sencilla de crearlo es una lista
de diccionarios, uno por fila, con las mismas claves: cada clave se convierte en una columna.

```python
rows = [
    {"id": "hidra", "region": "islas-aureas", "fuerza": 9, "nivel_desafio": 16},
    {"id": "kappa", "region": "islas-del-alba", "fuerza": 6, "nivel_desafio": 7},
]
table = pd.DataFrame(rows).set_index("id")
```

`set_index("id")` convierte la columna `id` en el **índice** de la tabla: el nombre de cada fila. Así
puedes pedir una fila por su identificador. pandas también lee directamente ficheros CSV, Excel o JSON
con `pd.read_csv`, `pd.read_excel` o `pd.read_json`, que verás mucho en la Parte III.

Para echar un vistazo a una tabla:

| Expresión | Qué muestra |
| --- | --- |
| `table.head()` | Las cinco primeras filas |
| `table.shape` | El número de filas y columnas, como en NumPy |
| `table.columns` | Los nombres de las columnas |
| `table.describe()` | Recuento, media, desviación, mínimo y máximo de cada columna numérica |

### Seleccionar y filtrar

Una columna se lee con su nombre entre corchetes, y devuelve una **`Series`**: una columna con su
índice. Varias columnas, con una lista de nombres:

```python
table["fuerza"]                       # una columna
table[["region", "nivel_desafio"]]    # dos columnas: una tabla más pequeña
table.loc["hidra", "nivel_desafio"]   # un valor: fila "hidra", columna "nivel_desafio"
```

Para **filtrar filas**, se escribe una condición sobre una columna, que devuelve una `Series` de `True`
y `False`, igual que con los *arrays* de NumPy, y se usa como índice:

```python
hostile = table[table["comportamiento"] == "hostil"]
```

Para combinar condiciones se usan `&` ("y") y `|` ("o"), no `and` y `or`, y cada condición va entre
paréntesis:

```python
table[(table["comportamiento"] == "hostil") & (table["nivel_desafio"] >= 12)]
```

### Agrupar y resumir

La operación más útil de pandas es **agrupar**: partir la tabla según los valores de una columna y
calcular algo en cada grupo. Se lee casi como una frase: "agrupa por región, toma el nivel de desafío
y calcula el recuento, la media y el máximo":

```python
summary = table.groupby("region")["nivel_desafio"].agg(["count", "mean", "max"])
summary.sort_values("mean", ascending=False)
```

El resultado es otra tabla, con una fila por región. `sort_values` la ordena por una columna, y
`ascending=False` pone primero los valores mayores. Para una sola cuenta también tienes
`table["region"].value_counts()`, que dice cuántas filas hay de cada valor.

## Ejemplos

### En el proyecto conductor

El programa [`canon_table.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/20-pandas-tablas-de-datos/canon_table.py)
convierte las 22 fichas en una tabla. Para cada ficha construye un diccionario plano con los datos de
la tradición que interesan y, con `**card["juego"]`, todos los atributos de juego de golpe: los dos
asteriscos copian las parejas de clave y valor de un diccionario dentro de otro.

```python
rows.append(
    {
        "id": card["id"],
        "region": card["region"],
        "tipo": card["tradicion"]["tipo"],
        "tamano": card["tradicion"]["tamano"],
        "comportamiento": card["tradicion"]["comportamiento"],
        **card["juego"],  # fuerza, agilidad, astucia, resistencia, magia y nivel_desafio
    }
)
```

Con la tabla, las preguntas sobre el canon son una línea. Las criaturas hostiles de nivel 12 o más, y
el nivel de desafío de cada región:

```text
Criaturas hostiles con nivel de desafío 12 o más:
                       region  nivel_desafio
id
anzu        tierra-entre-rios             14
hidra            islas-aureas             16
[...]
zmey        bosques-de-abedul             15

Nivel de desafío por región:
                   count  mean  max
region
islas-aureas           4  12.2   16
tierra-entre-rios      3  12.0   14
bosques-de-abedul      3  12.0   15
[...]
brumas-verdes          3   9.3   12
```

Las Islas Áureas, con la hidra, la quimera y el basilisco, son la región más peligrosa. Con 22
criaturas, de todos modos, la media de una región de tres puede cambiar mucho con una sola criatura:
cómo describir datos con cuidado es el tema de
[Describir datos: media, dispersión y correlación](../02-matematicas-para-ia/12-describir-datos-media-dispersion-y-correlacion.md),
en el Módulo 2.

### En el mundo real

Un equipo de producto exporta las incidencias de soporte del último trimestre a un CSV. Con pandas lo
carga, filtra las de prioridad alta, agrupa por producto y calcula el tiempo medio de resolución de
cada uno. Lo que en una hoja de cálculo sería una tabla dinámica hecha a mano, aquí es un programa que
se puede repetir cada trimestre con el fichero nuevo y dar siempre el mismo tipo de informe.

### Contraejemplo o caso límite

pandas carga la tabla entera en memoria. Con las 22 fichas del canon, o con unos cientos de miles de
filas, no hay problema. Con el histórico de millones de partidas de un juego en línea, que no cabe en
la memoria del equipo, pandas no sirve tal cual: hacen falta herramientas que trabajan por partes o
reparten el trabajo entre varias máquinas, como Spark, que verás en la Parte III,
[Big data, Hadoop y Spark](../../03-datos/02-big-data-hadoop-y-spark/README.md).

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa pandas para explorar, filtrar y resumir datos en forma de tabla, con columnas de distintos tipos.
- Úsalo para leer y escribir CSV, Excel o JSON tabular.

**Cuándo no:**

- Para cálculo numérico puro con matrices, como el del Módulo 2, NumPy es más directo.
- Para datos que no caben en la memoria del equipo, usa herramientas de datos distribuidos.
- Para un recuento sobre unos pocos diccionarios, un bucle es más sencillo que crear una tabla.

## Resumen

- Un `DataFrame` es una tabla con columnas con nombre y tipo; se crea, por ejemplo, con una lista de
  diccionarios.
- `table["columna"]` selecciona; `table[condición]` filtra, con `&` y `|` para combinar condiciones.
- `groupby(...).agg(...)` agrupa por una columna y resume cada grupo.
- pandas calcula con NumPy por debajo y trabaja con la tabla entera en memoria.

## Siguiente lección

[Aprender Python con un asistente de IA](21-aprender-python-con-un-asistente-de-ia.md)
