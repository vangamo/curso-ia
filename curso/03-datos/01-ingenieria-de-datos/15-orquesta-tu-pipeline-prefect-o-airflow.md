---
id: 03-01-15
titulo: "Orquesta tu pipeline: Prefect o Airflow"
parte: 03
modulo: 01
nivel: intermedio
tipo: practica
esencial: pendiente
prerrequisitos: [03-01-12, 03-01-13, 03-01-14]
volatilidad: volatil
revisado: 2026-12
---

# Orquesta tu pipeline: Prefect o Airflow

## Qué vas a aprender

- Cómo convertir los pasos del *pipeline* del catálogo en tareas de un orquestador, sin reescribirlos.
- Cómo se ejecuta, se reintenta y se sigue una ejecución en Prefect o en Airflow, según el camino que
  elijas.
- Qué necesita cada orquestador en tu equipo y cómo programarías la ejecución diaria.

## La idea clave

El *pipeline* de la práctica anterior ya tiene sus pasos separados en funciones. Orquestarlo es
envolver cada función en una **tarea**, decir el orden y añadir lo que el programa no tenía:
reintentos, un registro de cada ejecución y una interfaz donde verlo. Eliges el camino: **Prefect**,
ligero, en tu equipo y sin Docker; o **Airflow**, el más pedido en las empresas, en su propio
contenedor. Los dos importan las mismas funciones y terminan igual: con el catálogo regenerado y una
ejecución correcta en el orquestador.

## Explicación

### Elige tu camino

| | Camino A: Prefect | Camino B: Airflow |
| --- | --- | --- |
| Dónde se ejecuta | En tu equipo, con `uv run`, o en el contenedor del curso | En un contenedor propio, con Docker |
| Qué necesitas | Nada nuevo: Prefect ya está en el proyecto del curso | Docker y unos 2 GB de disco para la imagen |
| Memoria | Menos de 300 MiB mientras se ejecuta | Entre 1,5 y 1,9 GiB, todo el tiempo que esté encendido |
| Primera ejecución | Unos 20 segundos | Unos 2 minutos para construir la imagen y medio minuto para arrancar |
| Dónde ves la ejecución | En la terminal y, si quieres, en la interfaz web de Prefect | En la interfaz web de Airflow o con su línea de órdenes |
| Versión probada | Prefect 3.9.8 | Airflow 3.4.1 |

**Si no usas Docker, o tu equipo tiene 8 GB de RAM y poca libre, elige el camino A.** Elige el B si
quieres practicar con el orquestador que más piden las ofertas de empleo. Los dos son igual de válidos
para el repaso del módulo.

### Cómo importan el código de la práctica 14

Ninguno de los dos caminos copia el *pipeline*. El código de la práctica 14 está en otra carpeta, así
que cada uno la añade a la ruta en la que Python busca módulos, y después lo importa:

```python
# El código de la lección 14 está en otra carpeta: la añadimos a la ruta de importación
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "14-construye-el-pipeline-del-catalogo"))
import pipeline  # noqa: E402  (se importa después de cambiar la ruta, a propósito)
```

`Path(__file__).resolve().parents[1]` es la carpeta del módulo, la que contiene las de las dos
lecciones. Así, si corriges un paso en la práctica 14, los dos orquestadores usan la versión corregida.
En un proyecto real, el *pipeline* sería un paquete instalable, y esta línea sobraría.

### Camino A: Prefect

El flujo está en
[`prefect_flow.py`](../../../codigo/03-datos/01-ingenieria-de-datos/15-orquesta-tu-pipeline-prefect-o-airflow/prefect_flow.py).
Cada paso es una función decorada con `@task`, que solo llama a la función de la práctica 14, y el
flujo, decorado con `@flow`, las llama en orden:

