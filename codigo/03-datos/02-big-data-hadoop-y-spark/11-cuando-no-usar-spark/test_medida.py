"""Pruebas de la medida de la lección 11: DuckDB y Spark dan lo mismo que Python, con pocos datos.

Las de DuckDB se ejecutan con `uv run pytest`; las de Spark, solo dentro del contenedor de Spark.
"""

import gzip
import json
from collections import defaultdict
from datetime import date

import pytest
from actividad import fingerprint

from comun.partidas import write_logs


@pytest.fixture(scope="module")
def logs(tmp_path_factory):
    out = tmp_path_factory.mktemp("registros")
    write_logs(out, scale=0.002, start=date(2024, 7, 1), end=date(2024, 7, 3))
    return out


def python_daily_activity(logs_dir):
    """La misma consulta, en Python, para comparar."""
    seen, groups = set(), defaultdict(set)
    counts = defaultdict(lambda: [0, 0, 0])
    for path in sorted(logs_dir.glob("fecha=*/eventos.jsonl.gz")):
        day = date.fromisoformat(path.parent.name.removeprefix("fecha="))
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue  # línea cortada
                key = (day, event["region"])
                groups[key].add(event["grupo_id"])
                if event["evento_id"] in seen:
                    continue
                seen.add(event["evento_id"])
                counts[key][0] += event["tipo_evento"] == "inicio_partida"
                counts[key][1] += event["tipo_evento"] == "encuentro"
                counts[key][2] += event.get("resultado") == "victoria"
    return [(day, region, *counts[(day, region)], len(groups[(day, region)])) for day, region in sorted(counts)]


def test_duckdb_matches_python(logs, tmp_path):
    duckdb = pytest.importorskip("duckdb")
    from medida_duckdb import daily_activity, events_from_json

    rows = daily_activity(duckdb.connect(), events_from_json(logs))
    assert fingerprint(rows) == fingerprint(python_daily_activity(logs))


def test_spark_matches_python(spark, logs):
    from medida_spark import daily_activity

    from comun.eventos_spark import read_events

    rows = daily_activity(spark, read_events(spark, logs))
    assert fingerprint(rows) == fingerprint(python_daily_activity(logs))
