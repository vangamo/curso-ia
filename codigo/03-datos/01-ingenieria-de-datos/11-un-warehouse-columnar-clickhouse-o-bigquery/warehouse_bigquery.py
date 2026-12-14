"""Camino B: carga el catálogo de El Bestiario en BigQuery (sandbox) y lo consulta con SQL.

Necesita un proyecto de Google Cloud con el sandbox de BigQuery y haber iniciado sesión con
"gcloud auth application-default login". Pon el identificador del proyecto en BIGQUERY_PROJECT
y, desde codigo/:

    uv run --group bigquery python 03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/warehouse_bigquery.py

Al terminar, borra lo creado con --borrar.
"""

import argparse
import os
from pathlib import Path

import pandas as pd
from google.cloud import bigquery

CATALOG = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "datos" / "catalogo.parquet"
DATASET = "bestiario"
LOCATION = "EU"  # los datos se guardan en la Unión Europea

QUERIES = {
    # Las dos de la lección 04: el mismo SQL que en DuckDB, PostgreSQL y ClickHouse
    "Criaturas y nivel medio por región": """
        SELECT region, count(*) AS criaturas, round(avg(nivel_desafio), 1) AS nivel_medio
        FROM catalogo GROUP BY region ORDER BY nivel_medio DESC, region""",
    "Las cinco criaturas hostiles más peligrosas": """
        SELECT nombre, region, nivel_desafio FROM catalogo
        WHERE comportamiento = 'hostil' ORDER BY nivel_desafio DESC, nombre LIMIT 5""",
    # Buscar dentro de una lista: en BigQuery, con UNNEST, que convierte la lista en filas
    "Criaturas que vuelan": """
        SELECT nombre FROM catalogo WHERE 'vuelo' IN UNNEST(rasgos) ORDER BY nombre""",
}


def connect(project: str | None = None) -> bigquery.Client:
    """Se conecta al proyecto de BIGQUERY_PROJECT con las credenciales de gcloud."""
    project = project or os.environ.get("BIGQUERY_PROJECT")
    if not project:
        raise SystemExit("Falta BIGQUERY_PROJECT: el identificador de tu proyecto de Google Cloud")
    return bigquery.Client(project=project, location=LOCATION)


def load_catalog(client: bigquery.Client, parquet: Path = CATALOG) -> int:
    """Crea el conjunto de datos y carga el Parquet con un trabajo de carga.

    El sandbox no admite INSERT (es DML), pero sí los trabajos de carga desde un fichero.
    """
    client.create_dataset(DATASET, exists_ok=True)
    parquet_options = bigquery.ParquetOptions()
    parquet_options.enable_list_inference = True  # que las listas del Parquet sigan siendo listas
    config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.PARQUET,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,  # sustituye la tabla si existe
        parquet_options=parquet_options,
    )
    with open(parquet, "rb") as file:
        client.load_table_from_file(file, f"{DATASET}.catalogo", job_config=config).result()
    return client.get_table(f"{DATASET}.catalogo").num_rows


def run_queries(client: bigquery.Client) -> dict[str, tuple[pd.DataFrame, int]]:
    """Ejecuta cada consulta y devuelve su resultado y los bytes que leyó (lo que cuenta para el límite)."""
    config = bigquery.QueryJobConfig(default_dataset=f"{client.project}.{DATASET}")
    results = {}
    for title, sql in QUERIES.items():
        job = client.query(sql, job_config=config)
        rows = job.result()
        results[title] = (pd.DataFrame([dict(row) for row in rows]), job.total_bytes_processed)
    return results


def delete_everything(client: bigquery.Client) -> None:
    """Borra el conjunto de datos y todas sus tablas."""
    client.delete_dataset(DATASET, delete_contents=True, not_found_ok=True)
    print(f"Conjunto de datos {DATASET} borrado")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="El catálogo de El Bestiario en BigQuery.")
    parser.add_argument("--borrar", action="store_true", help="borra el conjunto de datos y termina")
    args = parser.parse_args()
    client = connect()
    if args.borrar:
        delete_everything(client)
    else:
        print(f"Filas cargadas: {load_catalog(client)}\n")
        for title, (result, read) in run_queries(client).items():
            print(f"{title} ({read:,} bytes leídos):\n{result.to_string(index=False)}\n".replace(",", "."))