```python
@task(retries=2, retry_delay_seconds=2)
def extract() -> tuple:
    """Lee las fichas, el fichero de fuentes y la copia de Wikidata."""
    return pipeline.extract()


@flow(name="catalogo-bestiario", log_prints=True)
def catalog_flow(output_dir: Path = pipeline.OUTPUT_DIR, update: bool = False) -> int:
    """El pipeline completo. Cada paso recibe lo que devuelve el anterior, como en la lección 14."""
    if update:
        update_wikidata()
    table = transform(extract())
    report = validate(table)
    load(table, output_dir)
    print(f"{len(table)} criaturas, {len(report.warnings)} avisos de calidad")
    return len(table)
```

En Prefect no hay un DAG aparte: el orden y las dependencias salen del propio código, de qué función
recibe el resultado de cuál. Las tareas se pasan los datos en memoria, como en la práctica 14.
`retries=2` hace que, si la extracción falla, Prefect la repita dos veces, esperando 2 segundos; la
actualización de Wikidata, que usa la red, tiene tres reintentos con 10 segundos. La validación, en
cambio, no se reintenta: si encuentra errores, la tarea falla y el flujo se detiene antes de cargar.
`log_prints=True` guarda en el registro de Prefect lo que imprimen las tareas.

### Camino B: Airflow

Airflow no está en el proyecto del curso: tiene sus propias restricciones de versiones, no admite aún
Python 3.15 y en Windows solo funciona con Docker. Por eso la carpeta `airflow/` de la lección tiene
todo lo necesario para ejecutarlo en un contenedor propio:

- un `Dockerfile` que parte de la imagen oficial `apache/airflow:slim-3.4.1-python3.14`, la versión
  reducida, de 1,9 GB frente a los 3,8 GB de la completa, y le añade las bibliotecas del *pipeline*;
- un `compose.yaml` que arranca Airflow en modo `standalone`: todas sus piezas en un solo contenedor,
  con una base de datos SQLite. Sirve para aprender en tu equipo; en una empresa, cada pieza va por
  separado. Monta el repositorio entero, para que Airflow vea el DAG, el código de la práctica 14, el
  canon y la carpeta del catálogo;
- el DAG, en `airflow/dags/catalogo_dag.py`.

El DAG se escribe con los decoradores `@dag` y `@task` de Airflow, muy parecidos a los de Prefect:

```python
@dag(
    dag_id="catalogo_bestiario",
    # Sin programación: se ejecuta cuando lo pides. Para que se ejecutara cada día a las 3:00,
    # pondrías schedule="0 3 * * *"
    schedule=None,
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["bestiario"],
)
def catalogo_bestiario():
    ...
    staging = transform(extract())
    # La carga depende de la validación, aunque no use su resultado: se indica con >>
    validate(staging) >> load(staging)
```

Hay una diferencia importante con Prefect: **en Airflow, cada tarea se ejecuta en un proceso
distinto**, y lo que se pasan las tareas se guarda en su base de datos. Por eso no se pueden pasar una
tabla de pandas. La transformación escribe la tabla en un Parquet intermedio, dentro del contenedor, y
las tareas siguientes reciben solo su ruta. Es la forma habitual de trabajar con Airflow: las tareas se
pasan referencias a datos, no los datos. `catchup=False` evita que, al activar el DAG, Airflow intente
recuperar todas las ejecuciones programadas desde `start_date`; con `catchup=True` harías justo eso, un
relleno de fechas pasadas como el de la lección 12.

## Ejemplos

### En el proyecto conductor

Los dos caminos ejecutan los mismos cuatro pasos sobre las mismas fichas y escriben el mismo catálogo,
byte a byte. Lo que cambia es todo lo que rodea al *pipeline*: quién lo lanza, qué pasa si falla y dónde
queda el registro.

### En el mundo real

En una empresa, el DAG de Airflow viviría en un repositorio de Git, se desplegaría en un Airflow
compartido por todo el equipo de datos y tendría `schedule="0 3 * * *"` y avisos por correo. Prefect se
usaría de forma parecida, con su servidor o con Prefect Cloud, y *workers* que ejecutan los flujos.

### Contraejemplo o caso límite

