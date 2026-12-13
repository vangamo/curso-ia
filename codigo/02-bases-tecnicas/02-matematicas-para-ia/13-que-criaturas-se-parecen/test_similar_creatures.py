import numpy as np

from comun.canon import load_canon
from similar_creatures import cosine_matrix, most_similar, shared_tradition, standardize


def test_most_similar_skips_itself_and_orders_by_similarity():
    ids = ["a", "b", "c"]
    sims = np.array([[1.0, 0.2, 0.9], [0.2, 1.0, 0.1], [0.9, 0.1, 1.0]])
    assert most_similar(ids, sims, "a", k=2) == [("c", 0.9), ("b", 0.2)]


def test_cuelebre_and_draugr_are_the_closest_pair():
    ids, matrix, _ = load_canon()
    sims = cosine_matrix(standardize(matrix))
    assert most_similar(ids, sims, "cuelebre", k=1)[0][0] == "draugr"
    assert most_similar(ids, sims, "draugr", k=1)[0][0] == "cuelebre"


def test_shared_tradition():
    hydra = {"region": "islas-aureas", "tradicion": {"tipo": "serpiente", "comportamiento": "hostil"}}
    basilisk = {"region": "islas-aureas", "tradicion": {"tipo": "serpiente", "comportamiento": "hostil"}}
    trasgu = {"region": "branas", "tradicion": {"tipo": "espiritu", "comportamiento": "travieso"}}
    assert shared_tradition(hydra, basilisk) == ["tipo", "región", "comportamiento"]
    assert shared_tradition(hydra, trasgu) == []
