import yaml

from text_formats import (CARD, YAML_SURPRISES, from_json_lines, read_frontmatter, read_pyproject, to_csv,
                          to_json_lines)


def test_yaml_keeps_lists_and_numbers():
    card = read_frontmatter(CARD)
    assert card["tradicion"]["rasgos"] == ["vuelo", "guarda-tesoros"]
    assert card["juego"]["fuerza"] == 9


def test_yaml_converts_unquoted_values():
    # Las trampas que explica la lección: ninguna se queda como texto
    assert yaml.safe_load(YAML_SURPRISES) == {"python": 3.1, "pais": False, "hora": 750, "codigo": 493}
    assert yaml.safe_load('pais: "no"') == {"pais": "no"}


def test_toml_has_clear_types():
    project = read_pyproject()["project"]
    assert project["requires-python"].startswith(">=3.")
    assert isinstance(project["dependencies"], list)


def test_csv_turns_everything_into_text_and_json_lines_keeps_types():
    row = {"id": "cuelebre", "rasgos": ["vuelo", "guarda-tesoros"], "nivel_desafio": 13}
    assert to_csv([row]) == "id,rasgos,nivel_desafio\ncuelebre,vuelo;guarda-tesoros,13\n"
    assert from_json_lines(to_json_lines([row, row])) == [row, row]
