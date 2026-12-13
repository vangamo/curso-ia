import numpy as np
import pandas as pd

from describe_canon import game_table, summary


def test_summary_of_a_small_table():
    table = pd.DataFrame({"x": [1, 2, 3, 10]})
    row = summary(table).loc["x"]
    assert row["mean"] == 4 and row["median"] == 2.5


def test_strength_and_endurance_go_together_in_the_canon():
    table = game_table()
    assert table["fuerza"].corr(table["resistencia"]) > 0.9


def test_correlation_of_a_column_with_itself_is_one():
    table = game_table()
    assert np.allclose(np.diag(table.corr()), 1)
