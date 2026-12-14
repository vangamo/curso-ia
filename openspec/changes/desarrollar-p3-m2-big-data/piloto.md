# Piloto de la Parte III, Módulo 2: medición y revisión

Este fichero recoge los datos del piloto ligero del Módulo 2 de la Parte III, "Big Data con Hadoop y
Spark" (decisión 14 de `design.md`):

- los datos de producto comprobados;
- una ficha por lección;
- la ficha de la ilustración;
- los formularios de los lectores;
- el punto de control del autor;
- la revisión final;
- la sección "Para el siguiente change".

No hay revisión temprana: el módulo se redacta completo, pasa su punto de control con el autor y se
revisa al final con los formularios.

## Cómo se usa

1. Al terminar de redactar una lección, copia la [plantilla de ficha](#plantilla-de-ficha) en
   [Fichas por lección](#fichas-por-lección) y rellena todo salvo los campos de los lectores.
2. Si la lección tiene una ilustración o un esquema de pantalla, copia su
   [plantilla](#plantilla-de-ficha-de-la-ilustración-o-del-esquema) en
   [Fichas de la ilustración y los esquemas](#fichas-de-la-ilustración-y-los-esquemas). El autor la
   dibuja.
3. Al terminar el módulo, anota lo que decida el autor en el [punto de control](#punto-de-control).
4. Cuando un lector termine una lección, copia el [formulario](#formulario-del-lector) en
   [Formularios recibidos](#formularios-recibidos). Las tareas de entrega y recogida están en
   `manual-tasks.md`, en la raíz del repositorio.
5. En la revisión final, pasa a cada ficha la media de los tiempos y las dificultades, aplica las
   [reglas de decisión](#reglas-de-decisión) y anota lo decidido.

## Lectores

Los lectores se identifican con una letra y su perfil, **nunca con su nombre**.

| Lector   | Perfil                                                          | Qué lee        |
| -------- | --------------------------------------------------------------- | -------------- |
| Autor    | Técnico                                                         | Todo el módulo |
| Lector A | Técnico júnior: poca experiencia con IA, agentes y programación | Todo el módulo |

El Lector E no lee este módulo: la Parte III supone que el alumno ya programa. Las prácticas se hacen
en el equipo de cada lector, que anota su sistema operativo, su memoria y el camino que elige en la
lección 12.

## Plantilla de ficha

Recuento de palabras sin _frontmatter_, sin bloques de código y sin las URL de los enlaces. Minutos
de lectura = palabras / 150. Para las lecciones con código, el recuento de palabras no incluye los
bloques de código, pero la ficha anota cuántos tiene.

- "Datos de producto comprobados" solo aplica a las lecciones de herramienta (05 y 10) y a las que
  citan versiones, precios o medidas (11 y 12). Las de herramienta anotan también las fuentes de
  demanda de empleo y su fecha.
- "Código y pruebas" solo aplica a las lecciones con código en `codigo/`.

```markdown
#### LL. Título de la lección

| Métrica                               | Valor                                                       |
| ------------------------------------- | ----------------------------------------------------------- |
| Palabras y minutos de lectura         |                                                             |
| Bloques de código                     |                                                             |
| Minutos de actividad (solo prácticas) |                                                             |
| ¿Un solo concepto?                    | Sí / No: segunda idea que apareció                          |
| Secciones forzadas                    | Ninguna / cuáles                                            |
| Ejemplos que cupieron                 | Proyecto conductor / mundo real / contraejemplo             |
| Dudas de metadatos                    | Ninguna / campo y motivo                                    |
| Fugas de volatilidad                  | Ninguna / nombres o cifras que caducan                      |
| ¿Pedía movimiento o interacción?      | No / Sí: por qué                                            |
| Solapes con otros módulos             | Ninguno / módulo y cómo se resuelve                         |
| Datos de producto comprobados         | No aplica / fecha y fuentes                                 |
| Código y pruebas                      | No aplica / ruta, número de pruebas y si pasan              |
| Ilustración o esquema                 | No aplica / fichero y minutos de dibujo (autor)             |
| Términos nuevos del glosario          |                                                             |
| Rondas de revisión con el autor       |                                                             |
| Tiempo medido por los lectores        | Lectura: media / Actividad: media                           |
| Dificultades de los lectores          |                                                             |
```

## Plantilla de ficha de la ilustración o del esquema

Claude la prepara al redactar la lección. El autor dibuja con ella, siguiendo la guía de estilo, y
anota el tiempo. Los esquemas de pantalla llevan además el producto y la fecha de referencia.

```markdown
### Lección MM-LL: ilustración / esquema de pantalla

- **Fichero:** `img/LL-slug.excalidraw` e `img/LL-slug.svg`
- **Producto y fecha de referencia (solo esquemas):** _Producto_, mes de año
- **Pie:**
- **Qué muestra:**
- **Elementos:** formas, de arriba abajo o de izquierda a derecha, con su color
- **Etiquetas:** textos exactos
- **Elemento destacado (violeta):**
- **Texto alternativo:**
- **Coincide con el texto de la lección:** Sí / No: qué difiere
- **Tiempo de dibujo (autor):**
```

## Reglas de decisión

Las del Módulo 1 que aplican a este módulo y tres nuevas, al final. Una regla solo se activa con
señales que se repiten o son claras, porque la muestra de lectores es pequeña.

| Señal                                                                                      | Decisión en la revisión                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| Más de 2.250 palabras o dos ideas principales                                              | Dividir la lección                                                       |
| Menos de 750 palabras                                                                      | Fusionar la lección o revisar el mínimo de 5 minutos                     |
| Sección forzada en la mitad o más de las lecciones de un tipo                              | Hacerla opcional para ese tipo en la plantilla                           |
| Fuga de volatilidad                                                                        | Mover el contenido a la lección de herramienta                           |
| La misma duda de metadatos repetida                                                        | Aclarar la regla en la guía de estilo                                    |
| Un término aparece como "no entendido" en dos o más lecciones                              | Explicarlo antes o en otro lugar del módulo                              |
| El tiempo medido por los lectores difiere claramente de la estimación                      | Corregir la velocidad de lectura de referencia                           |
| Una lección de herramienta repite su lección de concepto o la de concepto nombra productos | Mover el contenido a la lección que le corresponde                       |
| Un lector no consigue ejecutar el código de una lección siguiendo solo el texto            | Revisar los pasos de esa lección                                         |
| Un lector responde "no" a la pregunta de elegir plataforma en la 05 o la 10                | Revisar la sección "Cómo elegir" de la 10 y añadir un caso resuelto      |
| Un lector no consigue ejecutar Spark en Docker por memoria                                 | Bajar la escala por defecto o la memoria del *driver*, y reforzar la recomendación del camino B |
| Un lector agota la cuota de Databricks en la práctica                                      | Bajar la escala del camino B y decirlo en la lección                     |
| Un lector no sabe decir cuándo no usaría Spark                                             | Revisar la 11 y añadir un caso resuelto                                  |

## Formulario del lector

```markdown
#### Lección 03-02-LL, Lector X

- **Sistema operativo:**
- **Memoria de tu equipo y si el contenedor de Spark funcionó:**
- **Tiempo de lectura (minutos):**
- **Tiempo de actividad (minutos, solo prácticas o "Pruébalo"):**
- **Dónde me perdí:**
- **Términos que no entendí:**
- **Qué me sobró o se me hizo largo:**
- **¿El código funcionó siguiendo solo el texto? Si no, en qué paso te atascaste (solo si hay código):**
- **Camino elegido en la 12, y por qué (solo lección 12):**
- **¿Sabrías elegir una plataforma para tu caso con esta lección? (solo lecciones 05 y 10):**
- **La ilustración, ¿me ayudó? (solo lección 04):**
```

## Datos de producto

Comprobaciones de las tareas 1.1 a 1.10, del 14-12-2026, en el equipo de referencia: un portátil con
un Intel Core i7-10510U (4 núcleos y 8 hilos), 16 GB de RAM y Windows 10, con Python 3.15.2, uv y
Docker Desktop (WSL 2, 8 CPU y 7,7 GB para Docker).

### Spark y la imagen (tarea 1.1)

- **Versión:** spark.apache.org/downloads da como estable la 4.3.0 (también 4.2.1, 4.1.4, 4.0.5 y
  3.5.10). La documentación de la 4.3.0 pide Java 17, 21 o 25, y Python 3.11 o posterior.
- **Imagen:** la oficial de Docker Hub, `spark:4.3.0-scala2.13-java21-python3-ubuntu` (810 MB
  comprimida, 2,2 GB en disco). Trae Ubuntu 22.04 con Python 3.10.12, que Spark 4.3 ya no admite.
- **Decisión:** la imagen del curso, `bestiario-spark:local`, añade Python 3.13.7 con uv en
  `/opt/venv`, con `PYSPARK_PYTHON` y `PYTHONPATH` apuntando a él y a PySpark. Ocupa 2,78 GB y se
  construye en unos 2 minutos.
- **pandas:** PySpark 4.3 avisa de que aún no admite del todo pandas 3, así que la imagen fija
  `pandas>=2.2,<3` (2.3.3).
- **Consola:** `pyspark` arranca con "version 4.3.0" y "Using Python version 3.13.7". Con la entrada
  redirigida no carga `PYTHONSTARTUP`, así que la variable `spark` no existe: en la lección, la consola
  se usa en interactivo. La salida de la lección se capturó con `python -i .../pyspark/shell.py`.
- **Memoria:** en reposo, con una sesión abierta, 341 MiB. El banner dice `http://spark:4040`, el
  nombre del contenedor; la lección explica que desde el navegador es `localhost:4040`.

### El generador de registros de partidas (tareas 1.2 y 1.3)

- `codigo/comun/partidas.py`, con 8 pruebas que pasan en uv y en el contenedor.
- **Escala 1:** 40.000 grupos, 17.230.921 líneas, 1.096 ficheros, 352 MB comprimidos, en 256 s en uv.
  Julio de 2024: 9,5 MB comprimidos, 115 MB sin comprimir y 103 MB en una tabla de pandas.
- **Resultados a escala 0,1 en 2024-2025:** 40 % de victorias, 51 % de derrotas, 9 % de huidas. El
  sábado tiene unas 2,1 veces las partidas del lunes.
- **Reproducible:** el contenido es idéntico entre Windows y el contenedor; los `.gz` difieren en
  bytes por la versión de zlib (zlib-ng en Windows).
- **Memoria del contenedor:** 2,71 GiB con el *driver* a 2 GB y 2,30 GiB con 1.536 MB, en el mismo
  tiempo. Se fijó `spark.driver.memory` en 1.536 MB y el límite del contenedor en 3 GB. Al convertir a
  Parquet los tres años, el pico fue de 2,75 GiB.

### El clúster opcional (tarea 1.4)

- Perfil `cluster`: un *master* y dos *workers*, de un núcleo y 1 GB cada uno.
- Con un mes de registros, en plena ejecución: *master* 205 MiB, *workers* 515 y 509 MiB, *driver*
  557 MiB; 1,8 GiB en total. Cabe en un portátil de 8 GB.
- En el clúster, cada ejecutor escribe en el disco de su contenedor: el experimento de los ficheros
  pequeños de la lección 08 solo se hace en modo local.

### El corpus (tarea 1.5)

- 9 obras de 7 tradiciones, 5,4 MB, 918.114 palabras y 49.420 distintas. Castellano solo en la
  tradición grecorromana (Segalá) y en la del norte peninsular (Llano).
- Gutendex no respondió; las fechas de autores y traductores salen del catálogo oficial
  `pg_catalog.csv.gz` del Proyecto Gutenberg. El espejo `gutenberg.pglaf.org` responde y
  `aleph.gutenberg.org` no.
- Llano no está en Gutenberg ni en Wikisource: se usa el OCR de Internet Archive, con errores, sin el
  prólogo de Menéndez Pidal, que murió en 1968. De *Kwaidan* se excluyen la nota del digitalizador y la
  introducción sin firmar.
- Descargar de nuevo deja los 10 ficheros idénticos (SHA-256).

### MapReduce (tarea 1.6)

- Sin otra carga en el equipo: 9 tareas de mapeo, 4 reductores y 4 procesos; mapeo 1,4 s, mezcla y
  reducción 0,9 s. Entrada 5,2 MB, intermedio 7,4 MB, salida 0,6 MB.
- `hash()` de Python cambia entre procesos, así que se reparte con `crc32`. Se usa `spawn` en todos los
  sistemas: `fork` con hilos avisaba en Linux.
- Spark da exactamente el mismo recuento, con el patrón de palabra compartido en `comun/corpus.py`; una
  prueba lo comprueba con el corpus entero.

### Los programas de PySpark (tarea 1.7)

- **05:** sesión en 7,2 s; `local[*]` con 8 hilos.
- **04, comprobado con la API REST de la interfaz web:** leer los JSON con esquema lista las 1.096
  carpetas en un trabajo propio de 1.096 tareas, que tardó 42 s sobre la carpeta compartida con
  Windows. `show()` lanza dos trabajos: la primera etapa, con 8 tareas que leen 9,5 MB, y, tras la
  ejecución adaptativa, la segunda con una sola tarea.
- **06, julio de 2024:** 467.990 líneas, 467.321 eventos limpios. Limpiar y escribir el Parquet, 17,7 s,
  un fichero de 8,4 MB. Funciones de Spark 0,5 s frente a la UDF 3,4 s.
- **Partición del Parquet:** por día, los tres años escribieron 1.096 carpetas con ficheros de unos
  240 KB; escribir tardó 1.046 s y el programa entero 65 min 43 s, casi todo en confirmar y renombrar
  ficheros en la carpeta compartida con Windows. Por mes, 36 ficheros: limpiar y escribir 225,7 s y el
  programa entero 5 min 28 s. Se cambió a una carpeta por mes en todo el módulo.
- **06, tres años:** con la caché de los eventos limpios, Spark se quedó sin memoria
  (`UNABLE_TO_ACQUIRE_MEMORY`). El programa escribe primero el Parquet y después lo lee, sin caché.
  Funciones de Spark 2,3 s frente a la UDF 12,0 s.
- **07:** `sameSemantics` da `True`. El plan muestra `PartitionFilters` sobre `mes` y lee 4 columnas.
- **08, local:** el Parquet de julio, un fichero de 8 MB, se lee en 3 particiones. Difusión 2,7 s en
  frío y 0,1 s; *SortMergeJoin* 2,0 s y 0,1 s. Caché 3,9 s para llenarla y 0,2 s para usarla. Sesgo:
  71 % de las filas en una partición, 5 vacías. Ficheros pequeños: 1.984 de 13 KB en 3,7 s frente a uno
  de 8.218 KB en 0,3 s.
- **08, en el clúster:** paralelismo 2, 2 particiones; difusión 8,7 s en frío.
- **09:** programa entero 33 s; recuento en 6,6 s. Las palabras más frecuentes de la *Edda* son de las
  notas del traductor. Nueve criaturas sin mención.

### La medida de la lección 11 (tarea 1.8)

La misma consulta, la actividad diaria por región, sobre los tres años (17,2 millones de líneas). Las
cuatro ejecuciones dan la misma huella: 7.672 filas y SHA-256 `c5aa03a63f849131`.

| Motor | Formato | Tiempo | Memoria máxima |
| --- | --- | --- | --- |
| DuckDB 2.0.1, límite de 2 GB | JSON Lines | 35,5 s | 1.628 MB |
| DuckDB 2.0.1, límite de 2 GB | Parquet | 26,4 s | 2.019 MB |
| DuckDB 2.0.1, sin límite | JSON Lines | 35,0 s | 2.880 MB |
| DuckDB 2.0.1, sin límite | Parquet | 16,3 s | 4.743 MB |
| Spark 4.3.0, `local[*]` | JSON Lines | 80,9 s, más 12,9 s de arranque | Java 2.027 MB y Python 131 MB |
| Spark 4.3.0, `local[*]` | Parquet | 47,4 s, más 9,7 s de arranque | Java 2.093 MB y Python 132 MB |

- DuckDB en el proyecto de uv, en Windows; Spark en el contenedor, con los datos en la carpeta
  compartida con Windows.
- Sin límite, DuckDB llegó a 4,7 GB, demasiado para un portátil de 8 GB. El programa usa por defecto
  `--memoria 2GB`, comparable al *driver* de Spark.
- `test_medida.py`: la prueba de DuckDB pasa en uv; la de Spark, en el contenedor.

### La práctica 12, camino A (tarea 1.9)

- **Tres años, escala 1:** 17.230.921 líneas, 8.406 cortadas, 17.125 repetidas y 17.205.390 eventos
  limpios. Limpiar y escribir el Parquet, 437 s.
- La primera ejecución falló por memoria (`AGGREGATE_OUT_OF_MEMORY`) al calcular la actividad diaria:
  `camino_a.py` guardaba en caché los eventos leídos del Parquet. Sin la caché, funciona.
- **Dos ejecuciones normales**, después de la que escribió la referencia (511 s): 510 s y 435 s (8 min 49 s y 7 min 32 s con el arranque). Las dos dicen "Coincide con la referencia." y los
  cuatro ficheros de tablas tienen el mismo SHA-256 en las dos. El catálogo no cambia.
- **Tablas:** `actividad_diaria`, 7.672 filas, 0,1 MB en Parquet y 0,4 MB en CSV; `historial_grupos`,
  718.404 filas, 2,9 MB en Parquet con zstd y 24,4 MB en CSV, que Git ignora (decisión del autor).
- **Pruebas:** 8, pasan en el contenedor.
- **Escala 0,1:** 1.763.177 líneas, 873 cortadas, 1.737 repetidas y 1.760.567 eventos limpios; el
  camino A, con `--escala 0.1`, en 83 s. Su referencia está en `referencia.json` junto a la de escala 1,
  para el camino B si la cuota diaria no llega. Los datos de esa ejecución se escribieron en `/tmp` del
  contenedor y se borraron.

### Dependencias del proyecto de uv (tarea 1.11)

- `uv lock` no cambia `uv.lock`: el módulo no añade dependencias al proyecto de uv, y PySpark no está en
  él (solo en la imagen de Spark).
- `uv run pytest` desde `codigo/`: 160 pasan, 8 se saltan (las de Spark, sin PySpark), 1 fallo esperado
  (`xfail`), en 82 s.
- En el contenedor, las pruebas del módulo y las de `comun/` que usa: 46 pasan y 1 se salta (la de
  DuckDB de la lección 11, que no está en la imagen), en 64 s. `comun/test_llm.py` no se ejecuta en el
  contenedor: la imagen no tiene las bibliotecas de los LLM. El `README.md` de `codigo/` da el comando.

### Databricks Free Edition (tarea 1.10)

- **Documentación oficial**, consultada el 14-12-2026 (páginas "Free Edition" y "Free Edition
  limitations" de docs.databricks.com, actualizadas el 15 y el 16-11-2026):
  - alta con un correo (con un código), con Google o con Microsoft; ninguna de las dos páginas habla de
    tarjeta;
  - solo cómputo *serverless*; un almacén de SQL de tamaño 2X-Small; 5 tareas de trabajos a la vez;
    3 aplicaciones; una cuota diaria sin cifra publicada: si se supera, el cómputo se apaga el resto
    del día sin perder datos;
  - no admite R ni Scala;
  - uso no comercial; sin soporte ni acuerdo de servicio; Databricks puede borrar las cuentas que pasan
    mucho tiempo sin usarse;
  - no documenta cómo cerrar la cuenta.
- **El camino completo lo prueba el autor**, con los pasos que preparó Claude. PENDIENTE_B

### Demanda de empleo (criterio de elección)

Consultado el 14-12-2026. Son análisis de ofertas con metodologías distintas, así que los porcentajes
no se comparan entre sí:

- 6.877 ofertas de ingeniería de datos (dev.to, 2026): Spark 33 %, Snowflake 31 %, Databricks 29 %.
- Axial Search, EE. UU.: Snowflake 32 %, Databricks 31 %, Spark 28,5 %.
- 365 Data Science, 1.000 ofertas de ingeniería de datos (2026).

Conclusión: Spark es el motor de código abierto más pedido y funciona en un portátil de 8 GB;
Databricks es la plataforma gestionada de Spark más pedida, y su Free Edition no pide tarjeta.

### Plataformas de la lección 10

Consultado el 14-12-2026 en las páginas oficiales:

- **Licencias** (PyPI y GitHub): PySpark 4.3.0, Apache 2.0; Dask 2026.11.0, BSD de 3 cláusulas; Ray
  2.61.0, Apache 2.0; Polars 2.2.0, MIT; Trino 484 (16-10-2026), Presto, Hive y Flink, Apache 2.0.
  Flink 2.3.0 se publicó el 25-06-2026.
- **Precios:** Databricks, por DBU y por segundo, desde 0,15 $ por DBU en trabajos de datos. EMR, por
  segundo: las máquinas de EC2 más un recargo, o EMR Serverless a 0,052624 $ por vCPU y hora. Google
  llama ahora a Dataproc "Managed Service for Apache Spark", con una versión *serverless* por DCU.
  Athena, 5 $ por TB leído con su motor basado en Trino. Coiled, plan gratuito sin tarjeta con 25 $ de
  uso al mes, y 0,05 $ por hora de CPU más la nube propia. Anyscale, 100 $ de crédito. Starburst
  Galaxy, gratis hasta tres clústeres y prueba de 30 días con 500 $.

## Fichas por lección

#### 01. El problema del Big Data

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.317 palabras, 8,8 min |
| Bloques de código | 1 (1 de mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (un millón de jugadores) / mundo real (sensores de tráfico) / contraejemplo (Hadoop para 5 GB) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 3 (velocidad) y Módulo 1 (variedad): se nombran |
| Datos de producto comprobados | No aplica (cifras de los registros medidas el 14-12-2026) |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid del escalado vertical y horizontal) |
| Términos nuevos del glosario | Big Data, escalado vertical, escalado horizontal, clúster, nodo (5) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 02. Procesamiento distribuido

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.518 palabras, 10,1 min |
| Bloques de código | 1 (1 de mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | Quizá: el *shuffle* se entendería mejor animado; el diagrama lo cubre |
| Solapes con otros módulos | Parte II, Módulo 5, lección 09 (colas y *workers*): se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid del *shuffle* entre nodos) |
| Términos nuevos del glosario | Procesamiento distribuido, partición, *shuffle* (3) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 03. Hadoop: HDFS, MapReduce y por qué existió

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.548 palabras, 10,3 min |
| Bloques de código | 5 (1 de mermaid, 2 de Python, 1 de bash y 1 de salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna: la historia de Hadoop es estable |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `03-hadoop-hdfs-mapreduce-y-por-que-existio/`: 6 pruebas, pasan en uv y en el contenedor |
| Ilustración o esquema | No aplica (diagrama Mermaid de las tres fases) |
| Términos nuevos del glosario | Hadoop, HDFS, MapReduce, YARN (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 04. La arquitectura de Spark

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.601 palabras, 10,7 min |
| Bloques de código | 1 (Python, en la consola) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (tiempos de reparto) / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No: la ilustración y la interfaz web de la 05 lo cubren |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica. El ejemplo se comprobó con la API REST: corregidos el número de particiones (8, no 31), el trabajo de listar carpetas (42 s) y los dos trabajos de `show()` |
| Código y pruebas | No aplica |
| Ilustración o esquema | `img/04-arquitectura-de-spark.svg` (autor) |
| Términos nuevos del glosario | *Driver*, ejecutor, transformación (Spark), acción (Spark), evaluación perezosa, Spark (6) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 05. Spark en tu equipo

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.799 palabras, 12,0 min |
| Bloques de código | 13 (8 de bash, 4 de salida y 1 de Python) |
| Minutos de actividad (solo prácticas) | Unos 15 min, más los 5 de generar los registros |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo (Docker sin memoria) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Esperadas: versiones de Spark, de Java y de la imagen (lección `volatil`) |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte II, Módulo 4 (Docker): se enlaza |
| Datos de producto comprobados | 14-12-2026: spark.apache.org, su documentación y Docker Hub |
| Código y pruebas | `05-spark-en-tu-equipo/`: `Dockerfile`, `compose.yaml`, `spark-defaults.conf` y `primera_sesion.py`, con 2 pruebas que pasan en el contenedor |
| Ilustración o esquema | No: la interfaz web se describe en texto |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 06. DataFrames con PySpark

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.360 palabras, 9,1 min |
| Bloques de código | 11 (6 de Python, 4 de salida y 1 de bash) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte II (pandas) y Módulo 1 (Parquet y calidad del dato): se enlazan |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `06-dataframes-con-pyspark/`: 5 pruebas, pasan en el contenedor |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | *DataFrame* (1) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 07. Spark SQL

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.058 palabras, 7,1 min |
| Bloques de código | 11 (5 de salida, 3 de Python, 2 de SQL y 1 de bash) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo (inyección de SQL) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 1, lección 04 (SQL): se enlaza sin repetirla |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `07-spark-sql/`: pruebas que pasan en el contenedor |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 08. Particiones, *shuffle* y rendimiento

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.663 palabras, 11,1 min |
| Bloques de código | 10 (7 de salida, 2 de bash y 1 de mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí, aunque toca seis técnicas |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (sesgo por un cliente) / contraejemplo (caché en todo) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `08-particiones-shuffle-y-rendimiento/`: 3 pruebas, pasan en el contenedor; probado también en el clúster |
| Ilustración o esquema | No aplica (diagrama Mermaid de un *shuffle* entre dos etapas) |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 09. Procesa un corpus de texto con Spark

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.447 palabras, 9,6 min |
| Bloques de código | 9 (4 de Python, 3 de salida y 2 de bash) |
| Minutos de actividad (solo prácticas) | Unos 45 min |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (partes de siniestro) / contraejemplo (una marca llamada Apolo) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV, Módulo 8 (procesamiento del lenguaje natural): se enlaza |
| Datos de producto comprobados | No aplica (corpus de la tarea 1.5) |
| Código y pruebas | `09-procesa-un-corpus-de-texto-con-spark/`: 6 pruebas, pasan en el contenedor, una con el corpus entero |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Corpus, palabra vacía (2) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 10. Las plataformas de Big Data hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.920 palabras, 12,8 min |
| Bloques de código | 0 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna. La "prueba en local" de la decisión 4 se queda en enlaces a la 05 y la 11: un motor más no cabía en el límite de palabras |
| Ejemplos que cupieron | Proyecto conductor / mundo real (telefonía) / contraejemplo (plataforma para pocos GB) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Esperadas: versiones, precios y planes gratuitos (lección `volatil`) |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 1, lecciones 07 y 10; Módulo 4 (la nube): se enlazan o se nombran |
| Datos de producto comprobados | 14-12-2026: ver "Plataformas de la lección 10", "Databricks Free Edition" y "Demanda de empleo" |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 11. Cuándo no usar Spark

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.357 palabras, 9,0 min |
| Bloques de código | 5 (2 de bash, 2 de salida y 1 de SQL) |
| Minutos de actividad (solo prácticas) | No aplica; repetir la medida lleva unos 10 min |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (informes a DuckDB) / contraejemplo (quedarse en Databricks) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Las cifras de la medida son de un equipo y una fecha: la lección lo dice |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 1, lección 04 (DuckDB): se enlaza |
| Datos de producto comprobados | 14-12-2026: la medida de la tarea 1.8 |
| Código y pruebas | `11-cuando-no-usar-spark/`: 2 pruebas; la de DuckDB pasa en uv y la de Spark en el contenedor |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 12. Procesa los registros de partidas: Spark o Databricks

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.704 palabras, 11,4 min |
| Bloques de código | 6 (2 de bash, 1 de mermaid, 1 de Python y 2 de salida o texto) |
| Minutos de actividad (solo prácticas) | Unos 60 min por camino; el camino A, 9 min de proceso más 5 de generar los registros |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (tarjetas de un banco) / contraejemplo (comparar ficheros byte a byte) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Esperadas en el camino B: menús y límites de Databricks Free Edition (lección `volatil`) |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV (series temporales y recomendación): se nombran |
| Datos de producto comprobados | 14-12-2026: el camino A; el camino B, pendiente de la prueba del autor |
| Código y pruebas | `12-procesa-los-registros-de-partidas-spark-o-databricks/`: 8 pruebas, pasan en el contenedor; dos ejecuciones dan tablas idénticas |
| Ilustración o esquema | No aplica (diagrama Mermaid del flujo); quizá un esquema del camino B tras la prueba |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

El tiempo del camino B en la tabla de requisitos (`TIEMPO_B`) se rellena con la prueba del autor.

#### 13. Repaso: Big Data con Hadoop y Spark

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.698 palabras, 11,3 min |
| Bloques de código | 4 (2 de Python y 2 de SQL) |
| Minutos de actividad (solo prácticas) | Unos 30 min las preguntas y 45 min el reto |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | No aplica (repaso) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica. La consulta de DuckDB del reto se ejecutó: los alias `victorias` y `encuentros` chocaban con columnas de la tabla, y se corrigió |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

## Fichas de la ilustración y los esquemas

No hay esquemas de pantalla: la interfaz web de Spark (05) se describe en texto, y los pasos de
Databricks (12) se escriben con los nombres de menú que anote el autor en su prueba. Si el autor ve
que el texto no basta, se añade un esquema de la 12.

### Lección 02-04: ilustración

- **Fichero:** `img/04-arquitectura-de-spark.excalidraw` e `img/04-arquitectura-de-spark.svg`
- **Pie:** sin pie; el texto alternativo y el párrafo anterior la explican.
- **Qué muestra:** las piezas de una aplicación de Spark y quién habla con quién.
- **Elementos:** de izquierda a derecha:
  - el *driver*, una caja violeta (concepto principal) con dos cajas dentro: "Tu programa (Python)" y
    "El plan";
  - en el centro, el gestor del clúster, una caja gris;
  - a la derecha, dos nodos, cajas grises grandes: el primero con dos ejecutores y el segundo con uno.
    Cada ejecutor, una caja verde con dos ranuras de núcleo y dos particiones naranjas (*El Bestiario*)
    con la etiqueta "Registros de partidas".
  - Flechas: del *driver* al gestor ("pide ejecutores"); del gestor a los nodos ("los arranca"); del
    *driver* a cada ejecutor ("tareas") y de cada ejecutor al *driver* ("resultados").
- **Etiquetas:** "Driver", "Tu programa (Python)", "El plan", "Gestor del clúster", "Nodo 1", "Nodo
  2", "Ejecutor", "Núcleo", "Partición", "Registros de partidas", "pide ejecutores", "los arranca",
  "tareas", "resultados".
- **Elemento destacado (violeta):** el *driver*.
- **Texto alternativo:** el de la lección: "Una aplicación de Spark. A la izquierda, el driver, con el
  programa en Python y el plan. En el centro, el gestor del clúster. A la derecha, tres ejecutores en
  dos nodos, cada uno con dos núcleos y dos particiones de los registros de partidas en memoria.
  Flechas: el driver pide ejecutores al gestor, el gestor los arranca en los nodos, y el driver manda
  las tareas directamente a los ejecutores, que le devuelven los resultados."
- **Coincide con el texto de la lección:** Sí
- **Tiempo de dibujo (autor):**

## Punto de control

Lo que decide el autor al terminar el módulo (tarea 6.4).

Pendiente.

## Formularios recibidos

Pendiente.

## Revisión final

Pendiente de los formularios de los lectores.

## Para el siguiente change

Escrito el 14-12-2026, antes de los formularios del Lector A y de la prueba del camino B. Si la
revisión final cambia algo de esta lista, se actualiza aquí.

### El generador de partidas, para el Módulo 3

- `codigo/comun/partidas.py` no depende de Spark: usa NumPy y pandas, y funciona en el proyecto de uv,
  en el contenedor de Spark y en Databricks.
- `GameSimulator(load_creatures(), seed, scale, start, end).iter_days()` devuelve, día a día, las
  líneas JSON de los eventos, ya ordenadas por hora. Un día sale igual se pida el rango que se pida.
  El Módulo 3 puede enviarlas a Kafka en lugar de escribirlas, al ritmo que quiera.
- Los eventos tienen el esquema `EVENT_SCHEMA` del mismo módulo: `inicio_partida`, `encuentro` y
  `fin_partida`, con `evento_id`, `ts`, `partida_id`, `grupo_id`, `region` y, según el tipo, la
  criatura, el resultado, las rondas y el daño. `add_log_errors` añade líneas cortadas (0,05 %) y
  repetidas (0,1 %): el Módulo 3 puede usarlas para practicar la entrega repetida de mensajes.
- No hay eventos de combate ronda a ronda: el encuentro es un solo evento con su resultado y el daño
  total. Si el Módulo 3 los necesita, se añaden al simulador sin cambiar los existentes, para no romper
  la referencia de la práctica 12.

### Qué hay en `proyectos/el-bestiario/`

- `datos/`: el catálogo (Módulo 1); `actividad_diaria.parquet` y `.csv` (7.672 filas) e
  `historial_grupos.parquet` (718.404 filas, 3 MB, zstd), en Git. Ignorados por Git:
  `historial_grupos.csv` (24 MB), `registros/` (352 MB) y `eventos/` (unos 300 MB, una carpeta por
  mes). El `README.md` de la carpeta describe las columnas.
- `corpus/`: 9 obras de dominio público de las 7 tradiciones, 5,4 MB, con `indice.csv` y un
  `README.md` con la fuente, el traductor y la licencia de cada una. Lo usará la Parte IV
  (procesamiento del lenguaje natural y *embeddings*).

### Contenedores y dependencias añadidos

- `bestiario-spark:local`, construido sobre la imagen oficial `spark:4.3.0-scala2.13-java21-python3-ubuntu`
  con Python 3.13.7 y pandas 2.3, en `codigo/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/`.
  Su `compose.yaml` tiene el servicio `spark` (límite de 3 GB) y el perfil `cluster` (un *master* y dos
  *workers*). No entra en el `compose.yaml` del curso.
- El proyecto de uv no añade dependencias: PySpark solo está en la imagen. Las pruebas de Spark se
  saltan con `uv run pytest` y se ejecutan en el contenedor. El `conftest.py` de `codigo/` tiene una
  sesión de Spark para las pruebas.
- Código común nuevo: `comun/partidas.py`, `comun/eventos_spark.py`, `comun/corpus.py` y
  `comun/formato.py` (números en castellano).

### Lo pendiente de este módulo

- La prueba del camino B en Databricks Free Edition, que hace el autor con los pasos preparados. Con su
  resultado se completan la lección 12, su ficha y la tarea 1.10.
- La ilustración de la lección 04, del autor.
- El punto de control (6.4), los formularios del Lector A (7.1) y la aplicación de las reglas de
  decisión (7.2).
- La revisión de versiones, precios y planes de las lecciones `volatil` (05, 10 y 12) en la fecha de
  `revisado`.
- La memoria: con tres años de registros, Spark trabaja cerca del límite del contenedor (2,75 GiB de
  3). Si un lector se queda sin memoria, la regla de decisión baja la escala o la memoria del *driver*.

### Fuera de alcance, para los módulos siguientes

- El *streaming*, incluido Spark Structured Streaming: Módulo 3.
- El almacenamiento de objetos, las cuentas de la nube y los Spark gestionados de pago: Módulo 4.
- Los formatos de tabla abiertos (Delta Lake, Iceberg) más allá de nombrarlos.
- El gobierno de los registros y del corpus (catálogo, linaje, retención): Módulo 5.
- Las licencias en general y la protección de datos: Módulo 6. Los jugadores son sintéticos.
- MLlib y el aprendizaje automático distribuido: Parte IV. La operación de trabajos de Spark en
  producción: Parte VII, Módulo 1.
- Instalar Hadoop, YARN o Kubernetes, y las API de Spark en Scala, Java o R.
