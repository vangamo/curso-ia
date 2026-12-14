"""Pruebas de los números en castellano."""

from comun.formato import es


def test_thousands_and_decimals():
    assert es(918114) == "918.114"
    assert es(5.23, 1) == "5,2"
    assert es(1234567.891, 2) == "1.234.567,89"
    assert es(0.75, 0) == "1"
    assert es(-3.5, 1) == "-3,5"
