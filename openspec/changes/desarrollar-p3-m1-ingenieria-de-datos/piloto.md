# Piloto de la Parte III, Módulo 1: medición y revisión

Este fichero recoge los datos del piloto ligero del Módulo 1 de la Parte III, "Ingeniería de datos"
(decisión 13 de `design.md`):

- los datos de producto comprobados;
- una ficha por lección;
- las fichas de la ilustración y de los esquemas de pantalla;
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
en el equipo de cada lector, que anota su sistema operativo y el camino que elige en las lecciones 11
y 15.

## Plantilla de ficha

Recuento de palabras sin _frontmatter_, sin bloques de código y sin las URL de los enlaces. Minutos
de lectura = palabras / 150. Para las lecciones con código, el recuento de palabras no incluye los
bloques de código, pero la ficha anota cuántos tiene.

- "Datos de producto comprobados" solo aplica a las lecciones de herramienta (07, 10, 11 y 13), que
  anotan también las fuentes de demanda de empleo y su fecha (decisión 3).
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

Las de la Parte II que aplican a este módulo y tres nuevas, al final. Una regla solo se activa con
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
| Un esquema de pantalla no aporta frente a la tabla, según los lectores o el autor          | Quitar ese esquema                                                       |
| Una lección de herramienta repite su lección de concepto o la de concepto nombra productos | Mover el contenido a la lección que le corresponde                       |
| Un lector no consigue ejecutar el código de una lección siguiendo solo el texto            | Revisar los pasos de esa lección                                         |
| Un lector no consigue terminar el camino de Airflow por memoria o por Docker               | Revisar los requisitos de la 15 y reforzar la recomendación del camino de Prefect |
| Un lector no entiende por qué el catálogo se guarda en `proyectos/` y la base de DuckDB no | Revisar la decisión 9 en la lección 14 y en el `README.md` de los datos   |
| Un lector responde "no" a la pregunta de elegir herramienta en una lección de herramientas | Revisar la sección "Cómo elegir" de esa lección y añadir un caso resuelto |

## Formulario del lector

```markdown
#### Lección 03-01-LL, Lector X

- **Sistema operativo:**
- **Tiempo de lectura (minutos):**
- **Tiempo de actividad (minutos, solo prácticas o "Pruébalo"):**
- **Dónde me perdí:**
- **Términos que no entendí:**
- **Qué me sobró o se me hizo largo:**
- **¿El código funcionó siguiendo solo el texto? Si no, en qué paso te atascaste (solo si hay código):**
- **Camino elegido y por qué (solo lecciones 11 y 15):**
- **¿Sabrías elegir una herramienta para tu caso con esta lección? (solo lecciones 07, 10, 11 y 13):**
- **La ilustración o el esquema, ¿me ayudó? (solo si lo hay):**
```

## Datos de producto

Comprobaciones de las tareas 1.1 a 1.11, del 13-12-2026, en un equipo con Windows 10, Python 3.15.2,
uv y Docker Desktop.

### Dependencias del proyecto del curso (tarea 1.1)

| Paquete | Versión | Dónde |
| --- | --- | --- |
| PyArrow | 26.0.1 | Dependencias del proyecto |
| DuckDB | 2.0.1 | Dependencias del proyecto |
| Prefect | 3.9.8 | Dependencias del proyecto |
| psycopg (con `binary`) | 3.3.10 | Dependencias del proyecto (lección 10) |
| clickhouse-connect | 1.14.0 | Dependencias del proyecto (lección 11, camino A) |
| dbt-core / dbt-duckdb | 1.12.8 / 1.11.1 | Grupo opcional `dbt` (lección 07) |
| google-cloud-bigquery | 3.40 o superior | Grupo opcional `bigquery` (lección 11, camino B) |

- **dbt en un grupo opcional.** dbt-duckdb y sus dependencias añadían unos 350 MB para una sola
  lección: dbt-core 1.12 trae un binario de 176 MB en Linux y 277 MB en Windows. Se usa con
  `uv run --group dbt dbt ...`, que lo instala la primera vez. Un `uv run` normal no lo desinstala.
- **Imagen del curso:** 1,02 GB antes; 1,92 GB con dbt; 1,59 GB con dbt fuera. El entorno virtual de
  la imagen ocupa 986 MB.
- **Pruebas:** `uv run pytest` pasa entero. Hay un marcador nuevo, `servicio`, para las pruebas que
  necesitan un contenedor en marcha. Como `real`, no se ejecuta por defecto.
