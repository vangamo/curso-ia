"""Números escritos como en castellano, para las salidas de los programas del curso.

Python escribe 1,234.5 (coma de millares y punto decimal, como en inglés). En castellano es 1.234,5.
"""


def es(number: float, decimals: int = 0) -> str:
    """El número con punto de millares y coma decimal: es(918114) da "918.114" y es(5.23, 1) da "5,2"."""
    return f"{number:,.{decimals}f}".replace(",", "_").replace(".", ",").replace("_", ".")
