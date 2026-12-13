from comun.canon import ATTRIBUTES, challenge_levels, load_canon


def test_canon_has_22_creatures_with_five_attributes():
    ids, matrix, cards = load_canon()
    assert len(ids) == len(cards) == 22
    assert matrix.shape == (22, len(ATTRIBUTES))


def test_rows_follow_the_ids():
    ids, matrix, cards = load_canon()
    assert matrix[ids.index("hidra")].tolist() == [9, 4, 3, 10, 5]
    assert challenge_levels(cards)[ids.index("hidra")] == 16
