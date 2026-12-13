"""El canon de El Bestiario como una tabla de pandas.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/20-pandas-tablas-de-datos/canon_table.py
"""

from pathlib import Path
from typing import Any

import pandas as pd
import yaml

CANON_DIR = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "criaturas"


def read_cards(folder: Path = CANON_DIR) -> list[dict[str, Any]]:
    """Lee el frontmatter de todas las fichas, salvo la plantilla."""
    cards = []
    for path in sorted(folder.glob("*.md")):
        if not path.name.startswith("_"):
            _, frontmatter, _ = path.read_text(encoding="utf-8").split("---", 2)
            cards.append(yaml.safe_load(frontmatter))
    return cards


def canon_table(cards: list[dict[str, Any]]) -> pd.DataFrame:
    """Convierte las fichas en una tabla: una fila por criatura y una columna por dato."""
    rows = []
    for card in cards:
        rows.append(
            {
                "id": card["id"],
                "region": card["region"],
                "tipo": card["tradicion"]["tipo"],
                "tamano": card["tradicion"]["tamano"],
                "comportamiento": card["tradicion"]["comportamiento"],
                **card["juego"],  # fuerza, agilidad, astucia, resistencia, magia y nivel_desafio
            }
        )
    return pd.DataFrame(rows).set_index("id")


def level_by_region(table: pd.DataFrame) -> pd.DataFrame:
    """Número de criaturas y nivel de desafío medio y máximo de cada región, de mayor a menor media."""
    summary = table.groupby("region")["nivel_desafio"].agg(["count", "mean", "max"])
    return summary.sort_values("mean", ascending=False).round(1)


if __name__ == "__main__":
    table = canon_table(read_cards())
    print(table.head(), "\n")
    print("Criaturas hostiles con nivel de desafío 12 o más:")
    print(table[(table["comportamiento"] == "hostil") & (table["nivel_desafio"] >= 12)][["region", "nivel_desafio"]], "\n")
    print("Nivel de desafío por región:")
    print(level_by_region(table))
