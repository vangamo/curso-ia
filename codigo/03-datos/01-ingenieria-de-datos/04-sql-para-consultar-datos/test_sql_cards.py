from sql_cards import QUERIES, cards_table, flying_in_file, run_query


def test_the_canon_has_22_creatures_in_7_regions():
    table = cards_table()
    assert len(table) == 22
    assert table["region"].nunique() == 7


def test_group_by_gives_one_row_per_region():
    result = run_query(QUERIES["GROUP BY: cuántas criaturas hay en cada región y su nivel medio"], cards_table())
    assert len(result) == 7
    assert result["criaturas"].sum() == 22
    assert result.iloc[0].to_dict() == {"region": "islas-aureas", "criaturas": 4, "nivel_medio": 12.3}


def test_join_adds_the_region_name():
    sql = QUERIES["JOIN: el nombre y la tradición de la región de cada criatura de tipo dragón o serpiente"]
    result = run_query(sql, cards_table())
    assert dict(zip(result["nombre"], result["nombre_region"]))["Cuélebre"] == "Las Brañas"


def test_duckdb_reads_the_parquet_file_directly():
    assert flying_in_file() == ["Anzû", "Cuélebre", "Harpías"]
