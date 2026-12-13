"""Lectura del canon de El Bestiario para los programas del curso.

Lo que aprendiste a escribir en el Módulo 1 (lecciones 08 y 19), reunido en un
solo sitio para que los programas del Módulo 2 se centren en las matemáticas:

    from comun.canon import load_canon

    ids, matrix, cards = load_canon()   # matrix: una fila por criatura, una columna por atributo
"""

from pathlib import Path
from typing import Any

import numpy as np
import yaml

CANON_DIR = Path(__file__).resolve().parents[2] / "proyectos" / "el-bestiario" / "criaturas"

# Los cinco atributos de juego, en el orden de las columnas de la matriz
ATTRIBUTES = ["fuerza", "agilidad", "astucia", "resistencia", "magia"]


def read_cards(folder: Path = CANON_DIR) -> list[dict[str, Any]]:
    """Lee el frontmatter de todas las fichas, en orden alfabético, salvo la plantilla."""
    cards = []
    for path in sorted(folder.glob("*.md")):
        if not path.name.startswith("_"):
            _, frontmatter, _ = path.read_text(encoding="utf-8").split("---", 2)
            cards.append(yaml.safe_load(frontmatter))
    return cards


def load_canon(folder: Path = CANON_DIR) -> tuple[list[str], np.ndarray, list[dict[str, Any]]]:
    """Devuelve los identificadores, la matriz de atributos (como decimales) y las fichas."""
    cards = read_cards(folder)
    ids = [card["id"] for card in cards]
    matrix = np.array([[card["juego"][a] for a in ATTRIBUTES] for card in cards], dtype=float)
    return ids, matrix, cards


def challenge_levels(cards: list[dict[str, Any]]) -> np.ndarray:
    """El nivel de desafío de cada ficha, en el mismo orden que las filas de la matriz."""
    return np.array([card["juego"]["nivel_desafio"] for card in cards], dtype=float)
