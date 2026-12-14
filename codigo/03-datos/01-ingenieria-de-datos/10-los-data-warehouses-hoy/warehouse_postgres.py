"""Carga el catálogo de El Bestiario en PostgreSQL y lo consulta con SQL.

Antes, arranca PostgreSQL desde la carpeta de esta lección (docker compose up -d).
Después, desde codigo/:

    uv run python 03-datos/01-ingenieria-de-datos/10-los-data-warehouses-hoy/warehouse_postgres.py
"""

import os
from pathlib import Path

import numpy as np
import pandas as pd
import psycopg

CATALOG = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "datos" / "catalogo.parquet"
# Los datos de conexión del compose.yaml de esta carpeta
CONNECTION = (f"host=localhost port={os.environ.get('POSTGRES_PORT', '5432')} "
              "dbname=bestiario user=bestiario password=bestiario")

# PostgreSQL necesita conocer el tipo de cada columna antes de guardar nada.
# text[] es una lista de textos; smallint, un entero pequeño.
CREATE_TABLE = """
CREATE TABLE catalogo (
    id text PRIMARY KEY,
    nombre text NOT NULL,
    region text NOT NULL,
    origen text NOT NULL,
    fuentes text[],
    tipo text NOT NULL,
    tamano text NOT NULL,
    habitat text[],
    comportamiento text NOT NULL,
    rasgos text[],
    fuerza smallint, agilidad smallint, astucia smallint, resistencia smallint, magia smallint,
    nivel_desafio smallint,
    wikidata_id text,
    nombre_es_wikidata text, nombre_en_wikidata text, descripcion_es_wikidata text,
    parte_de_wikidata text[],
    articulo_wikipedia_es text
)
"""

QUERIES = {
    # Las dos de la lección 04, en el SQL de PostgreSQL (aquí no cambia nada)
    "Criaturas y nivel medio por región": """
        SELECT region, count(*) AS criaturas, round(avg(nivel_desafio), 1) AS nivel_medio
        FROM catalogo GROUP BY region ORDER BY nivel_medio DESC, region""",
    "Las cinco criaturas hostiles más peligrosas": """
        SELECT nombre, region, nivel_desafio FROM catalogo
        WHERE comportamiento = 'hostil' ORDER BY nivel_desafio DESC, nombre LIMIT 5""",
    # Buscar dentro de una lista: cada motor lo escribe a su manera
    "Criaturas que vuelan": """
        SELECT nombre FROM catalogo WHERE 'vuelo' = ANY(rasgos) ORDER BY nombre""",
}


def to_python(value):
    """Convierte un valor de pandas en uno de Python, que psycopg sabe enviar."""
    if isinstance(value, (list, np.ndarray)):  # Parquet devuelve las listas como arrays de NumPy
        return [str(item) for item in value]
    if pd.isna(value):  # los huecos (NaN, NA) se guardan como NULL
        return None
    if isinstance(value, np.integer):
        return int(value)
    return value


def catalog_rows(table: pd.DataFrame) -> list[tuple]:
    """Las filas del catálogo, como tuplas de valores de Python."""
    return [tuple(to_python(value) for value in row) for row in table.itertuples(index=False)]


def load_catalog(connection: psycopg.Connection, table: pd.DataFrame) -> int:
    """Crea de nuevo la tabla y copia en ella todas las filas, con COPY: la forma rápida."""
    with connection.cursor() as cursor:
        cursor.execute("DROP TABLE IF EXISTS catalogo")
        cursor.execute(CREATE_TABLE)
        columns = ", ".join(table.columns)
        with cursor.copy(f"COPY catalogo ({columns}) FROM STDIN") as copy:
            for row in catalog_rows(table):
                copy.write_row(row)
    connection.commit()
    return len(table)


def run_queries(connection: psycopg.Connection) -> dict[str, pd.DataFrame]:
    """Ejecuta cada consulta y devuelve su resultado como una tabla de pandas."""
    results = {}
    with connection.cursor() as cursor:
        for title, sql in QUERIES.items():
            cursor.execute(sql)
            columns = [column.name for column in cursor.description]
            results[title] = pd.DataFrame(cursor.fetchall(), columns=columns)
    return results


if __name__ == "__main__":
    with psycopg.connect(CONNECTION) as connection:
        print(connection.execute("SELECT version()").fetchone()[0].split(" on ")[0])
        print(f"Filas cargadas: {load_catalog(connection, pd.read_parquet(CATALOG))}\n")
        for title, result in run_queries(connection).items():
            print(f"{title}:\n{result.to_string(index=False)}\n")
