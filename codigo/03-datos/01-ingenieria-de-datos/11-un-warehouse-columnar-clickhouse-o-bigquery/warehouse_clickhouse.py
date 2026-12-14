"""Camino A: carga el catálogo de El Bestiario en ClickHouse y lo consulta con SQL.

Antes, arranca ClickHouse desde la carpeta de esta lección (docker compose up -d).
Después, desde codigo/:

    uv run python 03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/warehouse_clickhouse.py
"""

import os
from pathlib import Path

import clickhouse_connect
import pandas as pd
import pyarrow.parquet as pq
from clickhouse_connect.driver.client import Client

CATALOG = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "datos" / "catalogo.parquet"

# ClickHouse guarda cada columna por separado. ENGINE = MergeTree es su motor de tablas
# principal, y ORDER BY dice en qué orden guarda las filas dentro de cada columna.
# Nullable(String) admite huecos; Array(String) es una lista de textos.
CREATE_TABLE = """
CREATE TABLE catalogo (
    id String,
    nombre String,
    region String,
    origen String,
    fuentes Array(String),
    tipo String,
    tamano String,
    habitat Array(String),
    comportamiento String,
    rasgos Array(String),
    fuerza UInt8, agilidad UInt8, astucia UInt8, resistencia UInt8, magia UInt8,
    nivel_desafio UInt8,
    wikidata_id Nullable(String),
    nombre_es_wikidata Nullable(String),
    nombre_en_wikidata Nullable(String),
    descripcion_es_wikidata Nullable(String),
    parte_de_wikidata Array(String),
    articulo_wikipedia_es Nullable(String)
)
ENGINE = MergeTree
ORDER BY id
"""

QUERIES = {
    # Las dos de la lección 04: el mismo SQL que en DuckDB y PostgreSQL
    "Criaturas y nivel medio por región": """
        SELECT region, count(*) AS criaturas, round(avg(nivel_desafio), 1) AS nivel_medio
        FROM catalogo GROUP BY region ORDER BY nivel_medio DESC, region""",
    "Las cinco criaturas hostiles más peligrosas": """
        SELECT nombre, region, nivel_desafio FROM catalogo
        WHERE comportamiento = 'hostil' ORDER BY nivel_desafio DESC, nombre LIMIT 5""",
    # Buscar dentro de una lista: en ClickHouse, con la función has()
    "Criaturas que vuelan": """
        SELECT nombre FROM catalogo WHERE has(rasgos, 'vuelo') ORDER BY nombre""",
}


def connect() -> Client:
    """Se conecta a ClickHouse con los datos del compose.yaml de esta carpeta."""
    return clickhouse_connect.get_client(
        host="localhost", port=int(os.environ.get("CLICKHOUSE_PORT", "8123")),
        username="bestiario", password="bestiario", database="bestiario")


def load_catalog(client: Client, parquet: Path = CATALOG) -> int:
    """Crea de nuevo la tabla y le envía el catálogo en formato Arrow, columna a columna."""
    client.command("DROP TABLE IF EXISTS catalogo")
    client.command(CREATE_TABLE)
    client.insert_arrow("catalogo", pq.read_table(parquet))
    return client.command("SELECT count() FROM catalogo")


def run_queries(client: Client) -> dict[str, pd.DataFrame]:
    """Ejecuta cada consulta y devuelve su resultado como una tabla de pandas."""
    return {title: client.query_df(sql) for title, sql in QUERIES.items()}


if __name__ == "__main__":
    client = connect()
    print(f"ClickHouse {client.server_version}")
    print(f"Filas cargadas: {load_catalog(client)}\n")
    for title, result in run_queries(client).items():
        print(f"{title}:\n{result.to_string(index=False)}\n")
