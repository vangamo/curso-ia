import json

import pytest

from comun.llm import FakeProvider
from conversation import extract_json, request_card, run_chat, trim_history


def _turns(n: int) -> list[dict[str, str]]:
    messages = [{"role": "system", "content": "sistema"}]
    for i in range(n):
        messages += [{"role": "user", "content": f"p{i}"}, {"role": "assistant", "content": f"r{i}"}]
    return messages


def test_trim_keeps_system_prompt_and_last_messages():
    trimmed = trim_history(_turns(8), max_messages=4)
    assert trimmed[0]["role"] == "system"
    assert [m["content"] for m in trimmed[1:]] == ["p6", "r6", "p7", "r7"]


def test_trim_never_starts_with_an_answer():
    trimmed = trim_history(_turns(3) + [{"role": "user", "content": "p3"}], max_messages=4)
    assert trimmed[1]["role"] == "user"


def test_chat_sends_history_and_stops_on_salir(monkeypatch, capsys):
    answers = iter(["¿Qué es un kappa?", "¿Y qué come?", "salir"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    fake = FakeProvider(["Un ser del agua.", "Pepinos."])

    run_chat(provider=fake)

    assert len(fake.calls) == 2
    assert [m["content"] for m in fake.calls[1]][-3:] == ["¿Qué es un kappa?", "Un ser del agua.", "¿Y qué come?"]
    assert "Bibliotecario: Pepinos." in capsys.readouterr().out


def test_extract_json_accepts_code_fences():
    text = '```json\n{"nombre": "Yaku", "fuerza": 7}\n```'
    assert extract_json(text) == {"nombre": "Yaku", "fuerza": 7}


def test_extract_json_fails_on_prose():
    with pytest.raises(json.JSONDecodeError):
        extract_json("Claro, aquí tienes la ficha: nombre Yaku")


def test_request_card_returns_a_dict():
    fake = FakeProvider(['{"nombre": "Yaku", "region": "andes", "comportamiento": "territorial", "rasgos": [], "fuerza": 7}'])
    card = request_card("un dragón de los Andes", provider=fake)
    assert card["fuerza"] == 7
    assert "dragón de los Andes" in fake.calls[0][0]["content"]
