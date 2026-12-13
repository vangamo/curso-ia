"""Distancia, producto escalar y similitud del coseno entre criaturas.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/02-matematicas-para-ia/04-similitud-del-coseno/similarity.py
"""

import numpy as np

from comun.canon import load_canon


def euclidean_distance(a: np.ndarray, b: np.ndarray) -> float:
    """La longitud del segmento que une los dos vectores."""
    return float(np.sqrt(((a - b) ** 2).sum()))


def dot(a: np.ndarray, b: np.ndarray) -> float:
    """El producto escalar: multiplica componente a componente y suma."""
    return float((a * b).sum())


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """El coseno del ángulo entre los dos vectores: 1 si apuntan igual, 0 si son perpendiculares."""
    return dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


if __name__ == "__main__":
    ids, matrix, _ = load_canon()
    creature = {name: matrix[i] for i, name in enumerate(ids)}
    for a, b in [("hidra", "cuelebre"), ("hidra", "trasgu")]:
        print(
            f"{a} y {b}: distancia {euclidean_distance(creature[a], creature[b]):.2f}, "
            f"producto escalar {dot(creature[a], creature[b]):.0f}, "
            f"coseno {cosine_similarity(creature[a], creature[b]):.3f}"
        )
    # Un trasgu "el doble de grande" apunta en la misma dirección que el trasgu
    double = creature["trasgu"] * 2
    print(f"trasgu y trasgu x 2: distancia {euclidean_distance(creature['trasgu'], double):.2f}, "
          f"coseno {cosine_similarity(creature['trasgu'], double):.3f}")
