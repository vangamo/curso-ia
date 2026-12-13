"""Lee todas las fichas del canon de El Bestiario y guarda un resumen por región en JSON.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/08-leer-y-escribir-ficheros/read_canon.py
"""

import json
from pathlib import Path
from typing import Any

import yaml

# Este fichero está en codigo/02-bases-tecnicas/01-python-para-ia/08-.../read_canon.py.
# Subiendo cuatro carpetas llegamos a la raíz del curso, donde está proyectos/.
CANON_DIR = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "criaturas"
SUMMARY_PATH = Path(__file__).parent / "summary.json"


def read_card(path: Path) -> dict[str, Any]:
    """Lee el frontmatter YAML de una ficha y lo devuelve como diccionario."""
    text = path.read_text(encoding="utf-8")
    # La ficha empieza con "---", el frontmatter y otra línea "---"; después va el texto.
    _, frontmatter, _ = text.split("---", 2)
    return yaml.safe_load(frontmatter)


def read_canon(folder: Path = CANON_DIR) -> list[dict[str, Any]]:
    """Lee todas las fichas de la carpeta, salvo la plantilla, ordenadas por nombre de fichero."""
    cards = []
    for path in sorted(folder.glob("*.md")):
        if path.name.startswith("_"):  # _plantilla.md no es una criatura
            continue
        cards.append(read_card(path))
    return cards


def summarize_by_region(cards: list[dict[str, Any]]) -> dict[str, list[str]]:
    """Agrupa los identificadores de las criaturas por región."""
    summary: dict[str, list[str]] = {}
    for card in cards:
        summary.setdefault(card["region"], []).append(card["id"])
    return summary


def write_json(data: Any, path: Path) -> None:
    """Guarda los datos en un fichero JSON legible, con tildes y sangría."""
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    cards = read_canon()
    print(f"He leído {len(cards)} fichas de {CANON_DIR}")
    for card in cards:
        if card["tradicion"]["comportamiento"] == "hostil":
            print(f"- {card['nombre']} ({card['region']}) es hostil")
    summary = summarize_by_region(cards)
    write_json(summary, SUMMARY_PATH)
    print(f"Resumen por región guardado en {SUMMARY_PATH.name}")
