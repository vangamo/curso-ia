"""Prueba del proyecto de dbt de la lección 07.

dbt está en un grupo de dependencias aparte. Si no lo tienes instalado, esta prueba se salta;
para ejecutarla, desde codigo/:

    uv run --group dbt pytest 03-datos/01-ingenieria-de-datos/07-las-herramientas-de-etl-y-elt-hoy
"""

import shutil
import subprocess
import sys
from pathlib import Path

import duckdb
import pytest

pytest.importorskip("dbt.cli.main", reason="instala el grupo dbt: uv sync --group dbt")

PROJECT = Path(__file__).resolve().parent / "bestiario"


def test_dbt_builds_the_models_and_their_tests_pass():
    # La orden "dbt" del entorno virtual, ejecutada en la carpeta del proyecto, como en la terminal
    dbt = shutil.which("dbt", path=str(Path(sys.executable).parent))
    result = subprocess.run([dbt, "build"], cwd=PROJECT, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout
    assert "PASS=9 WARN=0 ERROR=0" in result.stdout
    with duckdb.connect(PROJECT / "bestiario.duckdb", read_only=True) as connection:
        regions, creatures = connection.execute(
            "select count(*), sum(criaturas) from resumen_por_region").fetchone()
    assert (regions, creatures) == (7, 22)
