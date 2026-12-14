"""La actividad diaria por región con DuckDB, en un solo proceso (Parte III, Módulo 2, lección 11).

Mide el tiempo y la memoria máxima del proceso al leer los registros en JSON Lines comprimidos y, si
existe, el Parquet de la lección 06. Desde codigo/:

    uv run python 03-datos/02-big-data-hadoop-y-spark/11-cuando-no-usar-spark/medida_duckdb.py

Compara la última línea de cada medida con la de medida_spark.py: si coinciden, los dos motores dan el
mismo resultado.
"""

import argparse
import re
import time
from pathlib import Path

import duckdb
import psutil
from actividad import DAILY_ACTIVITY_SQL, fingerprint, machine

from comun.formato import es
from comun.partidas import EVENT_SCHEMA, EVENTS_DIR, LOGS_DIR

DUCKDB_TYPES = {"STRING": "VARCHAR", "INT": "INTEGER", "TIMESTAMP": "TIMESTAMP"}


def json_columns() -> dict[str, str]:
    """El esquema de los eventos (el de Spark) con los tipos de DuckDB."""
    return {name: DUCKDB_TYPES[kind] for name, kind in re.findall(r"(\w+) (\w+)", EVENT_SCHEMA)}


def events_from_json(logs_dir: Path) -> str:
    columns = ", ".join(f"{name}: '{kind}'" for name, kind in json_columns().items())
    # ignore_errors: las líneas cortadas no son JSON válido y se saltan
    return (
        f"read_json('{logs_dir.as_posix()}/*/*.jsonl.gz', columns = {{{columns}}}, "
        "format = 'newline_delimited', hive_partitioning = true, ignore_errors = true)"
    )


def events_from_parquet(events_dir: Path) -> str:
    return f"read_parquet('{events_dir.as_posix()}/*/*.parquet', hive_partitioning = true)"


def daily_activity(connection: duckdb.DuckDBPyConnection, source: str) -> list[tuple]:
    """Ejecuta la consulta sobre la fuente indicada (una llamada a read_json o read_parquet)."""
    connection.execute(f"CREATE OR REPLACE VIEW eventos AS SELECT * FROM {source}")
    return connection.execute(DAILY_ACTIVITY_SQL).fetchall()


def peak_memory_mb() -> float:
    """La memoria máxima que ha usado este proceso hasta ahora, en MB."""
    info = psutil.Process().memory_info()
    peak = getattr(info, "peak_wset", None)  # Windows
    if peak is None:
        import resource  # Linux y macOS

        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if psutil.MACOS else 1024)
    return peak / 1024 / 1024


def main() -> None:
    parser = argparse.ArgumentParser(description="La actividad diaria por región con DuckDB.")
    parser.add_argument("--formato", choices=["json", "parquet"], default="json")
    parser.add_argument("--memoria", default="2GB",
                        help="límite de memoria de DuckDB; sin él, usa hasta el 80 %% de la RAM del equipo")
    args = parser.parse_args()

    print(f"DuckDB {duckdb.__version__}, límite de memoria {args.memoria}; {machine()}")
    source = events_from_json(LOGS_DIR) if args.formato == "json" else events_from_parquet(EVENTS_DIR)
    connection = duckdb.connect()
    # Con un límite, DuckDB escribe en disco lo que no le cabe en lugar de pedir más memoria. Spark
    # tiene el suyo (1,5 GB para el driver): así se comparan en las mismas condiciones
    connection.execute(f"SET memory_limit = '{args.memoria}'")
    start = time.perf_counter()
    rows = daily_activity(connection, source)
    print(f"{args.formato}: {es(time.perf_counter() - start, 1)} s, memoria máxima del proceso {es(peak_memory_mb())} MB")
    print(fingerprint(rows))


if __name__ == "__main__":
    main()
