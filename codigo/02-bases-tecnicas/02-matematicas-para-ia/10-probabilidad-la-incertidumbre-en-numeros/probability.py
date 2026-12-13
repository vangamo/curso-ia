"""Probabilidades y probabilidades condicionadas con las fichas del canon.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/02-matematicas-para-ia/10-probabilidad-la-incertidumbre-en-numeros/probability.py
"""

import pandas as pd

from comun.canon import read_cards


def tradition_table() -> pd.DataFrame:
    """Una fila por criatura con su región, tamaño y comportamiento."""
    rows = [
        {
            "id": card["id"],
            "region": card["region"],
            "tamano": card["tradicion"]["tamano"],
            "comportamiento": card["tradicion"]["comportamiento"],
        }
        for card in read_cards()
    ]
    return pd.DataFrame(rows).set_index("id")


def probability(event: pd.Series) -> float:
    """La proporción de filas en las que se cumple el suceso."""
    return float(event.mean())


def conditional_probability(event: pd.Series, given: pd.Series) -> float:
    """P(suceso | condición): la proporción del suceso entre las filas que cumplen la condición."""
    return float(event[given].mean())


if __name__ == "__main__":
    table = tradition_table()
    hostile = table["comportamiento"] == "hostil"
    huge = table["tamano"] == "enorme"
    fjords = table["region"] == "fiordos-grises"

    print("Distribución del comportamiento:")
    print(table["comportamiento"].value_counts(normalize=True).round(3).to_string())
    print(f"P(hostil) = {probability(hostile):.3f}")
    print(f"P(hostil | fiordos-grises) = {conditional_probability(hostile, fjords):.3f}")
    print(f"P(hostil | enorme) = {conditional_probability(hostile, huge):.3f}")
    print(f"P(enorme | hostil) = {conditional_probability(huge, hostile):.3f}")
