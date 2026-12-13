# Entorno del curso: Python con todas las dependencias de codigo/, en un contenedor.
# Se explica paso a paso en la Parte II, Módulo 4 (lecciones 04, 05 y 11).
#
#   docker compose build      # construye la imagen
#   docker compose up -d      # levanta este servicio y el del LLM local

# --- Etapa 1: instalar las dependencias con uv ---------------------------------
# Versiones fijas: la de uv y la de Python, con su etiqueta completa.
FROM ghcr.io/astral-sh/uv:0.13.15 AS uv

FROM python:3.15.3-slim-trixie AS build

COPY --from=uv /uv /bin/uv

# El entorno virtual va fuera del proyecto, para que montar el código encima no lo tape.
ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never

WORKDIR /curso/codigo

# Primero solo lo que define las dependencias: mientras no cambien, Docker
# reutiliza esta capa y no las vuelve a instalar.
COPY pyproject.toml uv.lock .python-version ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-install-project

# Después, el paquete comun, que es lo único del proyecto que se instala.
COPY README.md ./
COPY comun ./comun
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked

# --- Etapa 2: la imagen final, sin las herramientas de construcción -------------
FROM python:3.15.3-slim-trixie

# Un usuario sin privilegios: el contenedor no se ejecuta como root.
RUN useradd --create-home --uid 1000 curso

COPY --from=uv /uv /bin/uv
COPY --from=build --chown=curso:curso /opt/venv /opt/venv
COPY --from=build --chown=curso:curso /curso/codigo /curso/codigo

ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON_DOWNLOADS=never \
    PATH="/opt/venv/bin:$PATH" \
    PYTHONUNBUFFERED=1

USER curso
WORKDIR /curso/codigo

# Sin orden propia: el servicio espera, y los programas se lanzan con
# "docker compose exec curso uv run ...".
CMD ["sleep", "infinity"]
