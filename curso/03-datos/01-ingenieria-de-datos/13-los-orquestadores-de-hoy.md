---
id: 03-01-13
titulo: "Los orquestadores de hoy"
parte: 03
modulo: 01
nivel: intermedio
tipo: herramienta
esencial: pendiente
prerrequisitos: [03-01-07, 03-01-12]
volatilidad: volatil
revisado: 2026-12
---

# Los orquestadores de hoy

## Qué vas a aprender

- Qué tipos de orquestador hay y cómo se describe un *pipeline* en cada uno.
- Cuáles se usan hoy, de código abierto y gestionados, con su licencia y su forma de pago.
- Cómo instalar y arrancar Airflow, Prefect y Dagster, y cuál elegir para tu caso.

## La idea clave

Casi todos los orquestadores de datos actuales son de código abierto, se programan en Python y tienen
una versión gestionada de pago. **Airflow** es el más pedido en las ofertas de empleo y el más pesado;
**Prefect** convierte funciones de Python en tareas casi sin cambiarlas; **Dagster** organiza el
*pipeline* alrededor de los datos que produce. En la práctica 15 orquestarás tu *pipeline* con Airflow o
con Prefect; aquí ves cómo se instalan los tres y cómo elegir.

## Explicación

Los datos de esta lección se comprobaron en diciembre de 2026 en las páginas oficiales de cada
producto, y las órdenes de instalación, en un portátil con Windows. Las versiones y los planes cambian a
menudo: antes de decidir, revisa la fuente.

### Tres formas de describir un *pipeline*

| Tipo | Cómo se describe | Ejemplos |
| --- | --- | --- |
| Centrado en tareas | Defines tareas y sus dependencias; el DAG es explícito | Airflow, Prefect |
| Centrado en datos | Defines los datos que se producen (*assets*) y de qué otros datos dependen; el orquestador deduce las tareas | Dagster |
| Declarativo | Describes el flujo en un fichero YAML, sin programar | Kestra, y muchos servicios de las nubes |

En los tres casos se ve el resultado en una interfaz web, con el DAG, el historial de ejecuciones y los
mensajes de cada tarea.

### Los productos

Todos los orquestadores de código abierto de la tabla tienen licencia **Apache 2.0**, de código abierto
de verdad, y siguen el modelo *open core* que viste en
[Las herramientas de ETL y ELT hoy](07-las-herramientas-de-etl-y-elt-hoy.md): la empresa que los
mantiene vende la versión gestionada.

**De código abierto:**

| Orquestador | Tipo | Versión probada | Cómo se instala | Cómo se usa |
| --- | --- | --- | --- | --- |
| Apache Airflow | Tareas | 3.4.1 | Con `pip` y un fichero de restricciones de versiones, o con su imagen oficial de Docker. En Windows, solo con Docker o WSL | DAG en ficheros de Python, con decoradores `@dag` y `@task`; interfaz web |
| Prefect | Tareas | 3.9.8 | `uv add prefect` | Decoradores `@flow` y `@task` sobre tus funciones; servidor e interfaz opcionales |
| Dagster | Datos | 1.13.33 | `uv add dagster dagster-webserver` | Funciones decoradas con `@asset`; interfaz web con el grafo de datos |
| Kestra | Declarativo | No probado | Imagen de Docker | Flujos en YAML, editables desde su interfaz web |

**Gestionados:**

| Servicio | Qué es | Cómo se paga | Prueba gratuita |
| --- | --- | --- | --- |
| Astronomer | Airflow gestionado | Por uso de cómputo y despliegues | Prueba gratuita |
| Prefect Cloud | Prefect gestionado | Por plan; los de equipo, por usuario | Plan gratuito con límites de usuarios y despliegues |
| Dagster+ | Dagster gestionado | Por créditos de uso, con cuota base | 30 días |
| Amazon MWAA y Google Cloud Composer | Airflow gestionado por AWS y por Google | Por horas de entorno encendido y tamaño | Desde la cuenta de la nube |
| AWS Step Functions y Azure Data Factory | Orquestadores propios de cada nube, con editor visual | Por número de pasos o de ejecuciones | Desde la cuenta de la nube |

Los gestionados se contratan desde su web o desde la cuenta de la nube. Tú sigues escribiendo el código
de los DAG, y ellos ponen el servidor, la base de datos, las actualizaciones y los *workers*.

### Instalar y arrancar

**Prefect** ya está en el proyecto del curso. No necesita servidor para ejecutar un flujo: al ejecutarlo,
arranca uno temporal. Para ver la interfaz web, arranca el servidor local desde `codigo/`:

```bash
uv run prefect server start
```

Respondió en unos 16 segundos. La interfaz queda en `http://127.0.0.1:4200`. El servidor envía por
defecto estadísticas de uso anónimas; se desactivan con la variable de entorno
`PREFECT_SERVER_ANALYTICS_ENABLED=false`. Lo usarás a fondo en el camino A de la práctica 15.

**Dagster** no está en el proyecto del curso, porque solo lo usa esta lección. Pruébalo en un proyecto
aparte, fuera del repositorio:

```bash
uv init --no-workspace prueba-dagster
cd prueba-dagster
uv add dagster dagster-webserver pandas pyarrow
```

Crea en esa carpeta un fichero `defs.py` con dos *assets*, el catálogo y un resumen. Cambia la ruta por
la de tu copia del repositorio:

