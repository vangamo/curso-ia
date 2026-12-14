import numpy as np
import pandas as pd
import psycopg
import pytest

from warehouse_postgres import CATALOG, CONNECTION, catalog_rows, load_catalog, run_queries, to_python


def test_values_are_converted_to_what_psycopg_can_send():
    assert to_python(np.array(["vuelo", "veneno"], dtype=object)) == ["vuelo", "veneno"]
    assert to_python(np.int64(7)) == 7 and type(to_python(np.int64(7))) is int
    assert to_python(pd.NA) is None and to_python(float("nan")) is None
    assert to_python("Cuélebre") == "Cuélebre"


def test_every_row_of_the_catalog_becomes_a_tuple():
    rows = catalog_rows(pd.read_parquet(CATALOG))
    assert len(rows) == 22 and len(rows[0]) == 22
    assert isinstance(rows[0][4], list)  # fuentes


@pytest.mark.servicio
def test_load_and_query_in_postgres():
    """Necesita PostgreSQL en marcha: docker compose up -d en la carpeta de esta lección."""
    with psycopg.connect(CONNECTION) as connection:
        assert load_catalog(connection, pd.read_parquet(CATALOG)) == 22
        results = run_queries(connection)
    by_region = results["Criaturas y nivel medio por región"]
    assert len(by_region) == 7 and by_region["criaturas"].sum() == 22
    assert results["Las cinco criaturas hostiles más peligrosas"]["nombre"].iloc[0] == "Hidra"
    assert list(results["Criaturas que vuelan"]["nombre"]) == ["Anzû", "Cuélebre", "Harpías"]
