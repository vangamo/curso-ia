"""Encuentros al azar con las criaturas del canon, con y sin semilla.

Ejecútalo desde codigo/ dos veces y compara:

    uv run python 02-bases-tecnicas/04-docker-y-entornos-reproducibles/10-reproducibilidad-versiones-semillas-y-determinismo/random_encounters.py
    uv run python 02-bases-tecnicas/04-docker-y-entornos-reproducibles/10-reproducibilidad-versiones-semillas-y-determinismo/random_encounters.py --semilla 42
"""

import random
import sys

import numpy as np

from comun.canon import read_cards


def encounters_random(ids: list[str], count: int, seed: int | None = None) -> list[str]:
    """Elige criaturas al azar con el módulo random de Python."""
    generator = random.Random(seed)
    return generator.choices(ids, k=count)


def encounters_numpy(ids: list[str], count: int, seed: int | None = None) -> list[str]:
    """Lo mismo con el generador de NumPy."""
    generator = np.random.default_rng(seed)
    return [str(creature) for creature in generator.choice(ids, size=count)]


if __name__ == "__main__":
    seed = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[1] == "--semilla" else None
    ids = [card["id"] for card in read_cards()]
    print(f"Semilla: {seed}")
    print("random:", ", ".join(encounters_random(ids, 4, seed)))
    print("NumPy: ", ", ".join(encounters_numpy(ids, 4, seed)))
