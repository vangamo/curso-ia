"""Camino B: el pipeline del catálogo, orquestado con Apache Airflow.

Cada paso del pipeline de la lección 14 es una tarea del DAG. No reescribe ningún paso: importa
las funciones de la lección 14. Airflow lo encuentra solo, porque está en su carpeta de DAG.
"""

import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
from airflow.sdk import dag, task

# El código de la lección 14 está en otra carpeta: la añadimos a la ruta de importación
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "14-construye-el-pipeline-del-catalogo"))
import pipeline  # noqa: E402  (se importa después de cambiar la ruta, a propósito)

# Cada tarea se ejecuta en un proceso distinto: no pueden pasarse una tabla en memoria.
# La transformación deja el resultado en un Parquet intermedio y las demás reciben su ruta.
STAGING = Path(os.environ.get("AIRFLOW_HOME", "/opt/airflow")) / "staging" / "catalogo.parquet"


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
    @task(retries=2, retry_delay=timedelta(seconds=10))
    def extract() -> dict:
        """Lee las fichas, las fuentes y la copia de Wikidata. Si falla, Airflow lo reintenta 2 veces."""
        cards, sources, wikidata = pipeline.extract()
        return {"cards": cards, "sources": sources, "wikidata": wikidata}

    @task
    def transform(data: dict) -> str:
        table = pipeline.transform(data["cards"], data["sources"], data["wikidata"])
        STAGING.parent.mkdir(parents=True, exist_ok=True)
        table.to_parquet(STAGING, index=False)
        return str(STAGING)

    @task
    def validate(staging: str) -> int:
        """Si hay errores, la tarea falla y la carga no se ejecuta."""
        report = pipeline.validate(pd.read_parquet(staging))
        if report.errors:
            raise pipeline.DataQualityError("\n".join(report.errors))
        for warning in report.warnings:
            print(f"aviso: {warning}")
        return len(report.warnings)

    @task
    def load(staging: str) -> None:
        paths = pipeline.load(pd.read_parquet(staging))
        print(f"Catálogo escrito: {', '.join(path.name for path in paths.values())}")

    staging = transform(extract())
    # La carga depende de la validación, aunque no use su resultado: se indica con >>
    validate(staging) >> load(staging)


catalogo_bestiario()
