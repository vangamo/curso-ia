"""El corpus de mitologías de El Bestiario y cómo se parte en palabras.

Lo usan el MapReduce en Python de la lección 03 y la práctica de Spark de la lección 09 (Parte III,
Módulo 2). Los dos parten el texto en palabras de la misma forma, para que sus recuentos coincidan:

- una palabra es una secuencia de letras (sin dígitos ni signos), en cualquier alfabeto;
- se pasa a minúsculas.

En Python se escribe `[^\\W\\d_]+`; en Spark, que usa las expresiones regulares de Java, `\\p{L}+`.
"""

import csv
import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parents[2]
CORPUS_DIR = REPO_DIR / "proyectos" / "el-bestiario" / "corpus"

WORD_PATTERN = re.compile(r"[^\W\d_]+")  # letras de cualquier alfabeto: en Python, "\w" sin dígitos ni "_"
WORD_PATTERN_JAVA = r"\p{L}+"  # lo mismo, en la sintaxis de Java que usa Spark


@dataclass(frozen=True)
class Work:
    """Una obra del corpus, como la describe indice.csv."""

    file: str
    title: str
    region: str
    language: str

    @property
    def path(self) -> Path:
        return CORPUS_DIR / self.file


def read_index(corpus_dir: Path = CORPUS_DIR) -> list[Work]:
    """Lee indice.csv: qué obras hay, de qué región del canon y en qué idioma."""
    with open(corpus_dir / "indice.csv", encoding="utf-8", newline="") as f:
        return [Work(r["fichero"], r["titulo"], r["region"], r["idioma"]) for r in csv.DictReader(f)]


def words(text: str) -> Iterator[str]:
    """Las palabras de un texto, en minúsculas."""
    for match in WORD_PATTERN.finditer(text):
        yield match.group().lower()
