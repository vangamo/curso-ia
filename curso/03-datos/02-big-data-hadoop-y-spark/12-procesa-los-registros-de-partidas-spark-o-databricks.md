---
id: 03-02-12
titulo: "Procesa los registros de partidas: Spark o Databricks"
parte: 03
modulo: 02
nivel: intermedio
tipo: practica
esencial: pendiente
prerrequisitos: [03-02-05, 03-02-06, 03-02-08, 03-02-10, 03-02-11]
volatilidad: volatil
revisado: 2026-12
---

# Procesa los registros de partidas: Spark o Databricks

## Qué vas a aprender

- Cómo se organiza un trabajo de Spark real: leer, limpiar, guardar y calcular, en funciones que se
  prueban por separado.
- Cómo comprobar que un resultado es el esperado comparando totales con una referencia.
- Cómo se guardan los resultados para que otros los usen sin Spark, siempre con los mismos bytes.
- Cómo se ejecuta el mismo código en tu equipo o en una plataforma gestionada, Databricks, sin cambiarlo.

## La idea clave

El trabajo de esta práctica es el que hace cada noche un equipo de datos: leer los registros en bruto,
quitar lo que está mal, guardar una copia limpia y calcular las tablas que usan otros. Lo escribes una
vez, como funciones que reciben una sesión de Spark y rutas, y lo ejecutas donde haga falta: en el
contenedor de tu equipo o en Databricks. Si los totales coinciden con la referencia, tu resultado es
el mismo que el de cualquier otro alumno, en cualquier camino.

## Explicación

### Lo que construye

Las funciones están en
[`registros.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/registros.py):

| Función | Qué hace |
| --- | --- |
| `read_raw` | Lee los registros en bruto con su esquema; la columna `fecha` sale del nombre de cada carpeta |
| `clean` | Descarta las líneas cortadas y los eventos repetidos, y devuelve cuántos de cada |
| `write_events` | Guarda los eventos limpios en Parquet, una carpeta por mes |
| `daily_activity` | Una fila por fecha y región: partidas, grupos activos, encuentros, victorias, derrotas y huidas |
| `group_history` | Una fila por grupo y criatura: encuentros, victorias, derrotas, huidas y última fecha |
| `reference_totals` | Los totales que identifican el resultado, para compararlo con la referencia |

```mermaid
flowchart LR
    R["Registros en bruto<br/>JSON Lines, una carpeta por día"] --> L["clean<br/>sin cortadas ni repetidas"]
    L --> P["Eventos limpios<br/>Parquet, una carpeta por mes"]
    P --> A["actividad_diaria"]
    P --> H["historial_grupos"]
    A --> T["Parquet y CSV en<br/>proyectos/el-bestiario/datos/"]
    H --> T
    L -. totales .-> C{"¿Coincide con<br/>la referencia?"}
    A -. totales .-> C
    H -. totales .-> C
```

Las rutas son texto y no `Path`, porque en Databricks son rutas de un *volume*, como
`/Volumes/workspace/bestiario/archivos/registros`. Ninguna función usa nada propio del contenedor.

`clean` cuenta tres veces: todas las líneas, las que tienen tipo y hora, y los eventos distintos. Las
diferencias son las líneas cortadas y las repetidas:

```python
lines = raw.count()
valid = raw.dropna(subset=["evento_id", "tipo_evento", "ts"])
valid_count = valid.count()
events = valid.dropDuplicates(["evento_id"])
events_count = events.count()
```

Las dos tablas son agregaciones como las de las lecciones 06 y 07. El historial de cada grupo, por
ejemplo:

```python
events.where(F.col("tipo_evento") == "encuentro")
    .groupBy("grupo_id", "criatura_id")
    .agg(F.count("*").alias("encuentros"), *_result_counts(), F.max("fecha").alias("ultima_fecha"))
```

`_result_counts` suma una columna por resultado: cuántas veces acabó en victoria, en derrota y en
huida.

### Las tablas que se guardan

`actividad_diaria` y `historial_grupos` se guardan en `proyectos/el-bestiario/datos/`, junto al
catálogo, en Parquet y en CSV. El CSV del historial, con 718.404 filas, pesa unos 24 MB, demasiado
para Git: en el repositorio solo está su Parquet, de 3 MB. Las usarán el Módulo 3 y la Parte IV, que recomendará criaturas a cada
grupo según su historial. No se guardan los ficheros `part-*` que escribe Spark, sino las tablas
pasadas a pandas, ordenadas y escritas con PyArrow: así se pueden leer sin Spark, y ejecutar la
práctica de nuevo deja exactamente los mismos bytes. El
[`README.md` de los datos](../../../proyectos/el-bestiario/datos/README.md) describe sus columnas.

### La referencia

[`referencia.json`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/referencia.json)
guarda, para cada escala, los totales del resultado correcto: líneas, cortadas, repetidas y eventos,
partidas por región y por año, y las cinco criaturas más vistas. Se comparan totales, y no ficheros,
porque Spark y Databricks escriben ficheros distintos con los mismos datos.

### Los dos caminos

| | Camino A: Spark en tu equipo | Camino B: Databricks Free Edition |
| --- | --- | --- |
| Necesitas | Docker y el contenedor de la lección 05 | Una cuenta de Databricks y un navegador |
| Memoria | El contenedor llega a unos 2,8 GB | Ninguna en tu equipo |
| Disco | Unos 650 MB: registros y Parquet | Ninguno en tu equipo |
| Tiempo | Unos 9 minutos en un portátil de 4 núcleos, más los 5 de generar los registros | TIEMPO_B |
| Cuenta | Ninguna | Una cuenta personal, sin tarjeta |

Elige el A si no quieres crear una cuenta, y el B si tu equipo tiene poca memoria o no puedes usar
Docker. Puedes hacer los dos: el resultado debe ser el mismo.

### Las pruebas

[`test_registros.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/test_registros.py)
genera unos registros diminutos con el mismo generador, calcula lo mismo en Python sin Spark y
comprueba que las funciones dan lo mismo. Una de las pruebas escribe a mano un registro con una línea
cortada y otra repetida, para comprobar que `clean` cuenta bien cada caso.

