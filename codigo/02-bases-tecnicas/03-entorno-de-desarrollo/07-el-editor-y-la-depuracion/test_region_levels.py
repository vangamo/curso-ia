import pytest

from comun.canon import read_cards
from region_levels import mean_level


# Esta prueba falla a propósito: es el error que encuentras con el depurador.
# Cuando lo corrijas, quita la línea de xfail y la prueba pasará.
@pytest.mark.xfail(strict=True, reason="Error a propósito para practicar con el depurador (02-03-07)")
def test_mean_level_of_branas():
    # Cuélebre 13, ojáncanu 12 y trasgu 6: la media es 31 / 3
    assert mean_level(read_cards(), "branas") == pytest.approx(31 / 3)
