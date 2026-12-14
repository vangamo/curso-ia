---
id: 03-02-05
titulo: "Spark en tu equipo"
parte: 03
modulo: 02
nivel: intermedio
tipo: herramienta
esencial: pendiente
prerrequisitos: [03-02-04, 02-04-08]
volatilidad: volatil
revisado: 2026-12
---

# Spark en tu equipo

## Qué vas a aprender

- Cómo ejecutar Spark en tu equipo con Docker, igual en Windows, macOS y Linux, sin instalar Java.
- Qué haría falta para instalarlo sin Docker, y por qué el curso no lo hace.
- Cómo abrir la consola de PySpark, ejecutar un programa y leer la interfaz web de Spark.
- Cómo generar los registros de partidas de *El Bestiario* que usa el resto del módulo.

## La idea clave

Spark es un programa de Java con una biblioteca de Python, PySpark, que habla con él. Instalarlo a mano
pide Java, variables de entorno y, en Windows, piezas de Hadoop. Con Docker, todo eso va dentro de un
[contenedor](../../glosario.md#c): lo arrancas con una orden, ejecutas tus programas de Python dentro y
lo paras al terminar. El modo local de Spark usa todos los núcleos de tu procesador, y basta para
aprender y para los registros de este módulo.

## Explicación

Los datos de esta lección se comprobaron el 14 de diciembre de 2026 en la página de descargas de Spark
(`spark.apache.org/downloads.html`), en su documentación y en Docker Hub. Las versiones cambian cada
pocos meses: revísalas antes de empezar.

### Qué versión y qué imagen

La versión estable de Spark es la **4.3.0**. Pide Java 17, 21 o 25, y Python 3.11 o posterior para
PySpark. El curso usa la **imagen oficial de Docker** (`spark`), la que recomienda el propio proyecto,
con la etiqueta `4.3.0-scala2.13-java21-python3-ubuntu`.

Esa imagen tiene un problema: trae el Python de Ubuntu 22.04, la versión 3.10, y Spark 4.3 pide la
3.11. Por eso el curso no la usa tal cual, sino que la amplía con su propio
[Dockerfile](../../glosario.md#d), que instala Python 3.13 con uv y las bibliotecas que usan los
programas del módulo (NumPy, PyArrow, pandas y pytest). Todo está en la carpeta
[`codigo/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/):

| Fichero | Qué hace |
| --- | --- |
| `Dockerfile` | Parte de la imagen oficial y añade Python 3.13 y las bibliotecas |
| `spark-defaults.conf` | La configuración de Spark para un portátil: 1,5 GB de memoria para el *driver* y 8 particiones tras un *shuffle* (el valor por defecto, 200, está pensado para clústeres) |
| `compose.yaml` | El servicio `spark`, con el repositorio montado en `/curso`, y el clúster opcional |

Spark no entra en el proyecto de uv del curso: vive en su contenedor. Las pruebas de los programas de
Spark se saltan con `uv run pytest` y se ejecutan dentro del contenedor.

### Qué necesitas

| Recurso | Cuánto |
| --- | --- |
| Docker | Docker Desktop (Windows y macOS) o Docker Engine (Linux), como en la [Parte II](../../02-bases-tecnicas/04-docker-y-entornos-reproducibles/README.md) |
| Disco | 2,8 GB para la imagen, 350 MB para los registros de partidas y unos 200 MB para los resultados de las lecciones |
| Memoria | El contenedor tiene un límite de 3 GB. En reposo usa unos 340 MB; al convertir a Parquet los tres años de registros, hasta 2,8 GB |
| Tiempo | Unos dos minutos para construir la imagen la primera vez (descarga 810 MB) |

Con 8 GB de RAM caben el contenedor, el navegador y el editor. Si tu Docker Desktop tiene menos de 4 GB
asignados, súbelo en su configuración (*Settings*, *Resources*).

### Arrancar Spark

Desde la carpeta de la lección:

```bash
cd codigo/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo
docker compose up -d --build
```

La primera vez construye la imagen; las siguientes, arranca en segundos. El contenedor se queda
encendido sin hacer nada, esperando a que le pidas algo. Para pararlo, al terminar el módulo o cuando
no lo uses:

```bash
docker compose down
```

### La consola de PySpark

La forma más rápida de probar Spark es su consola interactiva, un Python con una sesión de Spark ya
creada en la variable `spark`:

```bash
docker compose exec spark pyspark
```

```text
Welcome to
      ____              __
     / __/__  ___ _____/ /__
    _\ \/ _ \/ _ `/ __/  '_/
   /__ / .__/\_,_/_/ /_/\_\   version 4.3.0
      /_/

Using Python version 3.13.7 (main, Sep 18 2025 19:47:49)
Spark context Web UI available at http://spark:4040
Spark context available as 'sc' (master = local[*], app id = local-1797247931820).
SparkSession available as 'spark'.
>>>
```

La dirección `http://spark:4040` es la de dentro del contenedor, que se llama `spark`; desde tu
navegador, la interfaz está en `http://localhost:4040`. Prueba una operación que no necesita datos, la
suma de los números del 0 al 999:

```python
>>> spark.range(1000).agg({"id": "sum"}).show()
```

```text
+-------+
|sum(id)|
+-------+
| 499500|
+-------+
```

Para salir, `exit()`.

### Un programa

Los programas del módulo se ejecutan dentro del contenedor con `docker compose exec spark python`,
con rutas desde la carpeta `codigo/` del repositorio, que dentro del contenedor es `/curso/codigo`. El
primero,
[`primera_sesion.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/primera_sesion.py),
crea la sesión, comprueba las versiones y cuenta los eventos de un día de partidas. Necesita los
registros: genéralos antes (sección siguiente).

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/primera_sesion.py
```

```text
Sesión creada en 7,2 s
Spark 4.3.0, Python 3.13.7
Maestro: local[*], 8 hilos
Suma de 0 a 999: 499500
Eventos del 2024-07-13:
+--------------+-----+
|   tipo_evento|count|
+--------------+-----+
|          NULL|   12|
|     encuentro|17097|
|   fin_partida| 3408|
|inicio_partida| 3410|
+--------------+-----+

Leído y contado en 2,8 s
```

`local[*]` es el modo local con un hilo por núcleo: este equipo tiene 8. Los siete segundos de la
sesión son el arranque de la máquina virtual de Java, que se paga una vez por programa. Y las 12 filas
sin tipo de evento no son un error de Spark: son líneas cortadas que el generador mete a propósito, y
que limpiarás en la lección siguiente.

Antes de las salidas, Spark escribe algunos avisos (`WARN`), como que no encuentra la biblioteca
nativa de Hadoop. Son normales y no afectan a los resultados.

### La interfaz web

Mientras una aplicación de Spark está en marcha, su interfaz web está en
[http://localhost:4040](http://localhost:4040). Para verla con calma, ejecuta el programa con
`--esperar`, que no cierra la sesión hasta que pulses Intro:

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/primera_sesion.py --esperar
```

Las pestañas que más usarás:

- ***Jobs*:** un trabajo por cada acción, con su duración y sus etapas. Haz clic en uno para ver su
  diagrama de etapas.
- ***Stages*:** cada etapa, con su número de tareas, cuánto leyó y cuánto mezcló (*Shuffle Read* y
  *Shuffle Write*). Dentro de una etapa, la tabla de tareas dice cuánto tardó cada una: si una tarda
  mucho más que las demás, hay un problema de reparto.
- ***Executors*:** los ejecutores y su memoria. En modo local hay uno solo, el *driver*, con 8 núcleos.
- ***SQL / DataFrame*:** el plan de cada consulta, dibujado como un grafo.

En la lección [Particiones, *shuffle* y rendimiento](08-particiones-shuffle-y-rendimiento.md) la usarás
para leer etapas y encontrar dónde se va el tiempo. Si el puerto 4040 está ocupado en tu equipo,
arranca con otro: `SPARK_UI_PORT=4041 docker compose up -d`. En Windows (PowerShell), define antes la
variable con `$env:SPARK_UI_PORT = "4041"` y arranca con `docker compose up -d`.

### Los registros de partidas

El resto del módulo trabaja con los registros de un juego en línea inventado: grupos de jugadores que
juegan partidas en las regiones de *El Bestiario* y se encuentran con sus criaturas. Los escribe el
generador
[`comun/partidas.py`](../../../codigo/comun/partidas.py),
un fichero de [JSON Lines](../../glosario.md#j) comprimido por día, con tres tipos de evento: inicio de
partida, encuentro y fin de partida. Los grupos son identificadores inventados (`G000123`): no hay
datos de ninguna persona real.

Genéralos desde la carpeta `codigo/`, con el proyecto de uv:

```bash
uv run python -m comun.partidas
```

```text
17.230.921 líneas en ../proyectos/el-bestiario/datos/registros
352 MB comprimidos, en 256 s
```

Son tres años, de 2024 a 2026, con 40.000 grupos. Con la misma semilla, el contenido es el mismo en
cualquier equipo. Si tienes poca memoria o poco tiempo, genera una décima parte con `--escala 0.1`.
También puedes generarlos dentro del contenedor, con `docker compose exec spark python -m comun.partidas`.

Los registros no se guardan en Git: pesan demasiado y se pueden volver a generar.

### Instalar Spark sin Docker

Se puede, y en algunos equipos de empresa es lo que hay. Lo que haría falta:

- **Java** 17, 21 o 25, con la variable `JAVA_HOME` apuntando a él.
- **PySpark**, con `pip install pyspark` o `uv add pyspark`: trae Spark entero dentro del paquete, de
  varios cientos de megabytes.
- **En Windows**, además, `winutils.exe` y la variable `HADOOP_HOME`: Spark usa piezas de Hadoop para
  escribir ficheros, y sin ellas falla al guardar resultados.

El curso no lo guía porque cada sistema da sus propios problemas, la versión de Python de PySpark puede
no ser compatible con la del proyecto del curso, y en Windows es frágil. Con Docker, el entorno es el
mismo para todos.

Hay una tercera forma, cada vez más común en empresas: **Spark Connect**. Spark corre en un servidor, y
tu Python se conecta a él con un cliente ligero (`pyspark-client`), sin Java en tu equipo. Es lo que
usan por debajo algunas plataformas gestionadas, que verás en
[Las plataformas de Big Data hoy](10-las-plataformas-de-big-data-hoy.md).

### El clúster opcional

El mismo `compose.yaml` tiene un perfil con un clúster pequeño: un *master* y dos *workers*, cada uno
con un núcleo y 1 GB para sus ejecutores. Es Spark en modo *standalone*, con su propio gestor del
clúster, todo en tu equipo:

```bash
docker compose --profile cluster up -d
```

La interfaz del *master* queda en [http://localhost:8090](http://localhost:8090) y muestra los dos
*workers*. Para que un programa use el clúster en lugar del modo local, se le indica el *master*, como
hace el programa de la lección 08 con `--master spark://spark-master:7077`. Con un mes de registros, el
clúster entero usó 1,8 GB de memoria. Al terminar:

```bash
docker compose --profile cluster down
```

## Ejemplos

### En el proyecto conductor

Con el contenedor encendido y los registros generados, tienes lo que necesita el resto del módulo:
las lecciones 06 a 09 ejecutan sus programas con `docker compose exec`, y la práctica de la lección 12
procesa los tres años de registros por este camino o en Databricks.

### En el mundo real

Un equipo de datos desarrolla sus trabajos de Spark en sus portátiles, cada uno con el mismo contenedor
y una muestra pequeña de los datos, y los ejecuta después en el clúster de la empresa o en una
plataforma gestionada, sin cambiar el código. El contenedor evita el clásico "en mi equipo funciona".

### Contraejemplo o caso límite

Una alumna con un portátil de 8 GB y muchas pestañas abiertas en el navegador arranca el clúster
opcional y la práctica a la vez. Docker Desktop, con 4 GB asignados, se queda sin memoria y para un
contenedor. La solución no es más hardware: es usar el modo local, que hace lo mismo con menos memoria,
o cerrar lo que no use.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa el contenedor para aprender Spark y para probar trabajos con datos que caben en tu equipo.
- Usa la interfaz web cada vez que algo tarde más de lo que esperabas.
- Usa el clúster opcional para ver varios ejecutores de verdad, una vez.

**Cuándo no:**

- No instales Spark a mano en Windows si puedes usar Docker.
- No uses el clúster opcional para ir más rápido: en un solo equipo, el modo local es más rápido.
- No dejes el contenedor encendido si no lo usas: ocupa memoria.

## Resumen

- La versión estable es Spark 4.3.0; el curso usa la imagen oficial con Python 3.13 añadido.
- `docker compose up -d --build` arranca Spark; `docker compose exec spark pyspark` abre la consola;
  `docker compose exec spark python ...` ejecuta un programa.
- La interfaz web, en `localhost:4040`, muestra trabajos, etapas, tareas y ejecutores.
- `uv run python -m comun.partidas` genera 17 millones de eventos en 352 MB, iguales en cualquier
  equipo.
- Sin Docker harían falta Java, PySpark y, en Windows, piezas de Hadoop.

## Siguiente lección

[DataFrames con PySpark](06-dataframes-con-pyspark.md)
