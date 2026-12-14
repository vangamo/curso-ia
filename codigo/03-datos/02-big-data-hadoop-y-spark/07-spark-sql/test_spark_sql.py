"""Pruebas de Spark SQL de la lección 07. Solo se ejecutan dentro del contenedor de Spark."""

from datetime import date

import pytest

pytest.importorskip("pyspark")

from spark_sql import (  # noqa: E402
    DAILY_RUNNING_TOTAL_SQL,
    GAMES_BY_REGION_SQL,
    TOP_CREATURES_SQL,
    games_by_region,
    register_views,
)

from comun.eventos_spark import clean_events, read_catalog, read_clean_events, read_events, with_month  # noqa: E402
from comun.partidas import write_logs  # noqa: E402


@pytest.fixture(scope="module")
def events(spark, tmp_path_factory):
    out = tmp_path_factory.mktemp("registros")
    write_logs(out, scale=0.002, start=date(2024, 7, 1), end=date(2024, 7, 3))
    # Como en la lección: los eventos limpios, guardados en Parquet y leídos de allí
    with_month(clean_events(read_events(spark, out))).write.partitionBy("mes").parquet(str(out / "eventos"))
    events = read_clean_events(spark, out / "eventos")
    register_views(spark, events, read_catalog(spark))
    return events


def test_sql_and_dataframes_give_the_same_plan_and_rows(spark, events):
    with_sql = spark.sql(GAMES_BY_REGION_SQL)
    with_dataframes = games_by_region(events)
    assert with_sql.sameSemantics(with_dataframes)
    assert with_sql.collect() == with_dataframes.collect()


def test_top_creatures_keeps_at_most_three_per_region(spark, events):
    rows = spark.sql(TOP_CREATURES_SQL).collect()
    by_region = {}
    for row in rows:
        by_region.setdefault(row["region"], []).append(row)
    assert by_region
    for region_rows in by_region.values():
        # Con empates, RANK puede dar más de tres filas con puesto 3 o menos; aquí no debería
        assert all(row["puesto"] <= 3 for row in region_rows)
        counts = [row["encuentros"] for row in region_rows]
        assert counts == sorted(counts, reverse=True)


def test_running_total_adds_up(spark, events):
    rows = spark.sql(DAILY_RUNNING_TOTAL_SQL).collect()
    assert [row["fecha"] for row in rows] == [date(2024, 7, 1), date(2024, 7, 2), date(2024, 7, 3)]
    total = 0
    for row in rows:
        total += row["partidas"]
        assert row["acumulado"] == total
