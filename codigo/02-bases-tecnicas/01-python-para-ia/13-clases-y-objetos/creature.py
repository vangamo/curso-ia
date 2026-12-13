"""Una clase Creature para trabajar con las fichas del canon como objetos.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/13-clases-y-objetos/creature.py
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

CANON_DIR = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "criaturas"


@dataclass
class Creature:
    """Una criatura del canon, con los datos que más se usan de su ficha."""

    id: str
    name: str
    region: str
    behavior: str
    challenge_level: int
    traits: list[str] = field(default_factory=list)

    def is_hostile(self) -> bool:
        """Dice si la criatura ataca sin provocación."""
        return self.behavior == "hostil"

    def describe(self) -> str:
        """Devuelve una línea con el nombre, la región y el nivel de desafío."""
        return f"{self.name} ({self.region}), nivel {self.challenge_level}"


def creature_from_card(card: dict[str, Any]) -> Creature:
    """Convierte el diccionario de una ficha en un objeto Creature."""
    return Creature(
        id=card["id"],
        name=card["nombre"],
        region=card["region"],
        behavior=card["tradicion"]["comportamiento"],
        challenge_level=card["juego"]["nivel_desafio"],
        traits=card["tradicion"].get("rasgos", []),
    )


def load_creatures(folder: Path = CANON_DIR) -> list[Creature]:
    """Lee todas las fichas de la carpeta, salvo la plantilla, como objetos Creature."""
    creatures = []
    for path in sorted(folder.glob("*.md")):
        if path.name.startswith("_"):
            continue
        _, frontmatter, _ = path.read_text(encoding="utf-8").split("---", 2)
        creatures.append(creature_from_card(yaml.safe_load(frontmatter)))
    return creatures


if __name__ == "__main__":
    creatures = load_creatures()
    hostile = [c for c in creatures if c.is_hostile()]
    strongest = max(creatures, key=lambda c: c.challenge_level)
    print(f"{len(hostile)} de {len(creatures)} criaturas son hostiles.")
    print(f"La de mayor nivel: {strongest.describe()}")
    print(strongest)
