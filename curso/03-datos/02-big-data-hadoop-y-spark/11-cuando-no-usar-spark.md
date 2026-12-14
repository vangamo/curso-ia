---
id: 03-02-11
titulo: "Cuándo no usar Spark"
parte: 03
modulo: 02
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-02-01, 03-02-08, 03-02-10, 03-01-04]
volatilidad: estable
revisado: 2026-12
---

# Cuándo no usar Spark

## Qué vas a aprender

- Cómo comparar Spark con una herramienta de un solo equipo con una medida justa: los mismos datos, la
  misma consulta y el mismo resultado.
- Por qué, en un solo equipo, DuckDB gana a Spark.
- Qué alternativas hay a Spark cuando los datos caben en una máquina.
- Reglas para decidir según el volumen, el tipo de trabajo y lo que ya tienes.

## La idea clave

Spark está hecho para repartir el trabajo entre muchas máquinas, y eso tiene un coste fijo: arrancar
la máquina virtual de Java, planificar etapas y tareas, mover datos en cada *shuffle*. Si tus datos
caben en un equipo, una herramienta pensada para un solo equipo, como DuckDB, hace el mismo trabajo
en menos tiempo y con menos memoria. Spark compensa cuando los datos o el cálculo no caben en una
máquina, o cuando ya trabajas en una plataforma que lo usa.

## Explicación

### La medida