Un equipo copia el código del *pipeline* dentro del DAG de Airflow "para tenerlo todo junto". Meses
después, alguien corrige un error en el *pipeline* original, pero el DAG sigue ejecutando la copia
antigua. La orquestación tiene que llamar al código del *pipeline*, no duplicarlo.

## Pruébalo

Tiempo estimado: unos 30 minutos con Prefect y unos 45 con Airflow, contando la descarga de la imagen.

> **Si trabajas con tu propio mundo...**
> Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión.

### Camino A: Prefect

**1. Ejecuta el flujo.** Desde `codigo/`:

```bash
uv run python 03-datos/01-ingenieria-de-datos/15-orquesta-tu-pipeline-prefect-o-airflow/prefect_flow.py
```

Como no hay ningún servidor de Prefect en marcha, arranca uno temporal, ejecuta el flujo y lo para. Tardó
22 segundos, la mitad en arrancar el servidor. La salida, resumida:

```text
INFO | prefect - Starting temporary server on http://127.0.0.1:8617
INFO | Flow run 'dangerous-guppy' - Beginning flow run 'dangerous-guppy' for flow 'catalogo-bestiario'
INFO | Task run 'extract-fa9' - Finished in state Completed()
INFO | Task run 'transform-df1' - Finished in state Completed()
INFO | Task run 'validate-5d3' - aviso: anzu: Wikidata no tiene su descripción en castellano
...
INFO | Task run 'validate-5d3' - Finished in state Completed()
INFO | Task run 'load-947' - Catálogo escrito: catalogo.parquet, catalogo.csv, catalogo.duckdb
INFO | Flow run 'dangerous-guppy' - 22 criaturas, 9 avisos de calidad
INFO | Flow run 'dangerous-guppy' - Finished in state Completed()
```

Cada ejecución recibe un nombre inventado, como `dangerous-guppy`; el tuyo será otro. `git status` no
debe mostrar cambios en el catálogo.

**2. Mira la ejecución en la interfaz.** En una terminal, desde `codigo/`, arranca el servidor de
Prefect y déjalo abierto:

```bash
uv run prefect server start
```

En otra terminal, ejecuta el flujo diciéndole dónde está el servidor. En macOS y Linux:

```bash
PREFECT_API_URL=http://127.0.0.1:4200/api uv run python 03-datos/01-ingenieria-de-datos/15-orquesta-tu-pipeline-prefect-o-airflow/prefect_flow.py
```

En Windows (PowerShell), define antes la variable con `$env:PREFECT_API_URL = "http://127.0.0.1:4200/api"`.
La salida incluye una línea `View at http://127.0.0.1:4200/runs/flow-run/...`: ábrela y verás las cuatro
tareas, su duración y sus mensajes. Para parar el servidor, pulsa Ctrl+C en su terminal.

**3. Comprueba las pruebas.** `test_prefect_flow.py` ejecuta el flujo con un servidor de prueba y
comprueba tres cosas: que da el mismo catálogo que la práctica 14, que la extracción se reintenta si
falla y que el flujo se detiene sin cargar si hay errores. Tardan unos 40 segundos:

```bash
uv run pytest 03-datos/01-ingenieria-de-datos/15-orquesta-tu-pipeline-prefect-o-airflow
```

**4. Opcional: en el contenedor del curso.** Si usas el entorno del Módulo 4 de la Parte II, el mismo
flujo funciona dentro del contenedor, desde `codigo/`:

```bash
docker compose exec curso uv run python 03-datos/01-ingenieria-de-datos/15-orquesta-tu-pipeline-prefect-o-airflow/prefect_flow.py
```

### Camino B: Airflow

**1. Construye y arranca Airflow.** Desde la carpeta `airflow/` de la lección:

```bash
docker compose up -d --build
```

