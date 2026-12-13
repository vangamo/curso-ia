import numpy as np

from similarity import cosine_similarity, dot, euclidean_distance


def test_distance_of_a_right_triangle():
    assert euclidean_distance(np.array([0, 0]), np.array([3, 4])) == 5


def test_dot_product_matches_numpy():
    a, b = np.array([9, 4, 3, 10, 5]), np.array([9, 5, 5, 9, 5])
    assert dot(a, b) == a @ b == 231


def test_cosine_ignores_size_and_detects_perpendicular_vectors():
    a = np.array([2.0, 8, 6, 3, 5])
    assert np.isclose(cosine_similarity(a, a * 2), 1)
    assert np.isclose(cosine_similarity(np.array([1, 0]), np.array([0, 1])), 0)
    assert np.isclose(cosine_similarity(np.array([1, 2]), np.array([-1, -2])), -1)
