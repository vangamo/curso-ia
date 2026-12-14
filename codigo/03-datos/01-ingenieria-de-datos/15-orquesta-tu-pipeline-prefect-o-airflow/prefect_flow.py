"""Camino A: el pipeline del catálogo, orquestado con Prefect.

Cada paso del pipeline de la lección 14 es una tarea de Prefect. El flujo las ejecuta en orden,
reintenta la extracción si falla y registra lo que pasa en cada una. No reescribe ningún paso:
importa las funciones de la lección 14.

Desde codigo/:

    uv run python 03-datos/01-ingenieria-de-datos/15-orquesta-tu-pipeline-prefect-o-airflow/prefect_flow.py

Para actualizar antes la copia de Wikidata (necesita red), añade --actualizar-wikidata.
"""

import argparse
import sys
from pathlib import Path

import pandas as pd
from prefect import flow, task

# El código de la lección 14 está en otra carpeta: la añadimos a la ruta de importación
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "14-construye-el-pipeline-del-catalogo"))
import pipeline  # noqa: E402  (se importa después de cambiar la ruta, a propósito)


@task(retries=3, retry_delay_seconds=10)
def update_wikidata() -> None:
    """Descarga de nuevo la copia de Wikidata. Si la red falla, Prefect lo reintenta 3 veces."""
    pipeline.update_snapshot()


@task(retries=2, retry_delay_seconds=2)
def extract() -> tuple:
    """Lee las fichas, el fichero de fuentes y la copia de Wikidata."""
    return pipeline.extract()


@task
def transform(data: tuple) -> pd.DataFrame:
    cards, sources, wikidata = data
    return pipeline.transform(cards, sources, wikidata)


@task
def validate(table: pd.DataFrame) -> pipeline.QualityReport:
    """Si hay errores, la tarea falla y el flujo se detiene antes de cargar nada."""
    report = pipeline.validate(table)
    if report.errors:
        raise pipeline.DataQualityError("\n".join(report.errors))
    for warning in report.warnings:
        print(f"aviso: {warning}")
    return report


@task
def load(table: pd.DataFrame, output_dir: Path) -> None:
    paths = pipeline.load(table, output_dir)
    print(f"Catálogo escrito: {', '.join(path.name for path in paths.values())}")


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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Orquesta con Prefect el pipeline del catálogo.")
    parser.add_argument("--actualizar-wikidata", action="store_true")
    catalog_flow(update=parser.parse_args().actualizar_wikidata)
