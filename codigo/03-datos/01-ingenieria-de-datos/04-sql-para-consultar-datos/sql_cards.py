"""Consultas SQL sobre las fichas de El Bestiario con DuckDB, sin servidor de base de datos.

Ejecútalo desde codigo/:

    uv run python 03-datos/01-ingenieria-de-datos/04-sql-para-consultar-datos/sql_cards.py
"""

from pathlib import Path
from typing import Any

import duckdb
import pandas as pd
import yaml

CANON_DIR = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "criaturas"
CATALOG = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "datos" / "catalogo.parquet"

# Las siete regiones del canon (proyectos/el-bestiario/README.md), como una segunda tabla
REGIONS = pd.DataFrame({
    "region": ["islas-aureas", "fiordos-grises", "brumas-verdes", "branas", "bosques-de-abedul",
               "islas-del-alba", "tierra-entre-rios"],
    "nombre_region": ["Las Islas Áureas", "Los Fiordos Grises", "Las Brumas Verdes", "Las Brañas",
                      "Los Bosques de Abedul", "Las Islas del Alba", "La Tierra entre Ríos"],
    "tradicion": ["grecorromana", "nórdica", "celta", "norte de la península ibérica", "eslava", "japonesa",
                  "mesopotámica"],
})

QUERIES = {
    "SELECT, WHERE y ORDER BY: las criaturas hostiles, de más a menos peligrosa": """
        SELECT nombre, region, nivel_desafio
        FROM criaturas
        WHERE comportamiento = 'hostil'
        ORDER BY nivel_desafio DESC, nombre
        LIMIT 5""",
    "GROUP BY: cuántas criaturas hay en cada región y su nivel medio": """
        SELECT region, count(*) AS criaturas, round(avg(nivel_desafio), 1) AS nivel_medio
        FROM criaturas
        GROUP BY region
        ORDER BY nivel_medio DESC, region""",
    "JOIN: el nombre y la tradición de la región de cada criatura de tipo dragón o serpiente": """
        SELECT c.nombre, c.tipo, r.nombre_region, r.tradicion
        FROM criaturas AS c
        JOIN regiones AS r ON c.region = r.region
        WHERE c.tipo IN ('dragon', 'serpiente')
        ORDER BY c.nombre""",
}


def cards_table(folder: Path = CANON_DIR) -> pd.DataFrame:
    """Una fila por ficha, con los datos que usan las consultas."""
    rows: list[dict[str, Any]] = []
    for path in sorted(folder.glob("*.md")):
        if not path.name.startswith("_"):
            card = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])
            rows.append({"id": card["id"], "nombre": card["nombre"], "region": card["region"],
                         "tipo": card["tradicion"]["tipo"], "comportamiento": card["tradicion"]["comportamiento"],
                         "rasgos": card["tradicion"]["rasgos"], **card["juego"]})
    return pd.DataFrame(rows)


def run_query(sql: str, criaturas: pd.DataFrame, regiones: pd.DataFrame = REGIONS) -> pd.DataFrame:
    """Ejecuta una consulta sobre dos DataFrames, registrados como las tablas 'criaturas' y 'regiones'."""
    connection = duckdb.connect()  # una base en memoria: no hay servidor ni fichero
    connection.register("criaturas", criaturas)
    connection.register("regiones", regiones)
    return connection.execute(sql).df()


def flying_in_file(parquet: Path = CATALOG) -> list[str]:
    """DuckDB también consulta un fichero directamente, sin cargarlo antes: basta con su ruta."""
    sql = f"SELECT nombre FROM '{parquet.as_posix()}' WHERE list_contains(rasgos, 'vuelo') ORDER BY nombre"
    return [row[0] for row in duckdb.execute(sql).fetchall()]


if __name__ == "__main__":
    criaturas = cards_table()
    for title, sql in QUERIES.items():
        print(f"{title}\n{run_query(sql, criaturas).to_string(index=False)}\n")
    print("Directamente sobre el fichero catalogo.parquet: las criaturas que vuelan")
    print(flying_in_file())
