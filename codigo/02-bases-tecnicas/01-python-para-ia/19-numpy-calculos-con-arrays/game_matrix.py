"""Los atributos de juego del canon como una matriz de NumPy.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/19-numpy-calculos-con-arrays/game_matrix.py
"""

import time
from pathlib import Path
from typing import Any

import numpy as np
import yaml

CANON_DIR = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "criaturas"
ATTRIBUTES = ["fuerza", "agilidad", "astucia", "resistencia", "magia"]


def read_cards(folder: Path = CANON_DIR) -> list[dict[str, Any]]:
    """Lee el frontmatter de todas las fichas, salvo la plantilla."""
    cards = []
    for path in sorted(folder.glob("*.md")):
        if not path.name.startswith("_"):
            _, frontmatter, _ = path.read_text(encoding="utf-8").split("---", 2)
            cards.append(yaml.safe_load(frontmatter))
    return cards


def game_matrix(cards: list[dict[str, Any]]) -> np.ndarray:
    """Devuelve una matriz con una fila por criatura y una columna por atributo de juego."""
    return np.array([[card["juego"][a] for a in ATTRIBUTES] for card in cards])


def base_levels(matrix: np.ndarray) -> np.ndarray:
    """La parte principal de la fórmula del nivel: la suma de los atributos por 0,3, para todas a la vez."""
    return matrix.sum(axis=1) * 0.3


def base_levels_with_loops(matrix: np.ndarray) -> list[float]:
    """Lo mismo que base_levels, pero con bucles de Python, para comparar."""
    levels = []
    for row in matrix.tolist():
        total = 0
        for value in row:
            total += value
        levels.append(total * 0.3)
    return levels


if __name__ == "__main__":
    cards = read_cards()
    matrix = game_matrix(cards)
    names = [card["id"] for card in cards]
    print(f"Forma de la matriz: {matrix.shape}")
    print("Media de cada atributo:", dict(zip(ATTRIBUTES, matrix.mean(axis=0).round(1).tolist())))
    print("Criatura más fuerte:", names[matrix[:, 0].argmax()])

    levels = base_levels(matrix)
    print("Niveles base de las tres primeras:", levels[:3].round(1).tolist())

    # Comparamos la velocidad con una matriz inventada de un millón de criaturas
    big = np.random.default_rng(0).integers(1, 11, size=(1_000_000, 5))
    start = time.perf_counter()
    base_levels_with_loops(big)
    loops = time.perf_counter() - start
    start = time.perf_counter()
    base_levels(big)
    vectorized = time.perf_counter() - start
    print(f"Un millón de criaturas: bucles {loops:.2f} s, NumPy {vectorized:.3f} s")