## Ejemplos

### En el proyecto conductor

`historial_grupos` es la base del sistema de recomendación de la Parte IV: qué criaturas ha visto cada
grupo, cómo le fue y cuándo fue la última vez. `actividad_diaria` es la serie temporal que analizará la
Parte IV para ver tendencias, días de la semana y fiestas.

### En el mundo real

Un banco procesa cada noche los movimientos de sus tarjetas: lee los ficheros del día, descarta los
duplicados que mandan algunos terminales, guarda una copia limpia y calcula el resumen de cada cliente
que usan el equipo de fraude y la aplicación móvil. El mismo código se prueba en el portátil de cada
ingeniero con datos sintéticos y se ejecuta en la plataforma de la empresa con los reales.

### Contraejemplo o caso límite

Un equipo valida su trabajo nocturno comparando los ficheros de salida, byte a byte, con los de la
noche anterior en otro clúster. Cada noche "falla": Spark escribe ficheros con nombres y tamaños
distintos según cómo reparta el trabajo. Comparar totales, o tablas ordenadas, valida el resultado y
no la forma de escribirlo.

## Pruébalo

Tiempo estimado: unos 60 minutos por camino, la mayor parte esperando.

> **Si trabajas con tu propio mundo...**
> Con tu propio catálogo, el generador crea partidas con tus criaturas y tus regiones, y la referencia
> ya no vale. Ejecuta el camino A con `--escribir-referencia` para crear la tuya, y úsala después en
> el camino B.

### Camino A: Spark en tu equipo

**1. Prepara los datos.** Necesitas el contenedor de la lección 05 encendido y los registros de
partidas generados con la escala por defecto.

**2. Ejecuta las pruebas.** Desde la carpeta de la lección 05:

```bash
docker compose exec spark python -m pytest 03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks
```

Deben pasar las 8.

