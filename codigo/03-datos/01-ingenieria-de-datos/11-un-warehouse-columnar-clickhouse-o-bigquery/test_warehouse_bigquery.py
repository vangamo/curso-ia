"""Pruebas sin red del camino B. El cliente de BigQuery está en un grupo aparte; si no lo tienes,
estas pruebas se saltan. Para ejecutarlas: uv run --group bigquery pytest <esta carpeta>"""

import pytest

pytest.importorskip("google.cloud.bigquery", reason="instala el grupo bigquery: uv sync --group bigquery")

from warehouse_bigquery import QUERIES, connect  # noqa: E402


def test_the_same_three_queries_as_the_other_engines():
    assert list(QUERIES) == ["Criaturas y nivel medio por región",
                             "Las cinco criaturas hostiles más peligrosas", "Criaturas que vuelan"]
    assert "'vuelo' IN UNNEST(rasgos)" in QUERIES["Criaturas que vuelan"]


def test_it_asks_for_the_project(monkeypatch):
    monkeypatch.delenv("BIGQUERY_PROJECT", raising=False)
    with pytest.raises(SystemExit, match="BIGQUERY_PROJECT"):
        connect()
