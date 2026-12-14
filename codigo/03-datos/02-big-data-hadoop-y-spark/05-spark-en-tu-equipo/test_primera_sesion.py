"""Pruebas de la primera sesión. Solo se ejecutan dentro del contenedor de Spark."""

from datetime import date

import pytest

pytest.importorskip("pyspark")

from primera_sesion import day_path, events_by_type  # noqa: E402

from comun.partidas import write_logs  # noqa: E402


def test_events_by_type_counts_each_kind(spark, tmp_path):
    day = date(2024, 7, 13)
    write_logs(tmp_path, scale=0.002, start=day, end=day)
    rows = {row["tipo_evento"]: row["count"] for row in events_by_type(spark, day_path(tmp_path, day)).collect()}
    assert set(rows) >= {"inicio_partida", "encuentro", "fin_partida"}
    # Cada partida tiene un inicio y un fin, y casi siempre más de un encuentro
    assert rows["encuentro"] > rows["inicio_partida"]