```python
import dagster as dg
import pandas as pd

CATALOGO = "/ruta/a/curso-ia-avanzada/proyectos/el-bestiario/datos/catalogo.parquet"


@dg.asset
def catalogo() -> pd.DataFrame:
    return pd.read_parquet(CATALOGO)


@dg.asset
def resumen_por_region(catalogo: pd.DataFrame) -> pd.DataFrame:
    return catalogo.groupby("region")["nivel_desafio"].mean().round(1).reset_index()


defs = dg.Definitions(assets=[catalogo, resumen_por_region])
```

Fíjate en que no hay flechas: `resumen_por_region` recibe un parámetro llamado `catalogo`, y Dagster
deduce de ese nombre que depende del *asset* `catalogo`. Para materializar, es decir, calcular, los dos
*assets* desde la terminal, o para abrir la interfaz web:

```bash
uv run dagster asset materialize -f defs.py --select catalogo,resumen_por_region
uv run dagster dev -f defs.py
```

La interfaz respondió en unos 12 segundos, en `http://127.0.0.1:3000`. Dos detalles comprobados en
Windows: `--select '*'`, que en otros sistemas selecciona todos los *assets*, falla, porque la terminal
expande el asterisco; por eso se nombran los *assets*. Y Dagster también envía estadísticas anónimas,
que se desactivan con `telemetry: enabled: false` en un fichero `dagster.yaml`.

**Airflow** es el más pesado. Su instalación con `pip` necesita un fichero de restricciones que fija
las versiones de sus más de cien dependencias, publicado para cada versión de Airflow y de Python. En
diciembre de 2026 había restricciones para Python 3.10 a 3.14, no para la 3.15 del curso. En Linux o
macOS, con Python 3.14:

```bash
pip install "apache-airflow==3.4.1" \
  --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.4.1/constraints-3.14.txt"
```

En un contenedor de prueba, la instalación trajo 137 paquetes, con 304 MB. En Windows, Airflow solo
funciona con Docker o WSL. Por eso la práctica 15 lo ejecuta con su imagen oficial de Docker, en un
contenedor propio, y allí verás su memoria: más de 1,4 GiB en reposo, frente a menos de 300 MiB de
Prefect.

### Cómo elegir

- **Empresa que ya usa Airflow, o búsqueda de empleo en datos:** Airflow. Es el estándar del sector y el
  que más piden las ofertas, aunque pide más memoria y más piezas.
- **Equipo de Python que quiere empezar rápido, en local o con poca infraestructura:** Prefect.
- **Equipo que piensa en tablas y modelos más que en tareas, con dbt:** Dagster, que integra los
  modelos de dbt como *assets*.
- **Equipo que prefiere configurar en YAML a programar:** Kestra o el orquestador de su nube.
- **Sin ganas de mantener servidores:** la versión gestionada del orquestador elegido o la de tu nube.

## Ejemplos

### En el proyecto conductor

El *pipeline* del catálogo encaja en los tres. En Airflow y en Prefect, cada paso de la práctica 14
(extraer, transformar, validar y cargar) es una tarea. En Dagster, en cambio, pensarías en los datos:
un *asset* para las fichas, otro para la copia de Wikidata, otro para el catálogo y otro para el resumen
por región, y Dagster sabría qué recalcular si cambia una ficha.

### En el mundo real

Una empresa de comercio electrónico tiene unos cien DAG de Airflow que cargan y transforman datos cada
noche. Lo contrató gestionado en su nube para no mantener la base de datos ni los *workers*. Su equipo
de ciencia de datos, en cambio, usa Prefect para lanzar desde sus portátiles los entrenamientos de
modelos, sin pedir acceso al Airflow de producción.

### Contraejemplo o caso límite

Una persona monta Airflow en su portátil de 8 GB para orquestar un único *script* diario. Airflow ocupa
casi 2 GB de memoria con todos sus procesos, y el portátil va lento todo el día. Para algo tan pequeño
bastan Prefect, que se ejecuta solo cuando lanzas el flujo, o una tarea programada del sistema.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa Airflow cuando tu empresa ya lo usa o cuando el volumen de DAG justifica su infraestructura.
- Usa Prefect para orquestar código de Python con poca infraestructura.
- Usa Dagster cuando quieras organizar el *pipeline* por los datos que produce.

**Cuándo no:**

- No instales Airflow con `uv` en un proyecto con Python 3.15 ni en Windows sin Docker: usa su imagen.
- No elijas orquestador sin mirar cuánta memoria y cuántos servicios necesita.
- No olvides desactivar las estadísticas de uso si tu empresa no permite enviarlas.

## Resumen

- Los orquestadores se describen por tareas (Airflow, Prefect), por datos (Dagster) o en YAML (Kestra).
- Los de código abierto tienen licencia Apache 2.0 y versiones gestionadas de pago.
- Prefect y Dagster se instalan con `uv add`; Airflow necesita un fichero de restricciones y, en Windows,
  Docker.
- Airflow es el más pedido y el más pesado; Prefect, el más ligero.
- Elige por lo que ya usa tu equipo, la infraestructura disponible y cómo pensáis el *pipeline*.

## Siguiente lección

[Construye el pipeline del catálogo](14-construye-el-pipeline-del-catalogo.md)
