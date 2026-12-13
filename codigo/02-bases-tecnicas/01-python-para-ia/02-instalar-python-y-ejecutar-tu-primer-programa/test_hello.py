import platform

from hello import greeting


def test_greeting_mentions_python_version():
    assert platform.python_version() in greeting()
    assert greeting().startswith("¡Hola, Bestiario!")