**3. Ejecuta la práctica:**

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/camino_a.py
```

```text
17.230.921 líneas: 8.406 cortadas, 17.125 repetidas, 17.205.390 eventos limpios
Eventos limpios en Parquet: /curso/proyectos/el-bestiario/datos/eventos (463 s)
actividad_diaria: actividad_diaria.parquet 0,1 MB, actividad_diaria.csv 0,4 MB
historial_grupos: historial_grupos.parquet 2,9 MB, historial_grupos.csv 24,4 MB
Hecho en 510 s
Coincide con la referencia.
```

En el equipo de referencia, un portátil con 4 núcleos y 8 hilos, tardó unos 8 minutos y medio; casi
todo, en limpiar y escribir el Parquet. Si generaste los registros con otra escala, indícala con
`--escala`, por ejemplo `--escala 0.1`.

**4. Comprueba que se repite.** Ejecuta `git status`: las tablas que acabas de escribir son idénticas
a las del repositorio, así que Git no ve cambios. `historial_grupos.csv` no aparece porque Git lo
ignora.

Mientras la práctica se ejecuta, abre la interfaz web en [http://localhost:4040](http://localhost:4040) y, en *Stages*, busca la etapa que más
escribe en el *shuffle* (*Shuffle Write*): ¿qué operación de `clean` es?

### Camino B: Databricks Free Edition

**1. Crea la cuenta.** En la página de Free Edition de la documentación de Databricks, regístrate con
un correo, una cuenta de Google o una de Microsoft. No pide tarjeta. Lee sus límites y condiciones en
[Las plataformas de Big Data hoy](10-las-plataformas-de-big-data-hoy.md): es solo para uso personal y
no comercial.

**2. Reúne los ficheros.** En una carpeta de tu equipo, junta el cuaderno
[`camino_b_databricks.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/camino_b_databricks.py), [`registros.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/registros.py) y
[`referencia.json`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/referencia.json); de `codigo/comun/`, `__init__.py`, `formato.py` y
`partidas.py`; y el catálogo, `proyectos/el-bestiario/datos/catalogo.parquet`. Los registros no se
suben: el cuaderno los genera en Databricks con el mismo generador.

**3. Importa el cuaderno.** En la barra lateral, abre *Workspace* y, en tu carpeta de usuario, elige
*Import* e importa `camino_b_databricks.py`. Se abre como un cuaderno con celdas de texto, de SQL y de
Python. Conéctalo al cómputo *serverless*, arriba a la derecha.

**4. Crea el esquema y el *volume*.** Ejecuta la primera celda de SQL. Crea, en el catálogo
`workspace`, el esquema `bestiario` y, dentro, el *volume* `archivos`: una carpeta gestionada por
Databricks donde guardar ficheros.

**5. Sube los ficheros.** En la barra lateral, abre *Catalog* y ve a `workspace`, `bestiario` y
`archivos`. Sube `catalogo.parquet` y `referencia.json`; crea la carpeta `codigo` y sube en ella
`registros.py`; crea dentro `codigo/comun` y sube los tres ficheros de `comun`. La celda siguiente del
cuaderno comprueba que están todos.

**6. Ejecuta el cuaderno.** Elige la escala en el desplegable *Escala*, arriba: 1 para los tres años, o 0.1
si la cuota diaria no te llega (si el cómputo se apaga a mitad, se ha agotado; repite al día siguiente
con 0.1). Ejecuta las celdas en orden: genera los registros en el *volume*, los limpia, guarda los
eventos en Parquet, calcula las dos tablas, las muestra y compara los totales con la referencia de esa
escala. La última celda de Python debe decir "Coincide con la referencia.".

**7. Borra todo.** Ejecuta la última celda, que borra el esquema con su *volume* y sus tablas, y
comprueba en *Catalog* que `bestiario` ya no está. Después, borra el cuaderno desde *Workspace*. Las
tablas de la práctica ya están en el repositorio: no necesitas descargar nada.

> **En tu empresa, esto es...**
> El trabajo nocturno de cualquier plataforma de datos: el mismo código, con sus pruebas, lee los
> datos del día, los limpia, los guarda y publica las tablas que usan los demás equipos. Se desarrolla
> en un portátil con datos pequeños y se despliega en Databricks, EMR o el servicio de tu nube.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Escribe el trabajo como funciones que reciben la sesión de Spark y las rutas.
- Pruébalo con datos diminutos que puedas calcular también sin Spark.
- Valida el resultado con totales, no con los ficheros de Spark.
- Guarda las tablas que usarán otros en un formato que se lea sin Spark.

**Cuándo no:**

- No escribas rutas fijas dentro de las funciones: no podrás ejecutarlas en otra plataforma.
- No guardes en caché los datos grandes por costumbre: en esta práctica, la caché de los tres años dejó
  a Spark sin memoria.
- No uses una cuenta gratuita para datos de tu empresa.

## Resumen

- El trabajo lee, limpia, guarda y calcula, con funciones que no dependen de dónde se ejecutan.
- La limpieza informa de cuántas líneas cortadas y repetidas descarta.
- `actividad_diaria` y `historial_grupos` se guardan en Parquet y en CSV, con los mismos bytes en cada
  ejecución, para el Módulo 3 y la Parte IV.
- La referencia permite comprobar el resultado en cualquier camino.
- El mismo código funciona en tu equipo y en Databricks.

## Siguiente lección

[Repaso: Big Data con Hadoop y Spark](13-repaso.md)
