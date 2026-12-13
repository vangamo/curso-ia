from collections import Counter

import numpy as np

from softmax import SCORES, WORDS, sample, softmax


def test_softmax_gives_a_distribution_in_the_same_order():
    probabilities = softmax(SCORES)
    assert np.isclose(probabilities.sum(), 1)
    assert (probabilities > 0).all()
    assert probabilities.argmax() == SCORES.argmax()


def test_adding_the_same_amount_to_every_score_changes_nothing():
    assert np.allclose(softmax(SCORES), softmax(SCORES + 100))


def test_large_scores_do_not_overflow():
    assert np.allclose(softmax(np.array([1000.0, 1000.0])), [0.5, 0.5])


def test_temperature_sharpens_or_flattens():
    assert softmax(SCORES, 0.5)[0] > softmax(SCORES)[0] > softmax(SCORES, 2.0)[0]


def test_sampling_follows_the_probabilities():
    rng = np.random.default_rng(seed=1)
    counts = Counter(sample(WORDS, softmax(SCORES), rng) for _ in range(5000))
    assert 0.70 < counts["mirada"] / 5000 < 0.80
