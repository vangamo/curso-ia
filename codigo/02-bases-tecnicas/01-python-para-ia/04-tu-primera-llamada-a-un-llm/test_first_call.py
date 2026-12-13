"""Pruebas de first_call.py, sin clave ni coste, con el proveedor falso."""

import runpy
from pathlib import Path

import pytest

from comun import llm

PROGRAM = Path(__file__).parent / "first_call.py"


def test_program_prints_the_model_answer(monkeypatch, capsys):
    fake = llm.FakeProvider(["Un dragón con alas que vive en cuevas."])
    # Sustituimos el proveedor real por el falso: ask() lo usará sin llamar a ninguna API
    monkeypatch.setattr(llm, "get_provider", lambda *args, **kwargs: fake)

    runpy.run_path(str(PROGRAM), run_name="__main__")

    output = capsys.readouterr().out
    assert "Respuesta: Un dragón con alas que vive en cuevas." in output
    assert "cuélebre" in fake.calls[0][0]["content"]


@pytest.mark.real
def test_program_runs_with_the_real_provider(capsys):
    try:
        llm.get_provider()
    except llm.MissingKeyError:
        pytest.skip("Falta la clave del proveedor elegido")
    runpy.run_path(str(PROGRAM), run_name="__main__")
    assert "Respuesta: " in capsys.readouterr().out
