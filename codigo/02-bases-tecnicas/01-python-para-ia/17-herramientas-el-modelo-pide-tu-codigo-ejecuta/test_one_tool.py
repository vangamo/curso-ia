import json

from comun.llm import FakeProvider, Reply, ToolCall
from one_tool import answer_with_tool, get_creature


def test_get_creature_reads_the_card():
    assert get_creature("cuelebre")["region"] == "branas"
    assert "error" in get_creature("dragon-de-plastico")


def test_runs_the_requested_tool_and_sends_back_the_result():
    call = ToolCall("call-1", "get_creature", {"creature_id": "cuelebre"})
    fake = FakeProvider([Reply(tool_calls=[call]), "El cuélebre tiene nivel 13."])

    answer = answer_with_tool("¿Qué nivel tiene el cuélebre?", provider=fake)

    assert answer == "El cuélebre tiene nivel 13."
    second_request = fake.calls[1]
    assert [m["role"] for m in second_request] == ["user", "assistant", "tool"]
    result = json.loads(second_request[-1]["content"])
    assert result["id"] == "cuelebre"


def test_answers_directly_when_no_tool_is_needed():
    fake = FakeProvider(["Hola."])
    assert answer_with_tool("Saluda", provider=fake) == "Hola."
    assert len(fake.calls) == 1
