from canon_table import canon_table, level_by_region, read_cards


def test_table_has_one_row_per_creature():
    table = canon_table(read_cards())
    assert len(table) == 22
    assert table.loc["hidra", "nivel_desafio"] == 16
    assert {"fuerza", "magia", "region"} <= set(table.columns)


def test_level_by_region_counts_every_creature():
    summary = level_by_region(canon_table(read_cards()))
    assert summary["count"].sum() == 22
    assert summary.loc["fiordos-grises", "count"] == 3
    # Ordenado de mayor a menor media
    assert list(summary["mean"]) == sorted(summary["mean"], reverse=True)
