"""El nivel de desafío medio de una región... con un error escondido.

Este programa tiene un error a propósito, para encontrarlo con el depurador en
las lecciones 02-03-07 y 02-03-08. No lo corrijas leyendo el código: úsalo para
practicar con los puntos de ruptura.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/03-entorno-de-desarrollo/07-el-editor-y-la-depuracion/region_levels.py branas
"""

import sys
from typing import Any

from comun.canon import read_cards


def mean_level(cards: list[dict[str, Any]], region: str) -> float:
    """La media del nivel de desafío de las criaturas de una región."""
    total = 0
    count = 0
    for card in cards:
        if card["region"] == region:
            total += card["juego"]["nivel_desafio"]
        count += 1
    return total / count


if __name__ == "__main__":
    region = sys.argv[1] if len(sys.argv) > 1 else "branas"
    print(f"Nivel medio de {region}: {mean_level(read_cards(), region):.1f}")
