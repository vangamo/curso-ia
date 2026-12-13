import numpy as np
import pandas as pd

from probability import conditional_probability, probability, tradition_table


def test_distribution_adds_up_to_one():
    table = tradition_table()
    assert np.isclose(table["comportamiento"].value_counts(normalize=True).sum(), 1)


def test_canon_probabilities():
    table = tradition_table()
    hostile = table["comportamiento"] == "hostil"
    assert np.isclose(probability(hostile), 10 / 22)
    assert np.isclose(conditional_probability(hostile, table["region"] == "fiordos-grises"), 1 / 3)
    assert np.isclose(conditional_probability(hostile, table["tamano"] == "enorme"), 6 / 8)


def test_conditional_probability_is_not_symmetric():
    a = pd.Series([True, True, False, False])
    b = pd.Series([True, False, False, False])
    assert conditional_probability(b, a) == 0.5   # P(b | a)
    assert conditional_probability(a, b) == 1.0   # P(a | b)