- **DuckDB 2.0:** las relaciones (`connection.sql(...)`) ya no tienen `fetchone()`. Hay que usar
  `connection.execute(...).fetchone()` o `fetchall()`. Las lecciones 04 y 10 lo tienen en cuenta.

### Wikidata (tareas 1.2 a 1.4)

- **Identificadores elegidos a mano** en `fuentes.yaml`, de la lección 14: los 22 corresponden a la
  criatura de la tradición correcta. Rarezas:
  - el anzû se llama "Zu" en inglés e "Imdugud" en castellano;
  - el leshy se llama "Lisovik" en castellano;
  - el trol se encontró por el título de su artículo de Wikipedia (Q12581), porque la búsqueda da
    antes el trol de internet (Q11281);
  - el zmey es el elemento general del dragón eslavo (Q620939).
- **Límite de peticiones:** la búsqueda (`wbsearchentities`) respondió con HTTP 429 tras unas diez
  peticiones seguidas. La descarga de los 22 elementos se hace en una sola petición
  (`wbgetentities`).
- **Copia guardada:** `wikidata.json`, de 8,9 KB, con solo los campos que usa el *pipeline*. La
  respuesta completa ocupa 394 KB.
- **Informe de calidad real:** 0 errores y 9 avisos. 8 criaturas no tienen descripción en
  castellano, y el tsuchigumo tampoco tiene nombre en castellano. 9 criaturas no tienen
  `parte_de_wikidata`.
- **Fallo encontrado al implementar:** pandas 3 guarda los huecos de las columnas de texto como `NaN`,
  así que `valor is None` no los detecta y el informe salía con 0 avisos. Se corrigió con `pd.isna`.
  Es un buen ejemplo para la lección 08.
- **Columna renombrada:** `mitologia_wikidata` pasó a `parte_de_wikidata`, porque la propiedad P361
  ("es parte de") no siempre es la mitología. La Hidra, por ejemplo, es parte de "Heracles and
  Lernaean Hydra".
- **Catálogo:** `catalogo.parquet` ocupa 17,6 KB, `catalogo.csv` 5,1 KB y `catalogo.duckdb` 536 KB.
  Dos ejecuciones dan los mismos bytes. Ninguna ficha del canon cambia.

### dbt (tarea 1.5)

- Proyecto en `07-las-herramientas-de-etl-y-elt-hoy/bestiario/`. Tiene:
  - una fuente con `external_location` hacia el Parquet;
  - dos modelos, `stg_criaturas` y `resumen_por_region`;
  - 7 pruebas de datos.

  `dbt build`, ejecutado desde la carpeta del proyecto, da `PASS=9` en un segundo.
- dbt crea `.user.yml`, con un identificador anónimo, y **envía por defecto estadísticas de uso
  anónimas**. El proyecto las desactiva con `flags: send_anonymous_usage_stats: false`. `.user.yml`,
  `target/`, `logs/` y las bases de DuckDB están en el `.gitignore`.
- En dbt 1.12, `accepted_values` lleva sus valores dentro de `arguments:`.
- La prueba de pytest ejecuta `dbt build` en otro proceso: dentro del mismo proceso, dbt deja abierta
  su conexión a DuckDB y la prueba no puede abrir la base.

### PostgreSQL (tarea 1.6)

- Imagen `postgres:18.7-trixie`, de 676 MB. Ya existe la 19.0. Desde la 18, el volumen va en
  `/var/lib/postgresql`.
- Carga con `COPY`. Memoria: 24 MiB recién arrancado y 53 MiB con el catálogo. Los datos siguen tras
  `docker compose down` y `up`.
- **Trampa:** al leer un Parquet, pandas devuelve las listas como arrays de NumPy, no como listas.

### ClickHouse (tarea 1.7)

- Imagen `clickhouse/clickhouse-server:26.8.64.6` (la LTS 26.8), de 1,21 GB. Descargarla y
  arrancarla llevó 39 s. Las imágenes recientes no dejan entrar por red al usuario `default` sin
  contraseña, así que el `compose.yaml` crea uno.
- `insert_arrow` envía el Parquet tal cual, y ClickHouse convierte los tipos.
- **Redondeo:** `round()` sobre números de coma flotante redondea los empates al par. El nivel medio
  de las Islas Áureas (12,25) da 12,2 en ClickHouse y 12,3 en PostgreSQL y DuckDB. Con `Decimal`, da
  12,30.
