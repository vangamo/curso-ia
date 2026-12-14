"""Pruebas de la lectura de eventos con Spark. Solo se ejecutan dentro del contenedor de Spark."""

from datetime import date

import pytest

pytest.importorskip("pyspark")

from comun.eventos_spark import read_clean_events, with_month  # noqa: E402


def test_read_clean_events_explains_what_to_run_when_missing(spark, tmp_path):
    with pytest.raises(FileNotFoundError, match="lección 06"):
        read_clean_events(spark, tmp_path / "no-existe")


def test_read_clean_events_filters_by_date(spark, tmp_path):
    rows = [("E1", date(2024, 6, 30)), ("E2", date(2024, 7, 1)), ("E3", date(2024, 7, 2)), ("E4", date(2024, 8, 1))]
    events = with_month(spark.createDataFrame(rows, "evento_id STRING, fecha DATE"))
    events.write.partitionBy("mes").parquet(str(tmp_path / "e"))
    events = read_clean_events(spark, tmp_path / "e", start=date(2024, 7, 1), end=date(2024, 7, 1))
    assert [row["evento_id"] for row in events.collect()] == ["E2"]
    # El filtro por mes deja fuera las carpetas de junio y agosto antes de leer
    plan = events._jdf.queryExecution().executedPlan().toString()
    assert "PartitionFilters" in plan and "mes" in plan
