"""Pruebas del MapReduce en Python, sobre textos pequeños."""

import sys
from collections import Counter

import mapreduce
import pytest
from mapreduce import partition, reduce_task, run, shuffle

from comun.corpus import words


@pytest.fixture(autouse=True)
def mapreduce_module_registered(monkeypatch):
    """Para mandar map_task a otros procesos, pickle la busca en sys.modules por su nombre.

    Al recoger las pruebas de otras lecciones, conftest.py olvida este módulo; aquí se vuelve a
    registrar el mismo objeto, para que pickle encuentre la misma función.
    """
    monkeypatch.setitem(sys.modules, "mapreduce", mapreduce)

TEXTS = [
    "El cuélebre guarda el tesoro. El trasgu, no.",
    "The banshee wails; the PÚCA runs. The end, 2024.",
    "Ὀδυσσεύς y el cuélebre: el cuélebre otra vez",
]


def write_texts(tmp_path):
    paths = []
    for i, text in enumerate(TEXTS):
        path = tmp_path / f"obra-{i}.txt"
        path.write_text(text, encoding="utf-8")
        paths.append(path)
    return paths


def test_words_are_lowercase_letters_only():
    assert list(words("El PÚCA, 2024: dano_1 Ὀδυσσεύς")) == ["el", "púca", "dano", "ὀδυσσεύς"]


def test_partition_is_stable_and_in_range():
    assert partition("cuélebre", 4) == partition("cuélebre", 4)
    assert {partition(word, 4) for word in ["a", "b", "c", "d", "e", "f", "g", "h"]} <= {0, 1, 2, 3}


def test_reduce_sums_counts():
    assert reduce_task("el", [1, 1, 1]) == ("el", 3)


def test_shuffle_groups_and_sorts(tmp_path):
    (tmp_path / "map-000-r00.txt").write_text("trasgu\t1\nel\t1\n", encoding="utf-8")
    (tmp_path / "map-001-r00.txt").write_text("el\t1\n", encoding="utf-8")
    assert list(shuffle(tmp_path, 0)) == [("el", [1, 1]), ("trasgu", [1])]


def test_run_counts_like_a_counter(tmp_path):
    paths = write_texts(tmp_path)
    result = run(paths, tmp_path / "trabajo", reducers=3, processes=2)
    expected = Counter(word for text in TEXTS for word in words(text))
    assert result.counts == expected
    assert result.counts["cuélebre"] == 3
    assert result.counts["el"] == 5
    # El mapeo escribe un par por palabra: el intermedio es mayor que la salida, que tiene una línea por palabra distinta
    assert result.intermediate_bytes > result.output_bytes


def test_result_does_not_depend_on_reducers(tmp_path):
    paths = write_texts(tmp_path)
    one = run(paths, tmp_path / "uno", reducers=1, processes=1)
    five = run(paths, tmp_path / "cinco", reducers=5, processes=2)
    assert one.counts == five.counts
