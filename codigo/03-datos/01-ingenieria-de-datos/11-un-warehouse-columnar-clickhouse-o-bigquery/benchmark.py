"""Camino A: la misma consulta analítica en PostgreSQL (filas) y en ClickHouse (columnas).

Con 22 criaturas no se nota ninguna diferencia, así que este programa genera millones de
avistamientos inventados, los carga en los dos motores y mide cuánto tarda cada uno en resumirlos.

Necesita los dos en marcha: docker compose up -d en la carpeta de esta lección (ClickHouse) y en la
de la lección 10 (PostgreSQL). Después, desde codigo/:

    uv run python 03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/benchmark.py
"""

import io
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd
import psycopg

from warehouse_clickhouse import CATALOG, connect

ROWS = 5_000_000
# La consulta que se mide: lee solo 2 de las 5 columnas de todas las filas
QUERY = """SELECT region, count(*) AS avistamientos, avg(peligro) AS peligro_medio
           FROM avistamientos GROUP BY region ORDER BY region"""
POSTGRES = (f"host=localhost port={os.environ.get('POSTGRES_PORT', '5432')} "
            "dbname=bestiario user=bestiario password=bestiario")


def generate_sightings(rows: int = ROWS, seed: int = 42) -> pd.DataFrame:
    """Avistamientos inventados de las criaturas del catálogo: siempre los mismos para la misma semilla."""
    catalog = pd.read_parquet(CATALOG, columns=["id", "region"])
    rng = np.random.default_rng(seed)
    creature = rng.integers(0, len(catalog), rows)
    return pd.DataFrame({
        "fecha": pd.Timestamp("2020-01-01") + pd.to_timedelta(rng.integers(0, 7 * 365, rows), unit="D"),
        "criatura": catalog["id"].to_numpy()[creature],
        "region": catalog["region"].to_numpy()[creature],
        "peligro": rng.integers(1, 11, rows).astype("int16"),
        "testigos": rng.integers(1, 51, rows).astype("int16"),
    })


def timed(function) -> float:
    """Ejecuta la función tres veces y devuelve el mejor tiempo, en segundos."""
    times = []
    for _ in range(3):
        start = time.perf_counter()
        function()
        times.append(time.perf_counter() - start)
    return min(times)


def load_clickhouse(sightings: pd.DataFrame) -> None:
    client = connect()
    client.command("DROP TABLE IF EXISTS avistamientos")
    client.command("""CREATE TABLE avistamientos (fecha Date, criatura String, region String,
                      peligro Int16, testigos Int16) ENGINE = MergeTree ORDER BY (region, fecha)""")
    client.insert_df("avistamientos", sightings)


def load_postgres(sightings: pd.DataFrame) -> None:
    with psycopg.connect(POSTGRES) as connection, connection.cursor() as cursor:
        cursor.execute("DROP TABLE IF EXISTS avistamientos")
        cursor.execute("""CREATE TABLE avistamientos (fecha date, criatura text, region text,
                          peligro smallint, testigos smallint)""")
        buffer = io.StringIO()
        sightings.to_csv(buffer, index=False, header=False)
        buffer.seek(0)
        with cursor.copy("COPY avistamientos FROM STDIN WITH (FORMAT csv)") as copy:
            while chunk := buffer.read(1 << 20):
                copy.write(chunk)
        connection.commit()


def table_sizes() -> tuple[int, int]:
    """Lo que ocupa la tabla en disco en cada motor, en bytes."""
    clickhouse = connect().command(
        "SELECT sum(bytes_on_disk) FROM system.parts WHERE table = 'avistamientos' AND active")
    with psycopg.connect(POSTGRES) as connection:
        postgres = connection.execute("SELECT pg_total_relation_size('avistamientos')").fetchone()[0]
    return int(clickhouse), int(postgres)


def main() -> None:
    print(f"Generando {ROWS:,} avistamientos...".replace(",", "."))
    sightings = generate_sightings()
    client = connect()
    start = time.perf_counter(); load_clickhouse(sightings); load_ch = time.perf_counter() - start
    start = time.perf_counter(); load_postgres(sightings); load_pg = time.perf_counter() - start

    with psycopg.connect(POSTGRES) as connection:
        query_pg = timed(lambda: connection.execute(QUERY).fetchall())
    query_ch = timed(lambda: client.query(QUERY).result_rows)
    size_ch, size_pg = table_sizes()

    print(f"{'':12}{'carga':>10}{'consulta':>12}{'en disco':>12}")
    print(f"{'PostgreSQL':12}{load_pg:>9.1f}s{query_pg:>11.3f}s{size_pg / 1e6:>9.0f} MB")
    print(f"{'ClickHouse':12}{load_ch:>9.1f}s{query_ch:>11.3f}s{size_ch / 1e6:>9.0f} MB")
    print(f"\nLa consulta, {query_pg / query_ch:.0f} veces más rápida en ClickHouse")


if __name__ == "__main__":
    main()
