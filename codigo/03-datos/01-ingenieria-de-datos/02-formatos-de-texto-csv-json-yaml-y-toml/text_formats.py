"""Los formatos de texto del curso, leídos desde Python: YAML, TOML, CSV y JSON Lines.

Ejecútalo desde codigo/:

    uv run python 03-datos/01-ingenieria-de-datos/02-formatos-de-texto-csv-json-yaml-y-toml/text_formats.py
"""

import csv
import io
import json
import tomllib
from pathlib import Path
from typing import Any

import yaml

REPO_DIR = Path(__file__).resolve().parents[4]
CARD = REPO_DIR / "proyectos" / "el-bestiario" / "criaturas" / "cuelebre.md"
PYPROJECT = REPO_DIR / "codigo" / "pyproject.toml"

# Valores que YAML convierte solo en otro tipo si no van entre comillas
YAML_SURPRISES = """\
python: 3.10
pais: no
hora: 12:30
codigo: 0755
"""


def read_frontmatter(path: Path) -> dict[str, Any]:
    """Lee el frontmatter YAML de una ficha: lo que va entre las dos primeras líneas '---'."""
    _, frontmatter, _ = path.read_text(encoding="utf-8").split("---", 2)
    return yaml.safe_load(frontmatter)


def read_pyproject(path: Path = PYPROJECT) -> dict[str, Any]:
    """Lee un fichero TOML. tomllib, de la biblioteca estándar, pide el fichero en modo binario."""
    with open(path, "rb") as file:
        return tomllib.load(file)


def to_csv(rows: list[dict[str, Any]]) -> str:
    """Escribe filas en CSV. Una lista no cabe en una celda: hay que convertirla en texto."""
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({k: ";".join(v) if isinstance(v, list) else v for k, v in row.items()})
    return out.getvalue()


def to_json_lines(records: list[dict[str, Any]]) -> str:
    """Un registro JSON por línea: se puede añadir al final y leer línea a línea."""
    return "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records)


def from_json_lines(text: str) -> list[dict[str, Any]]:
    return [json.loads(line) for line in text.splitlines() if line]


if __name__ == "__main__":
    card = read_frontmatter(CARD)
    print("YAML (frontmatter de la ficha del cuélebre):")
    print(f"  rasgos: {card['tradicion']['rasgos']} -> {type(card['tradicion']['rasgos']).__name__}")
    print(f"  fuerza: {card['juego']['fuerza']} -> {type(card['juego']['fuerza']).__name__}\n")

    print("YAML sin comillas:")
    for key, value in yaml.safe_load(YAML_SURPRISES).items():
        print(f"  {key}: {value!r}")

    project = read_pyproject()
    print("\nTOML (codigo/pyproject.toml):")
    print(f"  nombre: {project['project']['name']}")
    print(f"  Python: {project['project']['requires-python']}")
    print(f"  dependencias: {len(project['project']['dependencies'])}")
    print(f"  grupos opcionales: {sorted(project['dependency-groups'])}\n")

    row = {"id": card["id"], "nombre": card["nombre"], "rasgos": card["tradicion"]["rasgos"],
           "nivel_desafio": card["juego"]["nivel_desafio"]}
    print("CSV:")
    print(to_csv([row]), end="")
    print("\nJSON Lines:")
    print(to_json_lines([row]), end="")