- **Medida con 5.000.000 de avistamientos inventados** (semilla 42), en 45 s en total:

  | Motor | Carga | Consulta | En disco |
  | --- | --- | --- | --- |
  | PostgreSQL | 22,2 s | 0,937 s | 308 MB |
  | ClickHouse | 9,2 s | 0,059 s | 33 MB |

  La consulta es 16 veces más rápida en ClickHouse. La memoria después de la medida: ClickHouse
  222 MiB y PostgreSQL 351 MiB.

### BigQuery (tarea 1.8)

Pendiente: necesita una cuenta de Google que elija el autor.

### Instalación de orquestadores y de dlt (tarea 1.9)

En un proyecto aparte con Python 3.15. Las cuatro herramientas envían estadísticas anónimas por
defecto; las lecciones dicen cómo desactivarlas.

| Herramienta | Versión | Orden comprobada | Resultado |
| --- | --- | --- | --- |
| Dagster | 1.13.33 | `uv add dagster dagster-webserver`; `dagster asset materialize -f defs.py --select catalogo,resumen_por_region`; `dagster dev -f defs.py` | Materializa los dos *assets*. La interfaz responde en 12 s. En Windows, `--select '*'` falla porque la biblioteca de línea de órdenes expande el comodín. Telemetría: `telemetry: enabled: false` en `dagster.yaml` |
| dlt | 1.33.0 | `uv add "dlt[duckdb]"`; `pipeline.run(...)` a DuckDB | Carga el catálogo. **Trampa:** si el *pipeline* y el conjunto de datos se llaman igual, DuckDB 2.0 da "Ambiguous reference". Guarda su estado en `~/.dlt/pipelines/`. Telemetría: `RUNTIME__DLTHUB_TELEMETRY=false` |
| Prefect | 3.9.8 | `uv add prefect`; `prefect server start` | La interfaz responde en 16 s. Telemetría del servidor: `PREFECT_SERVER_ANALYTICS_ENABLED=false` |
| Airflow | 3.4.1 (la 3.4.0 ya no es la última) | `pip install "apache-airflow==3.4.1" --constraint ".../constraints-3.4.1/constraints-3.14.txt"`, en un contenedor `python:3.14-slim` | `airflow version` da 3.4.1, con 137 paquetes y 304 MB. Hay restricciones para Python 3.10 a 3.14, no para 3.15. En Windows, solo con Docker o WSL |

### Prefect y Airflow en la práctica 15 (tareas 1.10 y 1.11)

- **Prefect, en el equipo:** el servidor temporal tarda 26 s en arrancar la primera vez; el flujo
  completo, 52 s. El catálogo sale idéntico.
- **Prefect, en el contenedor del curso:** unos 40 s, y el contenedor usa 276 MiB. La primera
  ejecución, con los contenedores recién arrancados, dio `sqlite3.OperationalError: database is
  locked` al guardar la sesión de telemetría. No se reprodujo en cuatro intentos más, con la
  telemetría activada y desactivada.
- **Pruebas del flujo de Prefect:** 3, que pasan en 39 s:
  - da el mismo catálogo;
  - reintenta la extracción;
  - se detiene sin cargar si hay errores.
- **Airflow:**
  - Imagen `apache/airflow:slim-3.4.1-python3.14` con las bibliotecas del *pipeline*: 1,87 GB. Con
    la imagen completa, 3,76 GB. Se construye en 1 min 13 s y lleva pandas 3.1.2, la misma versión
    que el curso.
  - Responde a los 34 s y muestra el DAG en pausa.
  - Una ejecución termina en 25 s, con 4 tareas. El catálogo sale idéntico byte a byte.
  - Memoria: 1,47 GiB al arrancar y 1,88 GiB tras la ejecución.
  - En el equipo de prueba, el puerto 8080 estaba ocupado: se usó `AIRFLOW_PORT=8081`.

### Demanda de empleo (decisión 3)

Consultada el 13-12-2026. Fuentes:
- dev.to, "I labeled 270,000 job posts" (diciembre de 2026);
- huntr.co, "Data Engineer Skills";
- jobstrack.io;
- jobrise.io, sobre España.

Los recuentos varían mucho según la muestra, pero el orden se repite:
- SQL y Python, muy por delante;
- dbt, la herramienta de transformación más pedida;
- Airflow, el orquestador más pedido;
- en *warehouses*, Snowflake y Databricks, seguidos de BigQuery y Redshift.

## Fichas por lección

