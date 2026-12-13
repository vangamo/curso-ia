import numpy as np

from game_matrix import base_levels, base_levels_with_loops, game_matrix, read_cards


def test_matrix_has_one_row_per_creature_and_five_columns():
    assert game_matrix(read_cards()).shape == (22, 5)


def test_base_level_of_the_hydra():
    hydra = [card for card in read_cards() if card["id"] == "hidra"]
    # Los decimales no son exactos: se comparan con np.isclose, no con ==
    assert np.isclose(base_levels(game_matrix(hydra))[0], 9.3)


def test_loops_and_numpy_give_the_same_result():
    matrix = np.array([[1, 2, 3, 4, 5], [10, 10, 10, 10, 10]])
    assert np.allclose(base_levels(matrix), base_levels_with_loops(matrix))
