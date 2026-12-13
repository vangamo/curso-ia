"""Calcula el nivel de desafío orientativo de una criatura con la fórmula de la plantilla de ficha.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/07-funciones/challenge.py
"""

SIZE_ADJUSTMENT = {"diminuto": -2, "pequeno": -1, "mediano": 0, "grande": 1, "enorme": 2}
DANGEROUS_TRAITS = {
    "varias-cabezas", "regeneracion", "veneno", "mirada-letal", "aliento-toxico",
    "aliento-de-fuego", "fuerza-sobrehumana", "arrastra-al-agua",
}


def clamp(value: int, low: int = 1, high: int = 20) -> int:
    """Limita un número al intervalo entre low y high."""
    return max(low, min(high, value))


def estimate_challenge_level(
    game: dict[str, int], size: str, traits: list[str], behavior: str
) -> int:
    """Devuelve el nivel de desafío según la fórmula orientativa, sin el ajuste a mano.

    game son los cinco atributos de juego de la ficha; size, traits y behavior son los
    campos tamano, rasgos y comportamiento de su parte de tradición.
    """
    level = sum(game.values()) * 0.3
    level += SIZE_ADJUSTMENT[size]
    level += sum(1 for trait in traits if trait in DANGEROUS_TRAITS)
    if behavior == "hostil":
        level += 1
    return clamp(round(level))


if __name__ == "__main__":
    hydra_game = {"fuerza": 9, "agilidad": 4, "astucia": 3, "resistencia": 10, "magia": 5}
    level = estimate_challenge_level(
        hydra_game, "enorme", ["varias-cabezas", "regeneracion", "veneno"], "hostil"
    )
    print(f"Hidra: nivel estimado {level} (la ficha dice 16)")
