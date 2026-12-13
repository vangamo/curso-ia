"""Pruebas del bucle agéntico. Usan el proveedor falso: no necesitan clave."""

import pytest

from agent import get_creature, list_creatures, run_agent, run_tool
from comun.llm import FakeProvider, MissingKeyError, Reply, ToolCall, get_provider


def test_list_creatures_reads_the_whole_canon_without_the_template():
    creatures = list_creatures()
    assert len(creatures) == 22
    assert all(not c["id"].startswith("_") for c in creatures)


def test_list_creatures_filters_by_region():
    ids = {c["id"] for c in list_creatures("fiordos-grises")}
    assert ids == {"draugr", "troles", "lindworm"}


def test_get_creature_returns_the_card_or_an_error():
    assert get_creature("hidra")["tradicion"]["tipo"] == "serpiente"
    assert "error" in get_creature("dragon-inventado")


def test_run_tool_reports_unknown_tools_and_bad_arguments():
    assert "error" in run_tool("borrar_todo", {})
    assert "error" in run_tool("get_creature", {"nombre": "hidra"})


def test_agent_calls_the_tool_and_returns_the_final_answer():
    fake = FakeProvider(
        [
            Reply(tool_calls=[ToolCall("c1", "get_creature", {"creature_id": "hidra"})]),
            Reply(text="La hidra vive en una ciénaga."),
        ]
    )
    answer = run_agent("¿Dónde vive la hidra?", provider=fake)

    assert answer == "La hidra vive en una ciénaga."
    # En la segunda llamada, el modelo recibió el resultado de la herramienta.
    last_message = fake.calls[1][-1]
    assert last_message["role"] == "tool"
    assert "cienaga" in last_message["content"]


def test_agent_stops_at_the_step_limit():
    looping = Reply(tool_calls=[ToolCall("c", "list_creatures", {})])
    fake = FakeProvider([looping] * 3)
    answer = run_agent("Pregunta sin fin", provider=fake, max_steps=3)
    assert "3 pasos" in answer
    assert fake.replies == []  # usó exactamente las tres respuestas


@pytest.mark.real
def test_agent_answers_a_canon_question_with_a_real_provider():
    try:
        provider = get_provider()
    except MissingKeyError:
        pytest.skip("Falta la clave del proveedor elegido")
    answer = run_agent("¿Qué criaturas de los Fiordos Grises son hostiles?", provider=provider)
    # En el canon, de los Fiordos Grises solo el lindworm es hostil; draugr y troles son territoriales.
    assert "lindworm" in answer.lower()
