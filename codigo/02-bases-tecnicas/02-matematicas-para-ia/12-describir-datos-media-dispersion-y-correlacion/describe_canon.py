"""Describir los atributos del canon: media, mediana, desviación típica y correlación.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/02-matematicas-para-ia/12-describir-datos-media-dispersion-y-correlacion/describe_canon.py
"""

import pandas as pd

from comun.canon import read_cards


def game_table() -> pd.DataFrame:
    """Los atributos de juego y el nivel de desafío de cada criatura."""
    return pd.DataFrame([{"id": card["id"], **card["juego"]} for card in read_cards()]).set_index("id")


def summary(table: pd.DataFrame) -> pd.DataFrame:
    """Media, mediana y desviación típica de cada columna."""
    return table.agg(["mean", "median", "std"]).T.round(2)


if __name__ == "__main__":
    table = game_table()
    print(summary(table))
    print()
    print("Correlación con el nivel de desafío:")
    print(table.corr()["nivel_desafio"].drop("nivel_desafio").round(2).to_string())
    print()
    print(f"Correlación entre fuerza y resistencia: {table['fuerza'].corr(table['resistencia']):.2f}")
    print(f"Correlación entre fuerza y magia: {table['fuerza'].corr(table['magia']):.2f}")
