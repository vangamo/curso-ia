"""Práctica: qué criaturas del canon se parecen más, según sus atributos de juego.

1. Representa cada criatura como un vector de cinco atributos.
2. Estandariza los atributos.
3. Calcula la similitud del coseno entre todas.
4. Obtiene las más parecidas a cada una.
5. Compara el resultado con la tradición: ¿comparten tipo, región o comportamiento?

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/02-matematicas-para-ia/13-que-criaturas-se-parecen/similar_creatures.py
    uv run python 02-bases-tecnicas/02-matematicas-para-ia/13-que-criaturas-se-parecen/similar_creatures.py hidra
"""

import sys
from typing import Any

import numpy as np

from comun.canon import load_canon


def standardize(matrix: np.ndarray) -> np.ndarray:
    """Resta a cada columna su media y la divide por su desviación típica."""
    return (matrix - matrix.mean(axis=0)) / matrix.std(axis=0)


def cosine_matrix(matrix: np.ndarray) -> np.ndarray:
    """La similitud del coseno entre todas las filas, en una matriz cuadrada."""
    unit = matrix / np.linalg.norm(matrix, axis=1, keepdims=True)
    return unit @ unit.T


def most_similar(ids: list[str], similarities: np.ndarray, creature: str, k: int = 3) -> list[tuple[str, float]]:
    """Las k criaturas más parecidas a una, de más a menos, sin contarse a sí misma."""
    row = similarities[ids.index(creature)]
    order = [i for i in np.argsort(row)[::-1] if ids[i] != creature]
    return [(ids[i], float(row[i])) for i in order[:k]]


def shared_tradition(card_a: dict[str, Any], card_b: dict[str, Any]) -> list[str]:
    """Qué datos de la tradición comparten dos fichas: tipo, región o comportamiento."""
    shared = []
    if card_a["tradicion"]["tipo"] == card_b["tradicion"]["tipo"]:
        shared.append("tipo")
    if card_a["region"] == card_b["region"]:
        shared.append("región")
    if card_a["tradicion"]["comportamiento"] == card_b["tradicion"]["comportamiento"]:
        shared.append("comportamiento")
    return shared


if __name__ == "__main__":
    ids, matrix, cards = load_canon()
    by_id = {card["id"]: card for card in cards}
    similarities = cosine_matrix(standardize(matrix))

    chosen = sys.argv[1:] or ids
    with_something_shared = 0
    for creature in chosen:
        neighbours = most_similar(ids, similarities, creature)
        text = ", ".join(f"{other} ({sim:.2f})" for other, sim in neighbours)
        first, _ = neighbours[0]
        shared = shared_tradition(by_id[creature], by_id[first])
        with_something_shared += bool(shared)
        print(f"{creature:11} -> {text}   | con {first}: {', '.join(shared) or 'nada en común'}")

    print(f"\nLa más parecida comparte tipo, región o comportamiento en {with_something_shared} de {len(chosen)} casos")
