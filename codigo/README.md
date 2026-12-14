# Código de las prácticas

Esta carpeta contiene el código de las prácticas del curso. Su estructura replica la de [`curso/`](../curso/): cada lección de práctica tiene su código en la misma ruta de parte, módulo y lección, cambiando `curso/` por `codigo/`.

| Lección | Código |
| --- | --- |
| `curso/06-construir-aplicaciones/10-agentes/02-planificacion-del-agente.md` | `codigo/06-construir-aplicaciones/10-agentes/02-planificacion-del-agente/` |

La lección muestra solo los fragmentos necesarios y enlaza aquí el programa completo, que puedes ejecutar y probar de forma independiente.

## Preparar el entorno

Todo el código del curso es un único proyecto de Python, gestionado con [uv](https://docs.astral.sh/uv/). La [lección 02-01-02](../curso/02-bases-tecnicas/01-python-para-ia/02-instalar-python-y-ejecutar-tu-primer-programa.md) explica cómo instalar uv. Después, desde esta carpeta:

```bash
uv sync
```

Esa orden instala la versión de Python que fija `.python-version` y todas las dependencias, con las versiones exactas de `uv.lock`. Solo hace falta repetirla cuando cambian las dependencias.

Si una práctica llama a un LLM, copia `.env.example` como `.env`, en esta misma carpeta, y escribe la clave de tu proveedor. El fichero `.env` no se sube nunca al repositorio. Las claves y los proveedores se explican en la [lección 02-01-15](../curso/02-bases-tecnicas/01-python-para-ia/15-las-api-de-llm-de-hoy.md).

## Ejecutar un programa

Desde esta carpeta, con la ruta del programa:

```bash
uv run python 02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/agent.py
```

## Ejecutar las pruebas

Cada programa tiene sus pruebas en su carpeta. Para ejecutar todas, desde esta carpeta:

```bash
uv run pytest
```

Estas pruebas no llaman a ningún proveedor: usan un proveedor falso, así que funcionan gratis y sin clave. Las pruebas que llaman de verdad a un proveedor están marcadas como `real` y se ejecutan aparte. Las de un proveedor sin clave en el entorno se omiten:

```bash
uv run pytest -m real
```

Las pruebas que necesitan un servicio en marcha, como PostgreSQL o ClickHouse en Docker, están marcadas como `servicio`. Arranca antes el servicio, como explica su lección, y ejecútalas con:

```bash
uv run pytest -m servicio
```

Las pruebas de Spark (Parte III, Módulo 2) necesitan PySpark y Java, que no están en el proyecto de uv: con `uv run pytest` se saltan. Se ejecutan en el contenedor de Spark de la [lección 05 del Módulo 2](../curso/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo.md). Con el contenedor encendido, desde su carpeta, `03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/`, ejecuta las pruebas del módulo y las del código común que usa (el contenedor no tiene las bibliotecas de los LLM, así que no ejecutes `comun` entero):

```bash
docker compose exec spark python -m pytest 03-datos/02-big-data-hadoop-y-spark comun/test_partidas.py comun/test_eventos_spark.py comun/test_corpus.py comun/test_formato.py
```

Las del Módulo 3 de la Parte III necesitan Kafka. Arráncalo desde la carpeta de la [lección 04 del Módulo 3](../curso/03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo.md), `03-datos/03-streaming-con-kafka/04-kafka-en-tu-equipo/`, con `docker compose up -d`; para la prueba de la lección 10, también RabbitMQ, con `docker compose --profile rabbitmq up -d rabbitmq`, y espera unos 30 segundos a que acepte conexiones. Después, desde esta carpeta:

```bash
uv run pytest -m servicio 03-datos/03-streaming-con-kafka
```

Las de Spark Structured Streaming se ejecutan en el contenedor de Spark de ese mismo `compose.yaml`, que se arranca con `docker compose --profile spark up -d --build`. Desde la carpeta de la lección 04:

```bash
docker compose exec spark python -m pytest -m servicio 03-datos/03-streaming-con-kafka
```

En el contenedor, las pruebas que usan el cliente de Kafka de Python se saltan, y en tu equipo, las de Spark: cada una se ejecuta donde tiene lo que necesita.

## Grupos opcionales

Algunas lecciones necesitan bibliotecas grandes que no todos los alumnos usarán. Están en grupos opcionales del `pyproject.toml`, que solo se instalan si los pides con `--group`:

- `dbt`: dbt con DuckDB, para la [lección 07 del Módulo 1 de la Parte III](../curso/03-datos/01-ingenieria-de-datos/07-las-herramientas-de-etl-y-elt-hoy.md). Por ejemplo, `uv run --group dbt pytest 03-datos/01-ingenieria-de-datos/07-las-herramientas-de-etl-y-elt-hoy`.
- `bigquery`: el cliente de BigQuery, para el camino B de la [lección 11 del Módulo 1 de la Parte III](../curso/03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery.md).

Sin el grupo, sus pruebas se saltan.


Las pruebas de una lección importan su programa por el nombre, por ejemplo `from agent import run_agent`. El fichero [`conftest.py`](conftest.py) de esta carpeta hace que cada prueba encuentre el programa de su propia carpeta, aunque otra lección tenga un programa con el mismo nombre.

## Código común

La carpeta [`comun/`](comun/) tiene el código que usan muchas lecciones, de distintas partes:

- [`comun/llm.py`](comun/llm.py): la capa de proveedores de LLM. Con `ask()` y `chat()`, el mismo programa funciona con Gemini, Mistral AI, Anthropic, OpenAI u Ollama (en local). El proveedor se elige con la variable de entorno `LLM_PROVIDER`. Incluye `FakeProvider`, el proveedor falso de las pruebas.
- [`comun/canon.py`](comun/canon.py): lee las fichas de *El Bestiario* y las convierte en una tabla de números, para los programas que trabajan con los atributos de juego (Parte II, Módulo 2).
- [`comun/partidas.py`](comun/partidas.py): genera los registros de partidas de *El Bestiario*, reproducibles con una semilla (Parte III, Módulo 2). Se ejecuta con `uv run python -m comun.partidas`.
- [`comun/eventos_spark.py`](comun/eventos_spark.py) y [`comun/corpus.py`](comun/corpus.py): leen con Spark los registros y el catálogo, y leen el corpus de textos, para las lecciones del Módulo 2 de la Parte III.
- [`comun/flujo.py`](comun/flujo.py): envía a Kafka un día de partidas como un flujo de eventos, al ritmo del juego, con desorden, repeticiones y, si se pide, un parche que desequilibra una criatura (Parte III, Módulo 3). Se ejecuta con `uv run python -m comun.flujo`.
- [`comun/caracteristicas.py`](comun/caracteristicas.py): calcula las características de cada grupo de jugadores, igual en flujo y por lotes, con la marca de agua y la deduplicación (Parte III, Módulo 3).
- [`comun/kafka.py`](comun/kafka.py): la conexión con Kafka, en tu equipo (`127.0.0.1:9092`) o, con `KAFKA_USAR_NUBE=1` y las variables `KAFKA_NUBE_*` de `.env`, en la nube; y `recreate_topic()`, que deja un *topic* vacío (Parte III, Módulo 3).
- [`comun/formato.py`](comun/formato.py): escribe los números como en castellano (1.234,5) en las salidas de los programas.

## Entorno con Docker

El [Módulo 4 de la Parte II](../curso/02-bases-tecnicas/04-docker-y-entornos-reproducibles/README.md) monta este mismo proyecto en un contenedor, junto con un LLM local, con el `Dockerfile` y el `compose.yaml` de esta carpeta.

Desde esta carpeta:

```bash
docker compose up -d                               # el proyecto y Ollama
docker compose exec ollama ollama pull lfm3:1.7b   # el modelo local, una vez
docker compose exec curso uv run pytest            # las pruebas, dentro del contenedor
docker compose down                                # al terminar
```

- [`Dockerfile`](Dockerfile) y [`.dockerignore`](.dockerignore): la imagen con Python y todas las dependencias. El código no se copia: se monta al ejecutar.
- [`compose.yaml`](compose.yaml): el servicio `curso`, con el repositorio montado en `/curso`, y el servicio `ollama`, con los modelos en un volumen. Si el puerto 11434 está ocupado, cambia `OLLAMA_PORT` en `.env`.
- [`compose.gpu.yaml`](compose.gpu.yaml): opcional, da una GPU de NVIDIA a Ollama con `docker compose -f compose.yaml -f compose.gpu.yaml up -d`.

## Relación con `proyectos/`

Aquí solo está el material que usa una práctica concreta, como su programa o sus datos de ejemplo. Los materiales comunes de un proyecto conductor, que usan varias lecciones, están en [`proyectos/`](../proyectos/). Por ejemplo, el mundo canónico de *El Bestiario* está en [`proyectos/el-bestiario/`](../proyectos/el-bestiario/README.md).

## Partes

- [Parte I. Usar la IA](01-usar-la-ia/)
- [Parte II. Bases técnicas](02-bases-tecnicas/)
- [Parte III. Datos](03-datos/)
- [Parte IV. Fundamentos de ML](04-fundamentos-ml/)
- [Parte V. IA generativa por dentro](05-ia-generativa/)
- [Parte VI. Construir aplicaciones](06-construir-aplicaciones/)
- [Parte VII. Producción y negocio](07-produccion-negocio/)
- [Proyecto final](08-proyecto-final/)
