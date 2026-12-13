"""Escalar los atributos antes de comparar: normalización mín-máx y estandarización.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/02-matematicas-para-ia/06-escalar-los-datos-antes-de-comparar/scaling.py
"""

import numpy as np

from comun.canon import ATTRIBUTES, challenge_levels, load_canon


def min_max(matrix: np.ndarray) -> np.ndarray:
    """Lleva cada columna al rango de 0 a 1: el mínimo pasa a 0 y el máximo a 1."""
    low, high = matrix.min(axis=0), matrix.max(axis=0)
    return (matrix - low) / (high - low)


def standardize(matrix: np.ndarray) -> np.ndarray:
    """Resta a cada columna su media y la divide por su desviación típica."""
    return (matrix - matrix.mean(axis=0)) / matrix.std(axis=0)


def cosine_matrix(matrix: np.ndarray) -> np.ndarray:
    """La similitud del coseno entre todas las filas, en una matriz cuadrada."""
    unit = matrix / np.linalg.norm(matrix, axis=1, keepdims=True)
    return unit @ unit.T


if __name__ == "__main__":
    ids, matrix, cards = load_canon()
    # Las escalas: los atributos van de 1 a 10 y el nivel de desafío, de 1 a 20
    with_level = np.column_stack([matrix, challenge_levels(cards)])
    print("Columnas:", ATTRIBUTES + ["nivel_desafio"])
    print("Hidra sin escalar:     ", with_level[ids.index("hidra")])
    print("Hidra con mín-máx:     ", min_max(with_level)[ids.index("hidra")].round(2))
    print("Hidra estandarizada:   ", standardize(with_level)[ids.index("hidra")].round(2))

    # El efecto en la similitud del coseno de los atributos de juego
    h, t = ids.index("hidra"), ids.index("trasgu")
    for name, data in [("sin escalar", matrix), ("mín-máx", min_max(matrix)), ("estandarizados", standardize(matrix))]:
        sims = cosine_matrix(data)
        others = sims[~np.eye(len(ids), dtype=bool)]
        print(f"{name:15} hidra-trasgu {sims[h, t]:6.3f}   todas las parejas entre {others.min():6.3f} y {others.max():.3f}")
