"""Configuración común de pytest para todo el código del curso.

Cada lección tiene su programa y sus pruebas en la misma carpeta, y las pruebas
lo importan por su nombre (por ejemplo, `from agent import run_agent`). Como dos
lecciones pueden tener un programa con el mismo nombre, antes de importar cada
fichero de pruebas ponemos su carpeta la primera en la ruta de búsqueda y
olvidamos los módulos que se importaron desde otras carpetas de lecciones.
"""

import sys
from pathlib import Path

import pytest

CODE_DIR = Path(__file__).resolve().parent


def _forget_lesson_modules() -> None:
    """Olvida los módulos importados desde carpetas de lecciones (no los de comun)."""
    for name, module in list(sys.modules.items()):
        path = getattr(module, "__file__", None)
        if not path:
            continue
        path = Path(path).resolve()
        if CODE_DIR in path.parents and "comun" not in path.relative_to(CODE_DIR).parts and ".venv" not in path.parts:
            del sys.modules[name]


@pytest.hookimpl(tryfirst=True)
def pytest_pycollect_makemodule(module_path: Path, parent):
    folder = str(module_path.parent)
    if folder in sys.path:
        sys.path.remove(folder)
    sys.path.insert(0, folder)
    _forget_lesson_modules()


@pytest.fixture(scope="session")
def spark():
    """Una sesión de Spark local para las pruebas del Módulo 2 de la Parte III.

    Solo existe dentro del contenedor de Spark: con `uv run pytest`, en el proyecto del curso, no hay
    PySpark y las pruebas que la piden se saltan. Usa dos hilos y pocas particiones, porque las pruebas
    trabajan con pocos datos, y apaga la interfaz web para no ocupar el puerto 4040.
    """
    pytest.importorskip("pyspark")
    from pyspark.sql import SparkSession

    session = (
        SparkSession.builder.master("local[2]")
        .appName("pruebas-del-curso")
        .config("spark.sql.shuffle.partitions", "2")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )
    session.sparkContext.setLogLevel("ERROR")
    yield session
    session.stop()
