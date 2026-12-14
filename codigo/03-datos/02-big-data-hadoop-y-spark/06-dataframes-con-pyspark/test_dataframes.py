"""Pruebas de los DataFrames de la lección 06. Solo se ejecutan dentro del contenedor de Spark."""

import gzip
import json
from datetime import date

import pytest

pytest.importorskip("pyspark")

from dataframes import balance_udf, creature_stats, encounters, write_parquet  # noqa: E402
from pyspark.sql import functions as F  # noqa: E402

from comun.eventos_spark import clean_events, read_catalog, read_events  # noqa: E402
from comun.partidas import write_logs  # noqa: E402


@pytest.fixture(scope="module")
def logs(tmp_path_factory):
    out = tmp_path_factory.mktemp("registros")
    write_logs(out, scale=0.002, start=date(2024, 7, 1), end=date(2024, 7, 4))
    return out


def read_lines(logs, day):
    with gzip.open(logs / f"fecha={day}" / "eventos.jsonl.gz", "rt", encoding="utf-8") as f:
        return f.read().splitlines()


def test_read_events_filters_by_date(spark, logs):
    events = read_events(spark, logs, start=date(2024, 7, 2), end=date(2024, 7, 3))
    days = {row["fecha"] for row in events.select("fecha").distinct().collect()}
    assert days == {date(2024, 7, 2), date(2024, 7, 3)}
    expected = sum(len(read_lines(logs, d)) for d in ("2024-07-02", "2024-07-03"))
    assert events.count() == expected


def test_clean_events_drops_broken_and_repeated_lines(spark, logs):
    lines = [line for d in ("2024-07-01", "2024-07-02", "2024-07-03", "2024-07-04") for line in read_lines(logs, d)]
    ids = set()
    for line in lines:
        try:
            ids.add(json.loads(line)["evento_id"])
        except (json.JSONDecodeError, KeyError):
            pass  # línea cortada
    assert clean_events(read_events(spark, logs)).count() == len(ids)


def test_creature_stats_match_python(spark, logs):
    clean = clean_events(read_events(spark, logs))
    rows = creature_stats(encounters(clean), read_catalog(spark)).collect()
    total = clean.where(F.col("tipo_evento") == "encuentro").count()
    assert sum(row["encuentros"] for row in rows) == total
    assert all(0 <= row["tasa_victoria"] <= 1 for row in rows)
    assert {row["nombre"] for row in rows} <= {row["nombre"] for row in read_catalog(spark).collect()}


def test_udf_gives_the_same_as_spark_functions(spark, logs):
    data = encounters(clean_events(read_events(spark, logs)))
    builtin = data.agg(F.sum("balance_dano")).first()[0]
    udf = data.agg(F.sum(balance_udf("dano_infligido", "dano_recibido"))).first()[0]
    assert builtin == udf


def test_write_parquet_makes_one_file_per_month(spark, logs, tmp_path):
    clean = clean_events(read_events(spark, logs))
    write_parquet(clean, tmp_path / "eventos")
    files = sorted(path.relative_to(tmp_path / "eventos").parent.name for path in (tmp_path / "eventos").rglob("*.parquet"))
    assert files == ["mes=2024-07"]
    assert spark.read.parquet(str(tmp_path / "eventos")).count() == clean.count()
