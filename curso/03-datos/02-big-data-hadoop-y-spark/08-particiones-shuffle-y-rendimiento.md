---
id: 03-02-08
titulo: "Particiones, shuffle y rendimiento"
parte: 03
modulo: 02
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-02-04, 03-02-06, 03-02-07]
volatilidad: estable
revisado: 2026-12
---

# Particiones, *shuffle* y rendimiento

## Qué vas a aprender

- Cuántas particiones crea Spark al leer y tras un *shuffle*, y cómo cambiarlo.
- Qué operaciones provocan un *shuffle* y cómo verlo en el plan.
- Qué es un *join* por difusión y por qué es tan eficaz con tablas pequeñas.
- Cuándo sirve la caché y cuándo no.
- Qué son el sesgo de datos y el problema de los ficheros pequeños, y cómo evitarlos.

## La idea clave

El rendimiento de Spark depende sobre todo de dos cosas: cómo están repartidos los datos en
particiones y cuántas veces hay que moverlos entre ellas. Un *shuffle* es lo más caro de un trabajo,
porque escribe, envía y vuelve a leer los datos. Casi todos los trucos de rendimiento consisten en
evitar un *shuffle*, en hacerlo con menos datos o en repartir mejor el trabajo entre las particiones.

## Explicación

El programa de esta lección,
[`particiones.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/08-particiones-shuffle-y-rendimiento/particiones.py),
hace seis experimentos con los eventos limpios de julio de 2024 que guardó la lección 06. Desde la
carpeta de la lección 05:

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/08-particiones-shuffle-y-rendimiento/particiones.py
```

Las cifras de esta lección son de un portátil con 4 núcleos y 8 hilos, que Spark ve como 8 núcleos. Las tuyas serán otras; fíjate en las
proporciones.

### 1. Cuántas particiones

```text
Maestro: local[*], paralelismo por defecto: 8

1. Particiones
  Al leer el Parquet: 3 particiones
  Después de agrupar: spark.sql.shuffle.partitions = 8
```

Al leer, Spark parte los ficheros en trozos de un tamaño que calcula: como máximo 128 MB, y menos si
hay pocos datos, para dar trabajo a todos los núcleos que ve, pero no menos de 4 MB. El Parquet de julio es un
fichero de 8 MB, así que salen 3 particiones: solo 3 de los 8 núcleos leen. Con los tres años, 36
ficheros de unos 8 MB, saldrían decenas de particiones.

Tras un *shuffle*, el número de particiones lo fija `spark.sql.shuffle.partitions`. Su valor por
defecto, 200, está pensado para clústeres; el contenedor del curso lo baja a 8 en `spark-defaults.conf`.
Además, la **ejecución adaptativa** (*Adaptive Query Execution*), activada por defecto, junta
particiones pequeñas después de cada *shuffle*: viste en la lección 04 que, con siete regiones, le
basta una tarea.

Para cambiar el reparto a mano hay dos métodos: `repartition(n)` reparte en `n` particiones con un
*shuffle*, y `coalesce(n)` junta particiones sin *shuffle*, solo para reducir su número.

### 2. Qué provoca un *shuffle*

```text
2. ¿Qué provoca un shuffle?
  where + select: no
  groupBy:        sí
  orderBy:        sí
```

Así se ve un `groupBy("region")` sobre tres particiones: la primera etapa agrega dentro de cada
partición, el *shuffle* manda cada región a una partición nueva y la segunda etapa suma.

```mermaid
flowchart LR
    subgraph E1["Etapa 1: agregar por partes"]
        A1["Partición 1"] --> R1["Recuentos<br/>por región"]
        A2["Partición 2"] --> R2["Recuentos<br/>por región"]
        A3["Partición 3"] --> R3["Recuentos<br/>por región"]
    end
    subgraph E2["Etapa 2: sumar"]
        S1["Brañas, Islas Áureas..."]
        S2["Fiordos Grises, Brumas Verdes..."]
    end
    R1 -- shuffle --> S1
    R1 -- shuffle --> S2
    R2 -- shuffle --> S1
    R2 -- shuffle --> S2
    R3 -- shuffle --> S1
    R3 -- shuffle --> S2
```

El programa lo comprueba buscando `Exchange` en el plan, que es como `explain()` llama al *shuffle*
(lo viste en la lección 07). Las operaciones que trabajan fila a fila, como `where`, `select` o
`withColumn`, no lo necesitan: cada partición se procesa sola. Las que necesitan juntar filas de
particiones distintas sí: `groupBy`, `orderBy`, `distinct`, `dropDuplicates`, `repartition` y casi
todos los *joins*.

En la interfaz web, en *Stages*, cada etapa muestra cuánto escribió y leyó en el *shuffle* (*Shuffle
Write* y *Shuffle Read*). Es lo primero que se mira cuando un trabajo es lento.

### 3. El *join* por difusión

Unir los encuentros con el catálogo es unir una tabla de unas 333.000 filas con otra de 22. Spark tiene dos
formas principales de hacerlo:

- **Mezclando los dos lados** (*SortMergeJoin*): reparte las dos tablas por la clave del *join* con un
  *shuffle*, las ordena y las une. Sirve para dos tablas grandes.
- **Por difusión** (*BroadcastHashJoin*): manda la tabla pequeña entera a cada ejecutor, y cada
  partición de la grande se une con ella sin moverse. No hay *shuffle* de la tabla grande.

Spark elige la difusión solo cuando una de las tablas pesa menos de 10 MB
(`spark.sql.autoBroadcastJoinThreshold`). Puedes forzarla con `F.broadcast(tabla)`, como hizo la
práctica 09. El programa ejecuta el *join* con difusión y prohibiéndola, dos veces cada uno:

```text
3. El join por difusión (cada consulta, dos veces: la primera calienta la máquina virtual de Java)
  Con el catálogo pequeño: BroadcastHashJoin, 2,7 s y 0,1 s
  Sin difusión:            SortMergeJoin, 2,0 s y 0,1 s
```

Con un mes de datos, en un solo equipo, la diferencia no se ve: las dos tardan una décima de segundo
una vez caliente la máquina virtual de Java. La ventaja de la difusión está en el plan, no en el
cronómetro: no mueve la tabla grande. En un clúster, con miles de millones de filas, mover la tabla
grande por la red es lo que hace lento un *join*.

### 4. La caché

`cache()` guarda un DataFrame en la memoria de los ejecutores la primera vez que se calcula, para que
las acciones siguientes no tengan que repetir todo el plan:

```text
4. La caché
  Sin caché, dos recuentos: 0,6 s y 0,3 s
  Con caché, dos recuentos: 3,9 s (la llena) y 0,2 s (la usa)
```

Llenar la caché cuesta: 3,9 s frente a los 0,6 s de un recuento normal. Leer del Parquet ya es rápido,
así que la caché solo compensa si se reutiliza muchas veces. Y ocupa memoria: al preparar este módulo,
guardar en caché los tres años de eventos dejó a Spark sin memoria para las agrupaciones, y por eso la
lección 06 vuelve a leer el Parquet en lugar de usar la caché. Úsala cuando un
DataFrame caro de calcular, por ejemplo tras una limpieza con *shuffle*, se usa en varias acciones, y
libérala con `unpersist()` al terminar.

### 5. El sesgo de datos

Un *shuffle* reparte las filas por el valor de una clave. Si unos pocos valores tienen casi todas las
filas, unas pocas particiones se llevan casi todo el trabajo. Es el **sesgo** (*skew*). El programa
reparte los eventos en 8 particiones por el tipo de evento, que solo tiene tres valores:

```text
5. El sesgo: repartir por una columna con pocos valores
  Filas por partición: [0, 333678, 0, 0, 0, 0, 66825, 66818]
  La mayor tiene el 71 % de las filas; 5 están vacías
```

Los encuentros, el 71 % de los eventos, caen todos en la misma partición. Una etapa termina cuando
termina su tarea más lenta: aquí, una tarea hace el trabajo de cinco mientras siete núcleos esperan.
En la interfaz web se ve en la página de cada etapa: una tarea que tarda mucho más que la mediana.

La ejecución adaptativa corrige parte del sesgo en los *joins*, partiendo las particiones demasiado
grandes. En las agrupaciones, Spark ya agrega por partes antes del *shuffle*, como viste en la
lección 02. Si aun así hay sesgo, se reparte por una clave con más valores, o se añade a la clave un
número al azar, se agrega en dos pasos y se junta al final.

### 6. Los ficheros pequeños

El programa escribe los mismos eventos de dos formas, en una carpeta temporal del contenedor, y los
vuelve a leer:

```text
6. Ficheros pequeños: los mismos eventos, escritos de dos formas
  por día, 64 particiones  1984 ficheros de    13 KB; leerlos y agrupar: 3,7 s
  por mes, 1 partición       1 fichero  de 8.218 KB; leerlos y agrupar: 0,3 s
```

Con una carpeta por día y 64 particiones repartidas al azar, cada partición escribe un fichero en
cada una de las 31 carpetas: 1.984 ficheros de 13 KB. Leerlos tarda doce veces más que leer un fichero
de 8 MB, porque cada fichero se abre, se lee su cabecera y se planifica por separado. En un
almacenamiento en la nube, donde cada fichero es una petición por la red, la diferencia es aún mayor.
Por eso la lección 06 escribe una carpeta por mes y junta antes los eventos de cada mes en una
partición. Como regla, apunta a ficheros de entre 100 MB y 1 GB.

### El clúster opcional

En [Spark en tu equipo](05-spark-en-tu-equipo.md) viste cómo arrancar un clúster pequeño, con un
*master* y dos *workers* de un núcleo. Con el clúster encendido, el mismo programa se ejecuta en él con
`--master`:

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/08-particiones-shuffle-y-rendimiento/particiones.py --master spark://spark-master:7077
```

```text
Maestro: spark://spark-master:7077, paralelismo por defecto: 2

1. Particiones
  Al leer el Parquet: 2 particiones
...
3. El join por difusión (cada consulta, dos veces: la primera calienta la máquina virtual de Java)
  Con el catálogo pequeño: BroadcastHashJoin, 8,7 s y 0,2 s
  Sin difusión:            SortMergeJoin, 3,3 s y 0,1 s
...
6. Ficheros pequeños: los mismos eventos, escritos de dos formas
  Solo en modo local: en el clúster, cada ejecutor escribiría en el disco de su contenedor.
```

Con dos núcleos en total, Spark lee el mismo fichero en 2 particiones, y la primera vez todo tarda
más: arrancar los ejecutores y mandarles el código cuesta. En la interfaz del *master*,
[http://localhost:8090](http://localhost:8090), verás la aplicación y sus dos ejecutores. El último
experimento se salta: en un clúster de verdad, los ejecutores escriben en un almacenamiento compartido,
como HDFS o S3, y aquí cada uno solo tiene el disco de su contenedor.

## Ejemplos

### En el proyecto conductor

Las decisiones de esta lección ya están en el código del módulo: la lección 06 escribe una carpeta por
mes con un fichero, la práctica 09 difunde las tablas de palabras vacías y de variantes, y la práctica
12 calcula sus tablas a partir del Parquet que acaba de escribir, sin repetir la limpieza.

### En el mundo real

Un trabajo nocturno que une las ventas del día con la tabla de clientes tarda tres horas, y casi todo
el tiempo se va en una sola tarea. La interfaz web lo delata: un cliente, una cadena de tiendas que
compra a través de una sola cuenta, tiene millones de ventas. El equipo separa ese cliente, une el
resto como siempre y lo junta al final. El trabajo baja a veinte minutos.

### Contraejemplo o caso límite

Alguien lee que la caché acelera Spark y añade `cache()` a cada DataFrame de su programa. Los
ejecutores se quedan sin memoria, Spark empieza a descartar y recalcular datos, y el programa tarda más
que antes. La caché es una herramienta para un DataFrame que se reutiliza, no una opción general.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Mira el plan con `explain()` y las etapas en la interfaz web antes de optimizar nada.
- Difunde las tablas pequeñas con las que unes tablas grandes.
- Junta los datos antes de escribir, para obtener pocos ficheros grandes.
- Usa la caché para un DataFrame caro que se usa en varias acciones, y libérala después.

**Cuándo no:**

- No dejes `spark.sql.shuffle.partitions` en 200 en un portátil, ni en 8 en un clúster grande.
- No particiones por una columna con pocos valores, ni escribas por una con demasiados.
- No guardes en caché por costumbre.
- No saques conclusiones de tiempos medidos una sola vez: la primera ejecución incluye el arranque.

## Resumen

- Spark lee en trozos de hasta 128 MB, y tras un *shuffle* usa `spark.sql.shuffle.partitions`
  particiones, que la ejecución adaptativa ajusta.
- `groupBy`, `orderBy`, `distinct` y casi todos los *joins* provocan un *shuffle*: en el plan, un
  `Exchange`.
- El *join* por difusión manda la tabla pequeña a cada ejecutor y evita mover la grande.
- La caché compensa solo si se reutiliza, y ocupa memoria.
- El sesgo deja el trabajo en pocas tareas; los ficheros pequeños hacen lenta la lectura.

## Siguiente lección

[Procesa un corpus de texto con Spark](09-procesa-un-corpus-de-texto-con-spark.md)
