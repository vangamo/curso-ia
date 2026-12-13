---
id: 02-04-05
titulo: "Buenas prácticas de Dockerfile"
parte: 02
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-04-04, 02-03-12]
volatilidad: estable
revisado: 2026-12
---

# Buenas prácticas de Dockerfile

## Qué vas a aprender

- Siete prácticas que hacen una imagen más rápida de construir, más pequeña y más segura.
- Cómo comprobar que un secreto no ha entrado en una imagen.
- Qué es una construcción en varias etapas.

## La idea clave

Un Dockerfile que funciona no es necesariamente un buen Dockerfile. El de la lección anterior instalaba
otra vez todas las dependencias al cambiar el README, metía tu clave en la imagen y se ejecutaba como
administrador. Siete prácticas lo resuelven: **imagen base pequeña, orden por caché, `.dockerignore`,
usuario sin privilegios, ningún secreto, versiones fijas y varias etapas**. Juntas, dan una imagen que se
reconstruye en segundos, ocupa menos y no expone nada.

## Explicación

### Lo que estaba mal

Antes de corregir, conviene comprobar. Con la imagen `mi-bestiario:v1` de la lección anterior:

```bash
docker run --rm mi-bestiario:v1 cat .env
docker run --rm mi-bestiario:v1 whoami
```

```text
MISTRAL_API_KEY=clave-de-ejemplo-123
root
```

La clave del fichero `.env` está **dentro de la imagen**: cualquiera que reciba la imagen puede leerla.
Y el contenedor se ejecuta como `root`, el administrador.

### 1. Una imagen base pequeña

Las imágenes oficiales de Python tienen variantes. La completa incluye compiladores y muchas
herramientas; la variante *slim* solo lo necesario para ejecutar Python. `python:3.15.3-slim-trixie`
ocupa 219 MB. Menos tamaño significa descargas más rápidas y menos programas con posibles
vulnerabilidades. Si una biblioteca necesita compilarse, usa la imagen completa solo en la etapa de
construcción, como en la práctica 7.

### 2. Ordenar por caché

Copia primero los ficheros que definen las dependencias, instálalas, y copia el código después:

```dockerfile
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-install-project
COPY . .
RUN uv sync --locked --no-dev
```

El primer `uv sync` instala solo las dependencias, sin el proyecto, con `--no-install-project`. El
segundo instala el proyecto, que es muy rápido. Mientras `pyproject.toml` y `uv.lock` no cambien, la capa
de las dependencias sale de la caché. `--no-dev` deja fuera las herramientas de desarrollo, como pytest,
que una imagen para ejecutar el programa no necesita.

### 3. `.dockerignore`

Un fichero `.dockerignore`, junto al Dockerfile, lista lo que no se envía a Docker al construir, con el
mismo formato que `.gitignore`:

```text
.env
.venv/
__pycache__/
.pytest_cache/
.git/
```

Con él, el contexto de `mi-bestiario` pasó de 150 MB a 3 kB, y la carga del contexto de 54 segundos a
menos de uno.

### 4. Un usuario sin privilegios

Por defecto, el programa del contenedor se ejecuta como `root`. Si alguien aprovecha un fallo del
programa, tiene permisos de administrador dentro del contenedor, y eso le facilita escapar de él. Crea
un usuario normal y cámbiate a él antes de `CMD`:

```dockerfile
RUN useradd --create-home bestiario
USER bestiario
```

### 5. Ningún secreto en la imagen

Las claves no van nunca en la imagen: ni en un `COPY`, ni en un `ENV`, ni en un `RUN`. Una imagen se
comparte, se sube a registros y se guarda en cachés, y las capas conservan todo lo que se copió, aunque
una instrucción posterior lo borre. Las claves se pasan **al arrancar** el contenedor, como variables
de entorno: `docker run --env-file .env ...`, o la opción `env_file` de Compose que verás en la lección
[Docker Compose](08-docker-compose.md). Es la misma regla de la lección
[Secretos y variables de entorno](../03-entorno-de-desarrollo/12-secretos-y-variables-de-entorno.md),
aplicada a las imágenes. El `.dockerignore` con `.env` es la red de seguridad.

### 6. Versiones fijas

Usa etiquetas completas, como `python:3.15.3-slim-trixie` y `ghcr.io/astral-sh/uv:0.13.15`, no `latest`
ni `python:3`. Con `latest`, la misma Dockerfile construye imágenes distintas según el día. Y dentro,
`uv sync --locked` instala exactamente las versiones de `uv.lock`. Para fijar la imagen base del todo se
usa su *digest*, que verás en la lección
[Reproducibilidad: versiones, semillas y determinismo](10-reproducibilidad-versiones-semillas-y-determinismo.md).

