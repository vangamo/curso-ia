from random_encounters import encounters_numpy, encounters_random

IDS = ["hidra", "kappa", "trasgu", "zmey", "nue"]


def test_same_seed_gives_same_encounters():
    assert encounters_random(IDS, 10, seed=42) == encounters_random(IDS, 10, seed=42)
    assert encounters_numpy(IDS, 10, seed=42) == encounters_numpy(IDS, 10, seed=42)


def test_different_seeds_give_different_encounters():
    assert encounters_random(IDS, 10, seed=1) != encounters_random(IDS, 10, seed=2)


def test_without_seed_results_vary():
    # Sin semilla, veinte sorteos de diez no salen todos iguales
    results = {tuple(encounters_numpy(IDS, 10)) for _ in range(20)}
    assert len(results) > 1


def test_random_and_numpy_are_different_generators():
    # La misma semilla no da el mismo resultado en dos generadores distintos
    assert encounters_random(IDS, 10, seed=42) != encounters_numpy(IDS, 10, seed=42)
