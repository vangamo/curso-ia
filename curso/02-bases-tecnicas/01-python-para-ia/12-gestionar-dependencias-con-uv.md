---
id: 02-01-12
titulo: "Gestionar dependencias con uv"
parte: 02
modulo: 01
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [02-01-11]
volatilidad: volatil
revisado: 2026-12
---

# Gestionar dependencias con uv

## Qué vas a aprender

- Las cuatro órdenes de uv que usarás en el curso: `uv add`, `uv lock`, `uv sync` y `uv run`.
- Cómo fija uv la versión de Python de un proyecto.
- Cómo traducir a uv las órdenes de `pip` que encuentres en tutoriales, y qué otras herramientas hay.

## La idea clave

uv aplica todo lo de la lección anterior con muy pocas órdenes: `uv add` declara una dependencia, uv
genera el bloqueo y prepara el entorno virtual por su cuenta, y `uv run` ejecuta con ese entorno sin
que tengas que activarlo. Tú describes lo que necesita el proyecto, y uv se encarga de que el entorno
coincida.

## Explicación

### Qué es uv

[uv](https://docs.astral.sh/uv/) es un gestor de proyectos de Python gratuito y de código abierto,
publicado por la empresa Astral. Sustituye a varias herramientas a la vez: instala versiones de Python,
crea entornos virtuales, instala bibliotecas y genera ficheros de bloqueo. Está escrito en Rust y es
mucho más rápido que `pip`, lo que se nota en proyectos con muchas dependencias, como el del curso.

Lo instalaste en la lección
[Instalar Python y ejecutar tu primer programa](02-instalar-python-y-ejecutar-tu-primer-programa.md).
Esta lección explica qué hacían las órdenes que usaste allí.

### Los tres ficheros del proyecto

Un proyecto de uv tiene tres ficheros que sí se comparten, y una carpeta que no:

| Fichero | Qué contiene | Quién lo escribe |
| --- | --- | --- |
| `pyproject.toml` | El nombre del proyecto, la versión de Python admitida y las dependencias directas | Tú, normalmente a través de `uv add` |
| `.python-version` | La versión de Python que usa el proyecto, por ejemplo `3.15` | `uv init` o `uv python pin` |
| `uv.lock` | La versión exacta de todas las dependencias, directas y transitivas | uv, automáticamente |
| `.venv/` | El entorno virtual | uv, automáticamente; no se comparte |

### Las cuatro órdenes

**`uv add`: añadir una dependencia.** Escribe la dependencia en `pyproject.toml`, actualiza `uv.lock` e
instala la biblioteca en `.venv`, todo a la vez:

```text
$ uv add pyyaml
Resolved 2 packages in 123ms
Installed 1 package in 36ms
 + pyyaml==6.0.4
```

En `pyproject.toml` aparece la línea `"pyyaml>=6.0.4"`: "esta versión o una posterior". La versión
exacta queda en `uv.lock`. Para quitar una dependencia, `uv remove pyyaml`. Las dependencias que solo
hacen falta para desarrollar, como pytest, se añaden a un grupo aparte con `uv add --dev pytest`, para
no instalarlas en el servidor donde se ejecute el programa.

**`uv lock`: actualizar el bloqueo.** Resuelve qué versiones de todas las bibliotecas cumplen lo que
pide `pyproject.toml` y las escribe en `uv.lock`. Casi nunca lo ejecutas a mano, porque `uv add`,
`uv sync` y `uv run` lo hacen cuando hace falta. Lo usarás para actualizar a propósito:
`uv lock --upgrade` busca las versiones más recientes de todo, y `uv lock --upgrade-package pyyaml`, solo
de una.

**`uv sync`: dejar el entorno igual que el bloqueo.** Instala en `.venv` exactamente lo que dice
`uv.lock`: añade lo que falta y quita lo que sobra. Si no existe la versión de Python de
`.python-version`, la descarga. Es la orden que ejecutas al descargar un proyecto o cuando alguien ha
cambiado sus dependencias.

**`uv run`: ejecutar dentro del entorno.** Comprueba que el entorno está sincronizado con el bloqueo y
ejecuta la orden con el Python de `.venv`. No hace falta activar el entorno, ni recordar si lo habías
activado:

```bash
uv run python 02-bases-tecnicas/01-python-para-ia/08-leer-y-escribir-ficheros/read_canon.py
uv run pytest
```

### La versión de Python

uv puede instalar y gestionar varias versiones de Python a la vez, sin tocar la del sistema. El fichero
`.python-version` dice cuál usa el proyecto, y `requires-python` en `pyproject.toml` dice qué versiones
admite. Para cambiarla, `uv python pin 3.14` reescribe `.python-version`, y la siguiente orden de uv
descarga esa versión si no la tienes y rehace el entorno. `uv python list` muestra las versiones
instaladas y disponibles.

### Equivalencias con `pip`

Cuando un tutorial o la documentación de una biblioteca te diga que uses `pip`, tradúcelo así:

| Con `pip` y `venv` | Con uv, en un proyecto |
| --- | --- |
| `python -m venv .venv` | No hace falta: uv crea `.venv` cuando lo necesita |
| Activar el entorno | No hace falta: usa `uv run` |
| `pip install pyyaml` | `uv add pyyaml` |
| `pip install -r requirements.txt` | `uv add -r requirements.txt` (para pasar un proyecto antiguo a uv) |
| `pip uninstall pyyaml` | `uv remove pyyaml` |
| `pip freeze > requirements.txt` | No hace falta: el bloqueo es `uv.lock`; si otro sistema pide un `requirements.txt`, `uv export` |
| `python programa.py` | `uv run python programa.py` |

uv también tiene una interfaz compatible con `pip`, `uv pip install ...`, para proyectos que no tienen
`pyproject.toml`. En el curso no la necesitas.

### Otras herramientas

uv no es la única opción. Estas son las que más vas a encontrar:

| Herramienta | Qué es | Cuándo la encontrarás |
| --- | --- | --- |
| `pip` y `venv` | Las herramientas que vienen con Python | Tutoriales, proyectos antiguos y documentación de bibliotecas |
| Poetry | Gestor de proyectos con fichero de bloqueo, anterior a uv | Muchos proyectos de empresa con algunos años |
| conda | Gestor de entornos que también instala bibliotecas que no son de Python, como CUDA | Ciencia de datos y entornos científicos |
| PDM, Hatch | Gestores de proyectos basados en `pyproject.toml` | Proyectos de código abierto |

Los conceptos son los mismos en todas: entorno aislado, dependencias declaradas y versiones
bloqueadas. Si te incorporas a un equipo que usa otra, usa la suya.

## Ejemplos

### En el proyecto conductor

En la lección [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md) usaste PyYAML sin instalarlo
tú. Está en el `pyproject.toml` del curso, junto a las demás dependencias de la Parte II:

```toml
[project]
name = "curso-ia-avanzada"
requires-python = ">=3.12"
dependencies = [
    "anthropic>=2.20",
    "google-genai>=3.9",
    "pyyaml>=6.0",
    "numpy>=2.5",
    # ...
]

[dependency-groups]
dev = ["jupyter>=1.1", "pytest>=9.0"]
```

Esas pocas líneas se convierten en las 131 bibliotecas con versión exacta de `uv.lock`. Si una parte
posterior del curso necesita una biblioteca nueva, la añade con `uv add`, y a ti te basta con
`uv sync` después de actualizar el material.

### En el mundo real

Una persona nueva se incorpora a un equipo de datos. Descarga el repositorio, ejecuta `uv sync` y, en
menos de un minuto, tiene la misma versión de Python y las mismas bibliotecas que el resto del equipo.
Cuando alguien añade una dependencia con `uv add`, el cambio en `pyproject.toml` y `uv.lock` llega con
el resto del código, y los demás solo tienen que volver a ejecutar `uv sync`.

### Contraejemplo o caso límite

Instalas una biblioteca con `uv pip install requests` dentro del proyecto del curso. Funciona, pero no
queda en `pyproject.toml` ni en `uv.lock`, y la siguiente vez que ejecutes `uv sync`, uv la desinstala
porque no está en el bloqueo. En un proyecto de uv, añade siempre las dependencias con `uv add`.

## Pruébalo

Opcional, unos 10 minutos. Crea un proyecto propio fuera de la carpeta del curso:

```bash
uv init mi-bestiario
cd mi-bestiario
uv add pyyaml
uv run python -c "import yaml; print(yaml.__version__)"
```

Abre `pyproject.toml` y `uv.lock` y busca PyYAML en los dos. Después borra la carpeta `.venv` y ejecuta
`uv sync`: el entorno vuelve a aparecer, idéntico. Es la prueba de que lo que importa son los ficheros,
no el entorno.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa uv en proyectos nuevos de Python: entorno, versión de Python y bloqueo con pocas órdenes.
- Usa `uv add` para cada dependencia y `uv sync` cada vez que cambien `pyproject.toml` o `uv.lock`.
- Usa `uv run` para ejecutar, así siempre usas el entorno correcto.

**Cuándo no:**

- No uses `uv pip install` dentro de un proyecto de uv: la biblioteca no queda registrada.
- Si tu equipo ya trabaja con Poetry o conda, no mezcles herramientas en el mismo proyecto.
- Si necesitas bibliotecas que no son de Python, como versiones concretas de CUDA, conda o un
  contenedor, que verás en el Módulo 4, pueden ser más adecuados.

## Resumen

- uv gestiona la versión de Python, el entorno virtual, las dependencias y el bloqueo.
- `uv add` declara e instala; `uv lock` resuelve versiones; `uv sync` iguala el entorno al bloqueo;
  `uv run` ejecuta con el entorno.
- `pyproject.toml`, `.python-version` y `uv.lock` se comparten; `.venv` no.
- Las órdenes de `pip` tienen equivalente directo en uv; Poetry, conda, PDM o Hatch aplican las mismas
  ideas.

## Siguiente lección

[Clases y objetos](13-clases-y-objetos.md)
