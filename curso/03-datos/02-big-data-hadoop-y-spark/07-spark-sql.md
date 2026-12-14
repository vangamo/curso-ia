---
id: 03-02-07
titulo: "Spark SQL"
parte: 03
modulo: 02
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-02-06, 03-01-04]
volatilidad: estable
revisado: 2026-12
---

# Spark SQL

## Qué vas a aprender

- Cómo consultar un DataFrame con SQL, a través de una vista temporal.
- Por qué SQL y DataFrames dan el mismo plan, y cómo comprobarlo.
- Cómo leer el plan físico de una consulta con `explain`.
- Dos funciones de ventana: un *ranking* dentro de cada grupo y un acumulado.

## La idea clave

Spark entiende SQL. Le das nombre a un DataFrame con una **vista temporal** y lo consultas con
`spark.sql("SELECT ...")`, que devuelve otro DataFrame. Por dentro, SQL y DataFrames pasan por el mismo
optimizador y acaban en el mismo plan: no hay uno más rápido que otro. Elige el que se lea mejor para
cada consulta, y combínalos cuando convenga.

## Explicación

El programa de esta lección,
[`spark_sql.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/07-spark-sql/spark_sql.py), lee
los eventos limpios de julio de 2024 que guardó en Parquet la lección anterior, así que ejecútala antes.
Desde la carpeta de la lección 05:

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/07-spark-sql/spark_sql.py
```

### Vistas temporales

Para consultar un DataFrame con SQL, primero se le da un nombre:

```python
events.createOrReplaceTempView("eventos")
catalog.createOrReplaceTempView("catalogo")
```

Una vista temporal no copia nada ni escribe nada: es un nombre para el plan del DataFrame, que solo
existe mientras dura la sesión. A partir de ahí, `eventos` y `catalogo` se usan como tablas:

```python
spark.sql("""
SELECT region, COUNT(*) AS partidas, ROUND(AVG(jugadores), 2) AS jugadores_medios
FROM eventos
WHERE tipo_evento = 'inicio_partida'
GROUP BY region
ORDER BY partidas DESC
""").show()
```

```text
+-----------------+--------+----------------+
|           region|partidas|jugadores_medios|
+-----------------+--------+----------------+
|bosques-de-abedul|    9825|            3.97|
|           branas|    9764|             4.0|
|tierra-entre-rios|    9496|            4.01|
|   fiordos-grises|    9493|            3.95|
|   islas-del-alba|    9489|            3.96|
|     islas-aureas|    9384|            3.96|
|    brumas-verdes|    9374|            3.95|
+-----------------+--------+----------------+
```

Es el SQL de [SQL para consultar datos](../01-ingenieria-de-datos/04-sql-para-consultar-datos.md):
`SELECT`, `WHERE`, `GROUP BY` y `ORDER BY` funcionan igual. Spark SQL sigue el estándar ANSI, con
algunas funciones propias, y `spark.sql` devuelve un DataFrame: puedes seguir trabajando con él en
Python, o guardarlo.

### El mismo plan

La misma consulta, con DataFrames:

```python
events.where(F.col("tipo_evento") == "inicio_partida")
      .groupBy("region")
      .agg(F.count("*").alias("partidas"), F.round(F.avg("jugadores"), 2).alias("jugadores_medios"))
      .orderBy(F.desc("partidas"))
```

Spark tiene un método que compara dos planes después de optimizarlos, `sameSemantics`:

```text
¿El mismo plan con SQL y con DataFrames? True
```

Las dos versiones pasan por el mismo optimizador, llamado *Catalyst*. Primero, SQL y DataFrames se
convierten en el mismo plan lógico, que dice qué se calcula. Después, Catalyst lo optimiza, por ejemplo
aplicando los filtros lo antes posible. Por último, elige cómo ejecutarlo: el plan físico. Elegir SQL
o DataFrames es una cuestión de legibilidad, no de rendimiento.

### Leer un plan con `explain`

`explain()` muestra el plan físico. Se lee de abajo arriba, en el orden en que se ejecuta:

```text
== Physical Plan ==
AdaptiveSparkPlan isFinalPlan=false
+- Sort [partidas#41L DESC NULLS LAST], true, 0
   +- Exchange rangepartitioning(partidas#41L DESC NULLS LAST, 8), ENSURE_REQUIREMENTS, [plan_id=105]
      +- HashAggregate(keys=[region#5], functions=[count(1), avg(jugadores#6)])
         +- Exchange hashpartitioning(region#5, 8), ENSURE_REQUIREMENTS, [plan_id=102]
            +- HashAggregate(keys=[region#5], functions=[partial_count(1), partial_avg(jugadores#6)])
               +- Project [region#5, jugadores#6]
                  +- Filter ((((isnotnull(fecha#16) AND isnotnull(tipo_evento#1)) AND (fecha#16 >= 2024-07-01)) AND (fecha#16 <= 2024-07-31)) AND (tipo_evento#1 = inicio_partida))
                     +- FileScan parquet [tipo_evento#1,region#5,jugadores#6,fecha#16,mes#17] Batched: true, DataFilters: [isnotnull(fecha#16), isnotnull(tipo_evento#1), (fecha#16 >= 2024-07-01), (fecha#16 <= 2024-07-31..., Format: Parquet, Location: InMemoryFileIndex(1 paths)[file:/curso/proyectos/el-bestiario/datos/eventos], PartitionFilters: [isnotnull(mes#17), (mes#17 >= 2024-07), (mes#17 <= 2024-07)], PushedFilters: [IsNotNull(fecha), IsNotNull(tipo_evento), GreaterThanOrEqual(fecha,2024-07-01), LessThanOrEqual(..., ReadSchema: struct<tipo_evento:string,region:string,jugadores:int,fecha:date>
```

- **`FileScan parquet`:** la lectura. `PartitionFilters` es la poda de particiones: la función que lee
  los eventos filtra también por la carpeta (`mes`), así que Spark solo lee la de julio. `PushedFilters` son
  los filtros que Spark pasa al lector de Parquet, que puede saltarse bloques enteros del fichero.
  `ReadSchema` dice que solo lee cuatro columnas de las 17 del fichero: Parquet es columnar.
- **`Filter` y `Project`:** el filtro de la consulta y la elección de columnas.
- **`HashAggregate` con `partial_count`:** la agregación por partes, dentro de cada partición.
- **`Exchange hashpartitioning(region, 8)`:** el *shuffle*, que reparte los recuentos parciales en 8
  particiones según la región.
- **El segundo `HashAggregate`:** suma los recuentos de cada región.
- **`Exchange rangepartitioning` y `Sort`:** el `ORDER BY` necesita otro *shuffle*, para ordenar.

`AdaptiveSparkPlan isFinalPlan=false` indica que Spark puede cambiar el plan mientras se ejecuta, según
lo que vaya midiendo; lo verás en la lección siguiente.

### Funciones de ventana

Una función de ventana calcula algo para cada fila mirando un grupo de filas, la **ventana**, sin
juntarlas en una. `PARTITION BY` dice qué filas forman la ventana, y `ORDER BY`, en qué orden se
recorren. Las tres criaturas con más encuentros de cada región:

```sql
WITH por_criatura AS (
    SELECT e.region, c.nombre, COUNT(*) AS encuentros
    FROM eventos AS e
    JOIN catalogo AS c ON c.id = e.criatura_id
    WHERE e.tipo_evento = 'encuentro'
    GROUP BY e.region, c.nombre
)
SELECT region, nombre, encuentros, puesto
FROM (
    SELECT *, RANK() OVER (PARTITION BY region ORDER BY encuentros DESC) AS puesto
    FROM por_criatura
)
WHERE puesto <= 3
ORDER BY region, puesto
```

```text
+-----------------+----------+----------+------+
|region           |nombre    |encuentros|puesto|
+-----------------+----------+----------+------+
|bosques-de-abedul|Zmey      |10142     |1     |
|bosques-de-abedul|Leshy     |9161      |2     |
|bosques-de-abedul|Rusalkas  |9152      |3     |
|branas           |Cuélebre  |10034     |1     |
|branas           |Ojáncanu  |9834      |2     |
|branas           |Trasgu    |9322      |3     |
...
|tierra-entre-rios|Anzû      |9470      |1     |
|tierra-entre-rios|Lamassu   |9148      |2     |
|tierra-entre-rios|Mušḫuššu  |9049      |3     |
+-----------------+----------+----------+------+
```

`RANK()` numera las filas de cada región por encuentros; con un empate, dos filas tendrían el mismo
puesto. En cada región mandan sus propias criaturas: los grupos juegan sobre todo en su región
favorita, y allí se encuentran con las criaturas de esa tradición.

La segunda ventana no tiene `PARTITION BY`: recorre todos los días en orden y suma las partidas de los
días anteriores, un acumulado:

```sql
SELECT fecha, COUNT(*) AS partidas,
       SUM(COUNT(*)) OVER (ORDER BY fecha) AS acumulado
FROM eventos
WHERE tipo_evento = 'inicio_partida'
GROUP BY fecha
ORDER BY fecha
```

```text
+----------+--------+---------+
|     fecha|partidas|acumulado|
+----------+--------+---------+
|2024-07-01|    1603|     1603|
|2024-07-02|    1645|     3248|
|2024-07-03|    1674|     4922|
|2024-07-04|    1827|     6749|
|2024-07-05|    2346|     9095|
|2024-07-06|    3513|    12608|
|2024-07-07|    2995|    15603|
+----------+--------+---------+
only showing top 7 rows
```

El 6 de julio de 2024 fue sábado: más del doble de partidas que el lunes 1. Ventanas como esta, sin
`PARTITION BY`, llevan todas las filas a una sola partición; con tres años de días no importa, pero
con millones de filas sería un cuello de botella.

En Python, las ventanas se escriben con `Window.partitionBy(...).orderBy(...)` y una función como
`F.rank().over(ventana)`. La práctica de la lección 09 las usa así.

## Ejemplos

### En el proyecto conductor

Las consultas de esta lección responden preguntas de diseño del juego: qué regiones se juegan más,
qué criaturas ven más los grupos en cada una y cómo crece la actividad. La tabla de actividad diaria
de la práctica es la base para responderlas sin volver a leer los registros.

### En el mundo real

Un equipo de analistas de un banco conoce SQL pero no Python. Los ingenieros de datos preparan con
DataFrames las tablas limpias de movimientos y las registran en el catálogo; los analistas las
consultan con SQL desde un cuaderno o una herramienta de informes conectada a Spark. Las dos partes
usan el mismo motor y el mismo optimizador.

### Contraejemplo o caso límite

Alguien construye una consulta SQL juntando textos en Python, con los valores que escribe el usuario:
`f"SELECT * FROM eventos WHERE region = '{region}'"`. Con una región como `x' OR '1'='1`, la consulta
devuelve todo. Es la inyección de SQL, también en Spark. Para valores que vienen de fuera, usa
DataFrames con `F.col("region") == region`, o los parámetros de `spark.sql` (`args`).

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa SQL para consultas largas con varias uniones y agregaciones, que se leen mejor así.
- Usa DataFrames para pasos que se construyen en Python, como un filtro que depende de un argumento.
- Usa `explain()` para ver qué hará Spark antes de lanzar una consulta cara.
- Usa funciones de ventana para *rankings*, acumulados y comparaciones con la fila anterior.

**Cuándo no:**

- No creas que SQL es más lento o más rápido que los DataFrames: es el mismo plan.
- No construyas SQL juntando textos con valores que vienen de fuera.
- No uses ventanas sin `PARTITION BY` sobre tablas enormes.

## Resumen

- `createOrReplaceTempView` da nombre a un DataFrame para usarlo en `spark.sql`.
- SQL y DataFrames pasan por el mismo optimizador y dan el mismo plan; `sameSemantics` lo comprueba.
- `explain()` muestra el plan físico: la lectura con sus filtros, las agregaciones y los *shuffles*.
- Las funciones de ventana calculan por grupos de filas sin juntarlas: `RANK() OVER (PARTITION BY ...)`
  y `SUM(...) OVER (ORDER BY ...)`.

## Siguiente lección

[Particiones, *shuffle* y rendimiento](08-particiones-shuffle-y-rendimiento.md)
