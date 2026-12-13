import numpy as np

from scaling import cosine_matrix, min_max, standardize


def test_min_max_puts_every_column_between_0_and_1():
    matrix = np.array([[1.0, 10], [5, 20], [3, 15]])
    scaled = min_max(matrix)
    assert scaled.min(axis=0).tolist() == [0, 0]
    assert scaled.max(axis=0).tolist() == [1, 1]


def test_standardized_columns_have_mean_0_and_deviation_1():
    matrix = np.array([[1.0, 10], [5, 20], [3, 15], [7, 11]])
    scaled = standardize(matrix)
    assert np.allclose(scaled.mean(axis=0), 0)
    assert np.allclose(scaled.std(axis=0), 1)


def test_cosine_matrix_has_ones_on_the_diagonal():
    sims = cosine_matrix(np.array([[1.0, 2], [3, 1], [0, 5]]))
    assert np.allclose(np.diag(sims), 1)
    assert np.allclose(sims, sims.T)
