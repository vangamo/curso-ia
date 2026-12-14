---
id: 03-02-06
titulo: "DataFrames con PySpark"
parte: 03
modulo: 02
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-02-05, 02-01-20, 03-01-03]
volatilidad: estable
revisado: 2026-12
---

# DataFrames con PySpark

## Qué vas a aprender

- Cómo leer JSON Lines y Parquet en un DataFrame de Spark, con un esquema fijo.
- Las operaciones básicas: elegir columnas, filtrar, calcular columnas, agrupar y unir.
- Cómo escribir el resultado en Parquet, en una carpeta por mes.
- En qué se parece y en qué se diferencia un DataFrame de Spark de uno de pandas.
- Por qué conviene evitar las funciones de Python (UDF) dentro de Spark.

## La idea clave

Un [DataFrame](../../glosario.md#d) de Spark es una tabla con columnas y tipos, como uno de pandas,
pero repartida en particiones y calculada de forma perezosa. Se escribe casi igual: `select`, `where`,
`withColumn`, `groupBy` y `join`. La diferencia está en lo que no se ve: cada operación añade un paso
al plan, y nada se calcula hasta una acción. Para que Spark pueda optimizar el plan, usa sus funciones
y no las tuyas en Python.

## Explicación

El programa de esta lección,
[`dataframes.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/06-dataframes-con-pyspark/dataframes.py),
analiza un mes de registros de partidas, julio de 2024. Las funciones de lectura y limpieza, que usan
también las lecciones siguientes, están en
[`comun/eventos_spark.py`](../../../codigo/comun/eventos_spark.py). Con el contenedor de la lección
anterior encendido, desde su carpeta:

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/06-dataframes-con-pyspark/dataframes.py
```

### Leer con un esquema

```python
EVENT_SCHEMA = (
    "evento_id STRING, tipo_evento STRING, ts TIMESTAMP, partida_id STRING, grupo_id STRING, "
    "region STRING, jugadores INT, nivel_grupo INT, criatura_id STRING, resultado STRING, rondas INT, "
    "dano_infligido INT, dano_recibido INT, duracion_min INT, encuentros INT, victorias INT"
)

events = spark.read.schema(EVENT_SCHEMA).json(str(logs_dir))
events = events.where(F.col("fecha") >= F.lit(start)).where(F.col("fecha") <= F.lit(end))
```

`spark.read.json` lee JSON Lines, comprimido o no. Se le da el **esquema**: los
nombres y tipos de las columnas. Sin él, Spark lee todos los ficheros una vez para deducirlo y después
otra para procesarlos. Con él, además, una línea cortada da una fila con todo nulo en lugar de una
columna rara.

La columna `fecha` no está en los JSON: sale del nombre de las carpetas, `fecha=2024-07-01`. Al
filtrar por ella, Spark solo abre las carpetas de julio. Es la **poda de particiones**, y por eso se
lee la carpeta entera y se filtra después, en lugar de escribir la lista de ficheros.

```text
Esquema:
root
 |-- evento_id: string (nullable = true)
 |-- tipo_evento: string (nullable = true)
 |-- ts: timestamp (nullable = true)
 ...
 |-- victorias: integer (nullable = true)
 |-- fecha: date (nullable = true)

Del 2024-07-01 al 2024-07-31: 467.990 líneas, 467.321 eventos limpios (669 cortadas o repetidas)
```

La limpieza son dos operaciones, descartar las filas sin tipo o sin hora y quitar los eventos
repetidos por su identificador:

```python
events.dropna(subset=["evento_id", "tipo_evento", "ts"]).dropDuplicates(["evento_id"])
```

Es la misma limpieza de [Calidad del dato](../01-ingenieria-de-datos/08-calidad-del-dato.md), escrita
para Spark.

### Elegir, filtrar y calcular columnas

```python
def encounters(events: DataFrame) -> DataFrame:
    return (
        events.where(F.col("tipo_evento") == "encuentro")
        .select("fecha", "ts", "grupo_id", "region", "criatura_id", "resultado", "dano_infligido", "dano_recibido")
        .withColumn("victoria", F.col("resultado") == "victoria")
        .withColumn("balance_dano", F.col("dano_infligido") - F.col("dano_recibido"))
    )
```

- `where` (o su sinónimo `filter`) se queda con las filas que cumplen la condición.
- `select` elige columnas.
- `withColumn` añade una columna calculada, o sustituye una existente.

Las columnas se escriben con `F.col("nombre")`, y las operaciones con ellas (`==`, `-`, `&`) no se
calculan en Python: construyen una expresión que Spark ejecuta en cada partición. `F` es el módulo de
funciones de Spark (`from pyspark.sql import functions as F`), con cientos de ellas: fechas, textos,
redondeos, condiciones.

### Agrupar y unir

```python
stats = encounters.groupBy("criatura_id").agg(
    F.count("*").alias("encuentros"),
    F.round(F.avg(F.col("victoria").cast("int")), 3).alias("tasa_victoria"),
    F.round(F.avg("balance_dano"), 1).alias("balance_medio"),
)
stats.join(catalog.select(F.col("id").alias("criatura_id"), "nombre", "nivel_desafio"), "criatura_id")
```

`groupBy` con `agg` calcula varias agregaciones a la vez; `alias` les pone nombre. Después, `join` une
cada criatura con su fila del catálogo del Módulo 1, por la columna `criatura_id`. El catálogo se lee
de su fichero Parquet con `spark.read.parquet`. El resultado:

```text
+----------+-------------+----------+-------------+-------------+
|nombre    |nivel_desafio|encuentros|tasa_victoria|balance_medio|
+----------+-------------+----------+-------------+-------------+
|Bean sídhe|6            |14775     |0.729        |8.4          |
|Trasgu    |6            |15116     |0.728        |8.5          |
|Kappa     |7            |16052     |0.649        |7.4          |
...
|Anzû      |14           |15888     |0.108        |-3.9         |
|Zmey      |15           |15845     |0.074        |-6.0         |
|Hidra     |16           |14256     |0.052        |-8.1         |
+----------+-------------+----------+-------------+-------------+
```

Cuanto más alto el nivel de desafío, menos ganan los grupos: los grupos ganan al 73 % de los
encuentros con una *bean sídhe* y solo al 5 % de los encuentros con la hidra. `show()` escribe los
decimales con punto: es la salida de Spark, no la del curso.

### Escribir en Parquet

```python
with_month(events).repartition("mes").write.mode("overwrite").partitionBy("mes").parquet(str(out_dir))
```

Parquet es el formato natural de Spark, por las razones de
[Formatos columnares: Parquet](../01-ingenieria-de-datos/03-formatos-columnares-parquet.md).
`partitionBy("mes")` escribe una carpeta por mes, `mes=2024-07`, con la misma poda de particiones al
leer. Dos detalles:

- `repartition("mes")` junta los eventos de cada mes en una partición antes de escribir. Sin él, cada
  una de las 8 particiones escribiría su propio fichero en cada carpeta.
- Por mes, y no por día: un día de eventos ocupa unos 240 KB en Parquet, y miles de ficheros tan
  pequeños son lentos. Lo medirás en la lección 08.

```text
Limpios y escritos en Parquet en 17,7 s: 1 fichero en /curso/proyectos/el-bestiario/datos/eventos
```

El programa escribe el Parquet justo después de limpiar, y para todo lo demás lee el Parquet: es más
rápido que volver a leer y limpiar los JSON en cada acción. Un mes de eventos limpios ocupa un solo
fichero de unos 8 MB.

El programa configura `spark.sql.sources.partitionOverwriteMode` como `dynamic`: con `overwrite`,
solo se sustituyen las carpetas de los meses que se escriben, y no todas.

Para que la lección 11 tenga los tres años en Parquet, ejecútalo una vez con el periodo entero:
añade `--desde 2024-01-01 --hasta 2026-12-31` a la orden. En el equipo de referencia tardó unos cinco
minutos y escribió 36 ficheros, uno por mes.

### Diferencias con pandas

Si vienes de [pandas: tablas de datos](../../02-bases-tecnicas/01-python-para-ia/20-pandas-tablas-de-datos.md),
lo nuevo es esto:

| | pandas | Spark |
| --- | --- | --- |
| Dónde están los datos | En la memoria de tu proceso | Repartidos en particiones, en los ejecutores |
| Cuándo se calcula | En cada línea | Al llegar a una acción |
| Orden de las filas | Tiene un índice y un orden | No hay índice; el orden solo existe si lo pides con `orderBy` |
| Ver los datos | Escribes la variable | `show()` o `limit(n).toPandas()` |
| Modificar | Puedes cambiar una celda | Cada operación devuelve un DataFrame nuevo; el anterior no cambia |

Para pasar un resultado pequeño a pandas, por ejemplo para dibujarlo, usa `toPandas()`: trae todas las
filas al *driver*. Úsalo con agregados, nunca con los registros enteros.

### Por qué evitar las UDF de Python

Spark deja escribir funciones propias en Python, las **UDF** (*user-defined functions*), y aplicarlas a
una columna:

```python
@F.udf(returnType=IntegerType())
def balance_udf(dealt, received):
    if dealt is None or received is None:
        return None
    return dealt - received
```

Funciona, pero cada fila tiene que salir de la máquina virtual de Java, pasar a un proceso de Python,
calcularse y volver. Y Spark no sabe qué hace la función, así que no puede optimizarla. El programa
suma la diferencia de daño de los encuentros de julio de las dos formas:

```text
  funciones de Spark: 0,5 s
  UDF de Python: 3,4 s
```

La UDF tarda casi siete veces más; con los tres años, 12,0 s frente a 2,3 s. Casi siempre hay una función de Spark que hace lo que necesitas: búscala antes de escribir
una UDF. Si de verdad la necesitas, las UDF de pandas (`@F.pandas_udf`) procesan bloques de filas con
Arrow y son mucho más rápidas que las de fila a fila.

## Ejemplos

### En el proyecto conductor

La tabla de criaturas de esta lección es la primera vista del equilibrio del juego: cuánto ganan los
grupos a cada criatura. La práctica de la lección 12 hace un cálculo parecido para cada grupo, el
historial de cada grupo con cada criatura, que la Parte IV usará para recomendar criaturas a los grupos.

### En el mundo real

Una tienda en línea guarda cada día millones de eventos de su web: visitas, búsquedas, productos
añadidos a la cesta y compras. Un trabajo de Spark lee los eventos del día con su esquema, descarta los
de robots, une cada compra con la tabla de productos y escribe en Parquet, por día, las ventas por
categoría. Los analistas las consultan después con SQL.

### Contraejemplo o caso límite

Un analista traduce a Spark su código de pandas línea a línea, con un bucle que recorre las filas con
`collect()` y una UDF para cada cálculo. En su portátil, con una muestra, funciona. En el clúster, con
los datos de un año, el *driver* se queda sin memoria en el `collect()`. Un DataFrame de Spark no se
recorre: se transforma.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Lee siempre con un esquema fijo cuando lo conoces.
- Filtra por las columnas de partición para leer solo lo necesario.
- Usa las funciones de `pyspark.sql.functions` para calcular columnas.
- Escribe los resultados en Parquet, particionados por una columna que se filtre a menudo.

**Cuándo no:**

- No uses `collect()` ni `toPandas()` con tablas grandes.
- No escribas UDF de Python si hay una función de Spark que lo hace.
- No particiones por una columna con muchos valores pequeños: tendrás miles de ficheros diminutos.

## Resumen

- Un DataFrame de Spark es una tabla repartida en particiones y calculada de forma perezosa.
- `spark.read.schema(...).json(...)` y `spark.read.parquet(...)` leen; `write.partitionBy(...)` escribe.
- `where`, `select`, `withColumn`, `groupBy().agg()` y `join` cubren la mayoría de los trabajos.
- A diferencia de pandas, no hay índice ni orden, nada se modifica y nada se calcula hasta una acción.
- Las UDF de Python son varias veces más lentas que las funciones de Spark.

## Siguiente lección

[Spark SQL](07-spark-sql.md)