La pregunta es concreta: la **actividad diaria de cada región** en los tres años de registros de
partidas. Para cada día y cada región, cuántas partidas, encuentros y victorias hubo y cuántos grupos
jugaron. Es una consulta SQL, la misma para los dos motores, en
[`actividad.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/11-cuando-no-usar-spark/actividad.py):

```sql
SELECT fecha, region,
       COUNT(DISTINCT evento_id) FILTER (WHERE tipo_evento = 'inicio_partida') AS partidas,
       COUNT(DISTINCT evento_id) FILTER (WHERE tipo_evento = 'encuentro') AS encuentros,
       COUNT(DISTINCT evento_id) FILTER (WHERE resultado = 'victoria') AS victorias,
       COUNT(DISTINCT grupo_id) AS grupos
FROM eventos
WHERE tipo_evento IS NOT NULL
GROUP BY fecha, region
ORDER BY fecha, region
```

`COUNT(DISTINCT evento_id)` descarta los eventos repetidos, y las líneas cortadas no tienen tipo: así
la consulta da el resultado limpio también sobre los JSON en bruto. Cada motor la ejecuta dos veces: sobre
los JSON Lines comprimidos de la lección 05 y sobre el Parquet de la lección 06.

DuckDB, que conoces de [SQL para consultar datos](../01-ingenieria-de-datos/04-sql-para-consultar-datos.md),
se ejecuta en el proyecto de uv. Desde `codigo/`:

```bash
uv run python 03-datos/02-big-data-hadoop-y-spark/11-cuando-no-usar-spark/medida_duckdb.py --formato json
uv run python 03-datos/02-big-data-hadoop-y-spark/11-cuando-no-usar-spark/medida_duckdb.py --formato parquet
```

Spark, en el contenedor, desde la carpeta de la lección 05:

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/11-cuando-no-usar-spark/medida_spark.py --formato json
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/11-cuando-no-usar-spark/medida_spark.py --formato parquet
```

Cada ejecución es un proceso nuevo, para que una medida no caliente la siguiente. La última línea de
cada una es una **huella** del resultado: el número de filas, los totales y un resumen SHA-256 de
todas las filas. Si las huellas coinciden, los dos motores han calculado exactamente lo mismo.

### El resultado

En el equipo de referencia, un portátil con 4 núcleos y 8 hilos, 16 GB de RAM y Windows 10, el 14 de
diciembre de 2026:

```text
DuckDB 2.0.1, límite de memoria 2GB; 8 procesadores lógicos, win32, Python 3.15.2
json: 35,5 s, memoria máxima del proceso 1.628 MB
7.672 filas; partidas, encuentros, victorias y grupos: 2.457.588, 12.290.198, 5.652.576, 2.298.267; SHA-256 c5aa03a63f849131
DuckDB 2.0.1, límite de memoria 2GB; 8 procesadores lógicos, win32, Python 3.15.2
parquet: 26,4 s, memoria máxima del proceso 2.019 MB
7.672 filas; partidas, encuentros, victorias y grupos: 2.457.588, 12.290.198, 5.652.576, 2.298.267; SHA-256 c5aa03a63f849131
```

```text
Spark 4.3.0, local[*]; 8 procesadores lógicos, linux, Python 3.13.7
Arranque de la sesión: 12,9 s
json: 80,9 s, memoria máxima: Java 2.027 MB y Python 131 MB
7.672 filas; partidas, encuentros, victorias y grupos: 2.457.588, 12.290.198, 5.652.576, 2.298.267; SHA-256 c5aa03a63f849131
Spark 4.3.0, local[*]; 8 procesadores lógicos, linux, Python 3.13.7
Arranque de la sesión: 9,7 s
parquet: 47,4 s, memoria máxima: Java 2.093 MB y Python 132 MB
7.672 filas; partidas, encuentros, victorias y grupos: 2.457.588, 12.290.198, 5.652.576, 2.298.267; SHA-256 c5aa03a63f849131
```

En resumen:

| | JSON Lines (352 MB) | Parquet (296 MB) | Memoria máxima |
| --- | --- | --- | --- |
| DuckDB | 35,5 s | 26,4 s | 1,6 a 2,0 GB |
| Spark | 80,9 s, más 13 s de arranque | 47,4 s, más 10 s de arranque | 2,1 GB, más el Python |

Las cuatro huellas son iguales: el mismo resultado, fila a fila. DuckDB tarda entre el 44 % y el 56 % de
lo que tarda Spark, sin contar el arranque de Spark, con una memoria parecida.

Dos detalles de la medida. El primero: DuckDB usa, si no se le dice otra cosa, hasta el 80 % de la
memoria del equipo. Sin límite, con el Parquet, tardó 16,3 s pero llegó a 4,7 GB, demasiado para un
portátil de 8 GB. Con `--memoria 2GB`, el valor por defecto del programa, escribe en disco lo que no le
cabe, como Spark, que tiene 1,5 GB para su *driver*. El segundo: en Windows, Spark lee los datos a
través de la carpeta compartida con el contenedor, que es más lenta que el disco. En Linux, sin esa
capa, Spark leería más deprisa, pero seguiría pagando el coste de coordinar que verás a continuación.

Esta medida es de un equipo concreto, no una cifra general. En el tuyo saldrán otros tiempos; compara
las proporciones.

### Por qué gana DuckDB en un solo equipo

- **No hay coordinación.** DuckDB es una biblioteca dentro de tu proceso: no arranca una máquina
  virtual de Java, no planifica trabajos ni etapas, no manda tareas a ejecutores.
- **No hay *shuffle* por la red.** En un solo proceso, juntar los datos de una agrupación es mover
  punteros en la memoria. Spark, incluso en modo local, escribe los datos del *shuffle* en ficheros
  y los vuelve a leer, porque está diseñado para que vayan de una máquina a otra.
- **Está hecho para un equipo.** DuckDB procesa los datos por columnas y en bloques, aprovecha todos
  los núcleos y la memoria del equipo, y escribe en disco solo lo que no cabe.

Spark paga ese coste porque le permite algo que DuckDB no hace: repartir el trabajo entre cien
máquinas y sobrevivir a que una falle.

### Las alternativas a Spark en un equipo

- **DuckDB:** SQL sobre ficheros, *DataFrames* de pandas o bases de datos. Es la que usa el curso.
- **Polars:** una biblioteca de *DataFrames* escrita en Rust, con una API parecida a la de Spark y
  ejecución perezosa. Una buena opción si prefieres *DataFrames* a SQL.
- **pandas:** la más conocida. Carga la tabla entera en memoria, así que sirve hasta unos pocos
  gigabytes; viste en la lección 01 que tres años de registros ya no le caben con holgura.

El curso no añade Polars al proyecto: con DuckDB y pandas ya tienes las dos formas de trabajar, SQL y
*DataFrames*.

### Reglas para decidir

1. **Si los datos caben en el disco de un equipo** y el trabajo es SQL o *DataFrames*, empieza por una
   herramienta de un solo equipo: DuckDB, Polars o pandas. Hoy eso cubre cientos de gigabytes.
2. **Usa Spark cuando los datos o el cálculo no caben en una máquina**, aunque sea grande, o cuando
   el tiempo de una máquina no te alcanza.
3. **Usa Spark cuando ya está ahí:** si tu empresa trabaja en Databricks, EMR o una plataforma similar,
   con los datos y los permisos en ella, usa lo que hay aunque los datos sean pequeños.
4. **Usa Spark cuando el equipo ya lo conoce**, y el mismo código tendrá que crecer después.
5. **Mide antes de cambiar:** una medida como la de esta lección, con tus datos, cuesta una tarde.

## Ejemplos

### En el proyecto conductor

La tabla de actividad diaria de *El Bestiario* sale igual con DuckDB que con Spark. Con los registros
de hoy, DuckDB es la mejor herramienta. La práctica de la lección 12 la calcula con Spark para que
practiques el camino que necesitarías si el juego creciera cien veces, o para trabajar en una
plataforma como Databricks.

### En el mundo real

Una empresa de comercio electrónico migra sus informes diarios de un clúster de Spark a DuckDB en una
sola máquina: sus datos de ventas, unos 200 GB en Parquet, se procesan en minutos, y el coste de la
nube baja a una fracción. Mantiene Spark solo para el trabajo que une los registros de navegación de
todos sus clientes, varios terabytes al día.

### Contraejemplo o caso límite

Un equipo lleva cinco años con todos sus trabajos en Databricks, con sus permisos, su catálogo y sus
alertas. Uno de los trabajos procesa solo 2 GB al día, y alguien propone pasarlo a DuckDB en un
servidor aparte. Ganaría unos segundos, pero tendría que mantener otro servidor, otra forma de
desplegar y otros permisos. Aquí la regla 3 pesa más que la velocidad.

## Cuándo sí / cuándo no

**Cuándo sí usar Spark:**

- Los datos o el cálculo no caben en una máquina.
- Ya trabajas en una plataforma basada en Spark.
- El trabajo tiene que crecer y el equipo ya conoce Spark.

**Cuándo no:**

- Los datos caben en el disco de un equipo y el trabajo es SQL o *DataFrames*.
- Necesitas respuestas en milisegundos para una aplicación: Spark tarda segundos solo en planificar.
- Nadie en el equipo conoce Spark y nada obliga a usarlo.

## Resumen

- Con los mismos datos y la misma consulta, DuckDB tardó alrededor de la mitad que Spark en un equipo
  de 8 procesadores, con el mismo resultado fila a fila.
- Spark paga arrancar Java, planificar y mover datos en cada *shuffle*; a cambio, puede repartir el
  trabajo entre muchas máquinas.
- DuckDB, Polars y pandas son las alternativas en un solo equipo.
- Elige Spark por el volumen, por la plataforma que ya tienes o por el equipo, no por costumbre.
- Mide con tus datos antes de decidir.

## Siguiente lección

[Procesa los registros de partidas: Spark o Databricks](12-procesa-los-registros-de-partidas-spark-o-databricks.md)