#### 01. Los datos de un sistema de IA

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.126 palabras, 7,5 min |
| Bloques de código | 1 (1 de mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Formatos de texto: CSV, JSON, YAML y TOML

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.267 palabras, 8,4 min |
| Bloques de código | 8 (1 de bash, 4 de text, 1 de yaml, 1 de toml, 1 de python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Formatos columnares: Parquet

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.336 palabras, 8,9 min |
| Bloques de código | 2 (1 de bash, 1 de text) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. SQL para consultar datos

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.139 palabras, 7,6 min |
| Bloques de código | 10 (1 de bash, 1 de python, 4 de sql, 4 de text) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Extraer datos de fuentes abiertas

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.370 palabras, 9,1 min |
| Bloques de código | 4 (1 de python, 1 de yaml, 1 de json, 1 de bash) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. ETL y ELT

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.209 palabras, 8,1 min |
| Bloques de código | 1 (1 de mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Las herramientas de ETL y ELT hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 2.066 palabras, 13,8 min |
| Bloques de código | 5 (3 de text, 1 de bash, 1 de sql) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Calidad del dato

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.228 palabras, 8,2 min |
| Bloques de código | 4 (2 de python, 2 de text) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Data lake, data warehouse y lakehouse

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.335 palabras, 8,9 min |
| Bloques de código | 1 (1 de mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Los data warehouses hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.969 palabras, 13,1 min |
| Bloques de código | 7 (1 de yaml, 4 de bash, 2 de text) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Un warehouse columnar: ClickHouse o BigQuery

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.972 palabras, 13,1 min |
| Bloques de código | 13 (7 de bash, 3 de sql, 2 de text, 1 de python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Pipelines y orquestación

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.388 palabras, 9,3 min |
| Bloques de código | 1 (1 de mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Los orquestadores de hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.409 palabras, 9,4 min |
| Bloques de código | 5 (4 de bash, 1 de python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Construye el pipeline del catálogo

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.473 palabras, 9,8 min |
| Bloques de código | 10 (1 de mermaid, 4 de python, 4 de bash, 1 de text) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Orquesta tu pipeline: Prefect o Airflow

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.869 palabras, 12,5 min |
| Bloques de código | 14 (3 de python, 9 de bash, 2 de text) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 01. Repaso: Ingeniería de datos

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.997 palabras, 13,3 min |
| Bloques de código | 2 (1 de sql, 1 de python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (fichas y Wikidata al catálogo) / mundo real (recomendaciones de una cadena de librerías) / contraejemplo (un CSV para un análisis de una sola vez) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV y Parte VI (usos de los datos): se nombran |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Ilustración o esquema | No aplica (diagrama Mermaid de las fuentes al almacén) |
| Términos nuevos del glosario | *Pipeline* de datos, CSV, base de datos, SQL (4) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

## Fichas de la ilustración y los esquemas

Las lecciones de herramientas (07, 10, 11 y 13) no tienen esquema de pantalla: sus pasos se siguen en
la terminal y las interfaces web se describen en texto.

### Lección 03-03: ilustración

- **Fichero:** `img/03-filas-y-columnas.excalidraw` e `img/03-filas-y-columnas.svg`
- **Pie:** sin pie; el texto alternativo y el párrafo anterior la explican.
- **Qué muestra:** la misma tabla de avistamientos guardada de dos formas, y qué lee una consulta que
  calcula el peligro medio por región en cada una.
- **Elementos:** arriba, una tabla pequeña de 4 filas y 5 columnas (fecha, criatura, región, peligro,
  testigos), en naranja (*El Bestiario*). Debajo, dos tiras de bloques que representan el fichero:
  - "Por filas": cuatro bloques seguidos, cada uno con los cinco valores de un avistamiento, todos en
    gris claro, con una flecha que los recorre todos.
  - "Por columnas": cinco bloques seguidos, uno por columna, con sus cuatro valores; los de "región" y
    "peligro" en violeta (concepto principal) y los demás en gris, con una flecha que solo pasa por los
    dos violetas.
  A la derecha de cada tira, una caja verde con lo que se lee: "Lee 20 valores" y "Lee 8 valores".
- **Etiquetas:** "Avistamientos", "Por filas (CSV)", "Por columnas (Parquet)", "Consulta: peligro
  medio por región", "Lee 20 valores", "Lee 8 valores", y los nombres de las cinco columnas.
- **Elemento destacado (violeta):** los bloques de las columnas región y peligro en la tira "Por
  columnas".
- **Texto alternativo:** el de la lección: "Dos ficheros con la misma tabla de avistamientos. Arriba,
  por filas: cada bloque es un avistamiento completo, con su fecha, criatura, región, peligro y
  testigos. Abajo, por columnas: un bloque con todas las fechas, otro con todas las regiones, otro con
  todos los peligros. Una consulta que calcula el peligro medio por región lee en el primero todos los
  bloques y en el segundo solo los de región y peligro, destacados."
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

Escrito el 14-12-2026, antes de los formularios del Lector A. Si la revisión final cambia algo de esta
lista, se actualiza aquí.

### Qué hay en el catálogo

- `proyectos/el-bestiario/datos/` tiene `catalogo.parquet` y `catalogo.csv` (en Git) y
  `catalogo.duckdb` (ignorado por Git; se regenera). El `README.md` de la carpeta describe las columnas.
- 22 filas, una por criatura del canon, y 22 columnas: las de la ficha (`id`, `nombre`, `region`,
  `origen`, `fuentes`, `tipo`, `tamano`, `habitat`, `comportamiento`, `rasgos`), los seis atributos de
  juego (`fuerza`, `agilidad`, `astucia`, `resistencia`, `magia`, `nivel_desafio`) y seis de Wikidata
  (`wikidata_id`, `nombre_es_wikidata`, `nombre_en_wikidata`, `descripcion_es_wikidata`,
  `parte_de_wikidata`, `articulo_wikipedia_es`).
- Lo genera `codigo/03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/pipeline.py`
  a partir de las fichas, `fuentes.yaml` y la copia `wikidata.json`, sin red. Es determinista: dos
  ejecuciones dejan los mismos bytes. 9 avisos de calidad conocidos (descripciones o nombres en
  castellano que faltan en Wikidata).

### Qué falta para el Módulo 2

- Los registros de partidas: el Módulo 2 los genera, con volumen suficiente para Spark. Puede reutilizar
  el generador de avistamientos de la lección 03 (`generate_sightings`, con semilla) como modelo, y
  leer el catálogo para elegir criaturas y regiones.
- Databricks Free Edition se dejó para el Módulo 2 (decisión de alcance).
- El Módulo 2 debe decidir si Spark entra en el proyecto de `codigo/` o va en un contenedor propio,
  como Airflow aquí: PySpark necesita Java.

### Dependencias y contenedores añadidos

- En el proyecto de `codigo/`: `pyarrow`, `duckdb`, `prefect`, `psycopg[binary]` y `clickhouse-connect`.
- Grupos opcionales: `dbt` (`dbt-duckdb`, unos 350 MB, con un ejecutable de 277 MB en Windows) y
  `bigquery` (`google-cloud-bigquery`).
- Marcador de pytest `servicio`, excluido por defecto; `03-datos` añadido a `testpaths`.
- Contenedores, cada uno con su `compose.yaml` en la carpeta de su lección: `postgres:18.7-trixie`
  (lección 10), `clickhouse/clickhouse-server:26.8.64.6` (lección 11) y `bestiario-airflow:local`,
  construido sobre `apache/airflow:slim-3.4.1-python3.14` (lección 15). Ninguno entra en el
  `compose.yaml` del curso.

### Lo pendiente de este módulo

- Tarea 1.8 y lección 11, camino B: la prueba del *sandbox* de BigQuery la hace el autor. Con su salida,
  se añade a la lección el resultado real (incluido el redondeo de las Islas Áureas) y se marcan 1.8 y
  4.3.
- La ilustración de la lección 03 (`img/03-filas-y-columnas.svg`), del autor.
- El punto de control (6.4), los formularios del Lector A (7.1) y la aplicación de las reglas de
  decisión (7.2).
- La revisión de precios y licencias de las tablas de herramientas (07, 10, 11 y 13) en la fecha de
  `revisado`, porque son lecciones `volatil`.
- La pregunta de la licencia del canon, si los datos del catálogo se publican fuera del repositorio.

### Fuera de alcance, para los módulos siguientes

- Spark, Hadoop y el procesamiento distribuido: Módulo 2.
- *Streaming* y Kafka: Módulo 3. Las lecciones 06 y 07 solo los nombran.
- El almacenamiento en la nube y sus servicios gestionados: Módulo 4. La única cuenta del módulo es la
  del *sandbox* de BigQuery, opcional.
- Los catálogos de metadatos, el linaje formal, los contratos de datos y la retención: Módulo 5.
- Las licencias y la protección de datos: Módulo 6. Las lecciones 05 y 07 explican lo justo y lo
  enlazan.
- MLOps, *feature stores* y CI/CD de los *pipelines*: Parte VII, Módulo 1.
