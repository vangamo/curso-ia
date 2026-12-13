"""Tu primer programa: comprueba que Python y el proyecto del curso funcionan.

Ejecútalo desde la carpeta codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/02-instalar-python-y-ejecutar-tu-primer-programa/hello.py
"""

import platform
import sys


def greeting() -> str:
    """Devuelve el saludo con la versión de Python y el sistema operativo."""
    version = platform.python_version()
    system = platform.system()
    return f"¡Hola, Bestiario! Python {version} funciona en {system}."


if __name__ == "__main__":
    print(greeting())
    # sys.executable dice qué intérprete ejecuta el programa: debe estar dentro de codigo/.venv
    print("Intérprete:", sys.executable)