La primera vez descarga la imagen de Airflow y le instala las bibliotecas del *pipeline*: unos dos
minutos. Si el puerto 8080 está ocupado, elige otro con la variable `AIRFLOW_PORT`, por ejemplo
`AIRFLOW_PORT=8081 docker compose up -d --build`. En Linux, pon además en `AIRFLOW_UID` tu identificador
de usuario (`id -u`), para que Airflow pueda escribir el catálogo en tu copia del repositorio.

**2. Espera a que responda.** Tardó unos 30 segundos. Abre `http://localhost:8080` en el navegador: el
`compose.yaml` desactiva la pantalla de acceso, porque el puerto solo se publica en tu equipo. Verás el
DAG `catalogo_bestiario`, en pausa: los DAG nuevos empiezan siempre pausados.

**3. Actívalo y ejecútalo.** En la interfaz, activa el interruptor del DAG y pulsa el botón de
ejecutarlo. También puedes hacerlo desde la terminal, con la línea de órdenes de Airflow que hay dentro
del contenedor:

```bash
docker compose exec airflow airflow dags unpause catalogo_bestiario
docker compose exec airflow airflow dags trigger catalogo_bestiario
```

**4. Sigue la ejecución.** En la interfaz, abre la ejecución: verás el grafo con las cuatro tareas
ponerse en verde una a una y, en cada una, su registro. El de `validate` muestra los 9 avisos, y el de
`load`, los ficheros escritos. Desde la terminal:

```bash
docker compose exec airflow airflow tasks states-for-dag-run catalogo_bestiario <run_id>
```

donde `<run_id>` es el identificador que mostró `trigger`, como `manual__2026-12-14T07:00:10.733254+00:00`.
En la prueba, las cuatro tareas terminaron en unos 20 segundos:

```text
task_id    state
extract    success
transform  success
validate   success
load       success
```

**5. Mira la memoria y para Airflow.** Con `docker stats` verás que el contenedor usa entre 1,5 y 1,9 GiB:
un servidor web, un planificador, un procesador de DAG y varios procesos de ejecución, siempre
encendidos. Cuando termines, desde la carpeta `airflow/`:

```bash
docker compose down
```

### Para los dos caminos: la programación

Ninguno de los dos caminos deja el *pipeline* programado, para no tener un proceso encendido en tu
equipo sin que lo sepas. En Airflow bastaría con cambiar `schedule=None` por `schedule="0 3 * * *"`. En
Prefect, se crea un despliegue del flujo con su programación, y un *worker* lo ejecuta a su hora. Los
dos usan las expresiones cron de la lección 12.

> **En tu empresa, esto es...**
> El orquestador que ejecuta cada noche los *pipelines* del equipo de datos: carga las ventas, actualiza
> el catálogo y recalcula los informes, con reintentos si un sistema no responde y un aviso al equipo si
> algo falla. Por la mañana, cualquiera puede ver en su interfaz qué se ejecutó, cuánto tardó y por qué
> falló lo que falló.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Elige Prefect para orquestar código de Python en tu equipo o con poca infraestructura.
- Elige Airflow cuando tu empresa ya lo usa o quieres practicar con el estándar del sector.
- En los dos, envuelve las funciones del *pipeline* en tareas; no copies su código.

**Cuándo no:**

- No arranques Airflow en un equipo de 8 GB con poca memoria libre: usa Prefect.
- En Airflow, no pases tablas grandes entre tareas: pasa rutas a ficheros.
- No dejes un orquestador programado en tu portátil si no lo necesitas.

## Resumen

- Orquestar el *pipeline* es envolver cada función en una tarea, sin reescribirla, e importar el código
  de la práctica 14.
- En Prefect, el orden sale del código y las tareas se pasan datos en memoria; funciona sin Docker y
  con menos de 300 MiB.
- En Airflow, cada tarea es un proceso aparte, así que se pasan rutas a un Parquet intermedio; funciona
  con Docker y usa casi 2 GiB.
- Los dos tienen reintentos, registro e interfaz web, y dejan el catálogo idéntico al de la práctica 14.
- La programación diaria es una expresión cron, como `0 3 * * *`.

## Siguiente lección

[Repaso](16-repaso.md)