### 7. Construcción en varias etapas

Un Dockerfile puede tener varios `FROM`: cada uno empieza una **etapa**. La primera instala y prepara
todo; la última copia de ella solo el resultado. Lo que se usó para construir, como uv o los ficheros
temporales, no llega a la imagen final:

```dockerfile
FROM ghcr.io/astral-sh/uv:0.13.15 AS uv

# Etapa 1: instalar las dependencias
FROM python:3.15.3-slim-trixie AS build
COPY --from=uv /uv /bin/uv
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
WORKDIR /app
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-install-project
COPY . .
RUN uv sync --locked --no-dev

# Etapa 2: la imagen final
FROM python:3.15.3-slim-trixie
RUN useradd --create-home bestiario
COPY --from=build --chown=bestiario:bestiario /app /app
ENV PATH="/app/.venv/bin:$PATH"
USER bestiario
WORKDIR /app
CMD ["python", "buscar/search.py", "tesoro"]
```

Las variables de la etapa de construcción le dicen a uv que precompile los ficheros de Python, que copie
en lugar de enlazar y que no descargue otro Python. En la imagen final, `PATH` empieza por el entorno
virtual, así que `python` es el del proyecto y no hace falta `uv run`.

### El resultado

Con las siete prácticas, la imagen `mi-bestiario:v2`:

- **Es más pequeña:** 522 MB frente a 689 MB.
- **No contiene `.env`**, y se ejecuta con el usuario `bestiario`:

```text
bestiario
. .. .dockerignore .env.example .gitignore .python-version .venv Dockerfile README.md agente buscar comun criaturas parecidas pyproject.toml uv.lock
```

- **Aprovecha la caché.** Al cambiar el README, las dependencias salen de ella:

```text
#10 [build 4/7] COPY pyproject.toml uv.lock .python-version ./
#10 CACHED
#11 [build 5/7] RUN uv sync --locked --no-dev --no-install-project
#11 CACHED
#12 [build 6/7] COPY . .
#13 [build 7/7] RUN uv sync --locked --no-dev
#13 DONE 2.4s
```

## Ejemplos

### En el proyecto conductor

El Dockerfile del curso, [`codigo/Dockerfile`](../../../codigo/Dockerfile), cumple las siete prácticas,
con dos diferencias porque es un entorno de trabajo y no una aplicación: incluye las herramientas de
desarrollo, como pytest y Jupyter, para ejecutar las pruebas dentro del contenedor; y guarda el entorno
virtual fuera de la carpeta del proyecto, en `/opt/venv`, porque el código se monta encima al ejecutar,
como verás en la lección [Volúmenes](06-volumenes.md). Su `.dockerignore` deja fuera `.env` y las
carpetas de las lecciones.

### En el mundo real

Una empresa analiza sus imágenes con un **escáner de vulnerabilidades**, una herramienta que lista los
paquetes de la imagen y los compara con las vulnerabilidades conocidas. Al pasar de imágenes completas a
variantes *slim* y en varias etapas, el número de avisos baja a una fracción, simplemente porque hay
menos programas instalados. Docker incluye uno, `docker scout`, y hay alternativas libres.

### Contraejemplo o caso límite

Borrar un secreto en una instrucción posterior no lo saca de la imagen. Si un Dockerfile hace
`COPY .env .` y después `RUN rm .env`, el contenedor no verá el fichero, pero la capa del `COPY` sigue en
la imagen, y quien la tenga puede extraerla y leer la clave. La única forma segura es que el secreto no
entre nunca, y si entró, revocarlo, como en la lección 12 del Módulo 3.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Aplica las siete prácticas a cualquier imagen que vayas a compartir o a desplegar.
- Comprueba con `docker run --rm imagen ls -a` qué ficheros han entrado.

**Cuándo no:**

- No dediques horas a reducir megas de una imagen que solo usas tú en tu equipo: empieza por el
  `.dockerignore`, el orden y los secretos.
- No uses varias etapas si el resultado no cambia: añaden complejidad sin ganar nada.

## Resumen

- Usa una imagen base pequeña, como las variantes *slim* de Python.
- Copia primero los ficheros de dependencias y después el código, para aprovechar la caché.
- `.dockerignore` deja fuera `.env`, `.venv` y lo que no hace falta.
- Crea un usuario sin privilegios y usa `USER`; las claves se pasan al arrancar, nunca en la imagen.
- Fija las versiones y usa varias etapas para que la imagen final lleve solo lo necesario.

## Siguiente lección

[Volúmenes](06-volumenes.md)
