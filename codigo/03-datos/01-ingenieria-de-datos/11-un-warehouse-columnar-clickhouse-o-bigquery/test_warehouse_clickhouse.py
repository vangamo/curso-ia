import pandas as pd
import pytest

from benchmark import generate_sightings
from warehouse_clickhouse import CATALOG, QUERIES, connect, load_catalog, run_queries


def test_the_sightings_are_always_the_same_and_use_the_catalog():
    first, second = generate_sightings(1000), generate_sightings(1000)
    pd.testing.assert_frame_equal(first, second)
    catalog = pd.read_parquet(CATALOG, columns=["id", "region"])
    pairs = set(zip(catalog["id"], catalog["region"]))
    assert set(zip(first["criatura"], first["region"])) <= pairs
    assert first["peligro"].between(1, 10).all()


def test_the_list_query_uses_the_clickhouse_function():
    assert "has(rasgos, 'vuelo')" in QUERIES["Criaturas que vuelan"]


@pytest.mark.servicio
def test_load_and_query_in_clickhouse():
    """Necesita ClickHouse en marcha: docker compose up -d en la carpeta de esta lección."""
    client = connect()
    assert load_catalog(client) == 22
    results = run_queries(client)
    by_region = results["Criaturas y nivel medio por región"].set_index("region")
    assert by_region["criaturas"].sum() == 22
    # La media de las Islas Áureas es 12,25: ClickHouse redondea los empates al par (12,2)
    assert by_region.loc["islas-aureas", "nivel_medio"] == 12.2
    assert list(results["Criaturas que vuelan"]["nombre"]) == ["Anzû", "Cuélebre", "Harpías"]
