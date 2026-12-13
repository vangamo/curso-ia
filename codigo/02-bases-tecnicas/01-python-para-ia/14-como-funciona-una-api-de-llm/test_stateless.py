from comun.llm import FakeProvider, Reply
from stateless import SYSTEM_PROMPT, run_turns


def test_each_request_resends_the_whole_history():
    fake = FakeProvider([Reply("Un ser del agua.", input_tokens=30), Reply("Pierde su fuerza.", input_tokens=55)])
    turns = run_turns(["¿Qué es un kappa?", "¿Y si se le derrama el agua?"], provider=fake)

    first, second = fake.calls
    assert [m["role"] for m in first] == ["system", "user"]
    assert [m["role"] for m in second] == ["system", "user", "assistant", "user"]
    assert second[0]["content"] == SYSTEM_PROMPT
    assert second[2]["content"] == "Un ser del agua."
    assert [t["sent_messages"] for t in turns] == [2, 4]
    assert turns[1]["input_tokens"] > turns[0]["input_tokens"]
