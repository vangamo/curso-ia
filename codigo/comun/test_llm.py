"""Pruebas de la capa de proveedores.

Las pruebas normales no usan la red. Las marcadas con `real` llaman de verdad a
cada proveedor y se omiten si falta su clave: `uv run pytest -m real`.
"""

import os
from types import SimpleNamespace

import httpx
import pytest

from comun import llm
from comun.llm import FakeProvider, Reply, ToolCall, ask, chat, tool_result

CREATURE_TOOL = {
    "name": "get_creature",
    "description": "Devuelve la ficha de una criatura del canon por su identificador.",
    "parameters": {
        "type": "object",
        "properties": {"creature_id": {"type": "string"}},
        "required": ["creature_id"],
    },
}

CALL = ToolCall("call-1", "get_creature", {"creature_id": "hidra"})

CONVERSATION = [
    {"role": "system", "content": "Eres un experto en El Bestiario."},
    {"role": "user", "content": "¿Dónde vive la hidra?"},
    {"role": "assistant", "content": "", "tool_calls": [CALL]},
    tool_result(CALL, {"habitat": ["cienaga"]}),
]


# --- Proveedor falso ---------------------------------------------------------


def test_fake_provider_raises_scripted_errors():
    fake = FakeProvider([TimeoutError("sin respuesta"), "por fin"])
    with pytest.raises(TimeoutError):
        ask("hola", provider=fake)
    assert ask("hola", provider=fake) == "por fin"


def test_fake_provider_returns_scripted_replies_in_order():
    fake = FakeProvider(["primera", Reply(text="segunda")])
    assert ask("hola", provider=fake) == "primera"
    assert chat([{"role": "user", "content": "otra"}], provider=fake).text == "segunda"
    assert fake.calls[0] == [{"role": "user", "content": "hola"}]


def test_fake_provider_fails_when_out_of_replies():
    with pytest.raises(RuntimeError):
        ask("hola", provider=FakeProvider([]))


def test_reply_as_message_keeps_tool_calls():
    message = Reply(text="", tool_calls=[CALL]).as_message()
    assert message == {"role": "assistant", "content": "", "tool_calls": [CALL]}


def test_tool_result_serializes_non_text_results():
    message = tool_result(CALL, {"habitat": ["ciénaga"]})
    assert message["content"] == '{"habitat": ["ciénaga"]}'
    assert message["tool_call_id"] == "call-1"


# --- Elección del proveedor ------------------------------------------------


def test_unknown_provider_is_rejected():
    with pytest.raises(ValueError):
        llm.get_provider("desconocido")


def test_missing_key_explains_what_to_do(monkeypatch):
    monkeypatch.delenv("MISTRAL_API_KEY", raising=False)
    with pytest.raises(llm.MissingKeyError, match="MISTRAL_API_KEY"):
        llm.get_provider("mistral")


def test_provider_and_model_come_from_environment(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "ollama")
    monkeypatch.setenv("LLM_MODEL", "modelo-de-prueba")
    provider = llm.get_provider()
    assert isinstance(provider, llm.OllamaProvider)
    assert provider.model == "modelo-de-prueba"


# --- Conversión de mensajes, sin red ---------------------------------------


def test_openai_format_serializes_arguments_as_text():
    converted = llm._to_openai_messages(CONVERSATION, args_as_text=True)
    assert converted[0] == {"role": "system", "content": "Eres un experto en El Bestiario."}
    call = converted[2]["tool_calls"][0]
    assert call["function"] == {"name": "get_creature", "arguments": '{"creature_id": "hidra"}'}
    assert converted[3]["tool_call_id"] == "call-1"


def test_ollama_format_keeps_arguments_as_dict():
    converted = llm._to_openai_messages(CONVERSATION, args_as_text=False)
    assert converted[2]["tool_calls"][0]["function"]["arguments"] == {"creature_id": "hidra"}


def test_anthropic_format_moves_system_out_and_groups_tool_results():
    system, rest = llm._split_system(CONVERSATION)
    converted = llm._to_anthropic_messages(rest)
    assert system == "Eres un experto en El Bestiario."
    assert converted[1]["content"][0] == {
        "type": "tool_use",
        "id": "call-1",
        "name": "get_creature",
        "input": {"creature_id": "hidra"},
    }
    assert converted[2]["role"] == "user"
    assert converted[2]["content"][0]["type"] == "tool_result"


def test_gemini_format_returns_thought_signature():
    call = ToolCall("call-1", "get_creature", {"creature_id": "hidra"}, {"thought_signature": b"firma"})
    _, rest = llm._split_system(CONVERSATION)
    rest[1] = {"role": "assistant", "content": "", "tool_calls": [call]}
    contents = llm._to_gemini_contents(rest)
    assert [c.role for c in contents] == ["user", "model", "user"]
    assert contents[1].parts[0].function_call.name == "get_creature"
    assert contents[1].parts[0].thought_signature == b"firma"
    assert contents[2].parts[0].function_response.id == "call-1"


# --- Lectura de respuestas, con clientes simulados -------------------------


def _openai_like_response(tool_call_arguments):
    function = SimpleNamespace(name="get_creature", arguments=tool_call_arguments)
    message = SimpleNamespace(content=None, tool_calls=[SimpleNamespace(id="c1", function=function)])
    return SimpleNamespace(
        choices=[SimpleNamespace(message=message)],
        usage=SimpleNamespace(prompt_tokens=10, completion_tokens=5),
    )


def test_openai_provider_parses_tool_calls():
    provider = llm.OpenAIProvider.__new__(llm.OpenAIProvider)
    provider.model = "m"
    response = _openai_like_response('{"creature_id": "hidra"}')
    provider.client = SimpleNamespace(
        chat=SimpleNamespace(completions=SimpleNamespace(create=lambda **kwargs: response))
    )
    reply = provider.chat(CONVERSATION, [CREATURE_TOOL])
    assert reply.tool_calls == [ToolCall("c1", "get_creature", {"creature_id": "hidra"})]
    assert (reply.input_tokens, reply.output_tokens) == (10, 5)


def test_mistral_provider_parses_tool_calls():
    provider = llm.MistralProvider.__new__(llm.MistralProvider)
    provider.model = "m"
    response = _openai_like_response('{"creature_id": "hidra"}')
    provider.client = SimpleNamespace(chat=SimpleNamespace(complete=lambda **kwargs: response))
    assert provider.chat(CONVERSATION, [CREATURE_TOOL]).tool_calls[0].arguments == {"creature_id": "hidra"}


def test_ollama_provider_parses_tool_calls():
    provider = llm.OllamaProvider.__new__(llm.OllamaProvider)
    provider.model = "m"
    function = SimpleNamespace(name="get_creature", arguments={"creature_id": "hidra"})
    response = SimpleNamespace(
        message=SimpleNamespace(content="", tool_calls=[SimpleNamespace(function=function)]),
        prompt_eval_count=7,
        eval_count=3,
    )
    provider.client = SimpleNamespace(chat=lambda **kwargs: response)
    reply = provider.chat(CONVERSATION, [CREATURE_TOOL])
    assert reply.tool_calls[0].id == "get_creature-0"
    assert reply.output_tokens == 3


def test_anthropic_provider_parses_text_and_tool_calls():
    provider = llm.AnthropicProvider.__new__(llm.AnthropicProvider)
    provider.model = "m"
    sent = {}
    response = SimpleNamespace(
        content=[
            SimpleNamespace(type="text", text="Voy a mirar la ficha."),
            SimpleNamespace(type="tool_use", id="t1", name="get_creature", input={"creature_id": "hidra"}),
        ],
        usage=SimpleNamespace(input_tokens=12, output_tokens=4),
    )

    def create(**kwargs):
        sent.update(kwargs)
        return response

    provider.client = SimpleNamespace(messages=SimpleNamespace(create=create))
    reply = provider.chat(CONVERSATION, [CREATURE_TOOL])
    assert reply.text == "Voy a mirar la ficha."
    assert reply.tool_calls[0].name == "get_creature"
    assert sent["system"] == "Eres un experto en El Bestiario."
    assert sent["tools"][0]["input_schema"] == CREATURE_TOOL["parameters"]


def test_gemini_provider_parses_parts():
    provider = llm.GeminiProvider.__new__(llm.GeminiProvider)
    provider.model = "m"
    parts = [
        SimpleNamespace(function_call=None, text="pensando...", thought=True, thought_signature=None),
        SimpleNamespace(
            function_call=SimpleNamespace(id=None, name="get_creature", args={"creature_id": "hidra"}),
            text=None,
            thought=None,
            thought_signature=b"firma",
        ),
    ]
    response = SimpleNamespace(
        candidates=[SimpleNamespace(content=SimpleNamespace(parts=parts))],
        usage_metadata=SimpleNamespace(prompt_token_count=9, candidates_token_count=2),
    )
    provider.client = SimpleNamespace(models=SimpleNamespace(generate_content=lambda **kwargs: response))
    reply = provider.chat(CONVERSATION, [CREATURE_TOOL])
    assert reply.text == ""  # el razonamiento interno no se devuelve como texto
    assert reply.tool_calls[0] == ToolCall(
        "get_creature-1", "get_creature", {"creature_id": "hidra"}, {"thought_signature": b"firma"}
    )


# --- Pruebas con los proveedores reales ------------------------------------


def _ollama_running() -> bool:
    host = os.environ.get("OLLAMA_HOST") or "http://localhost:11434"
    try:
        return httpx.get(host, timeout=2).status_code == 200
    except httpx.HTTPError:
        return False


def _skip_unless_available(name: str) -> None:
    if name == "ollama":
        if not _ollama_running():
            pytest.skip("Ollama no está en marcha")
    elif not os.environ.get(llm.API_KEY_VARS[name]):
        pytest.skip(f"Falta {llm.API_KEY_VARS[name]}")


@pytest.mark.real
@pytest.mark.parametrize("name", ["gemini", "mistral", "anthropic", "openai", "ollama"])
def test_real_provider_answers_and_uses_tools(name):
    _skip_unless_available(name)
    provider = llm.get_provider(name)

    assert ask("Responde solo con la palabra: hola", provider=provider).strip()

    messages = [{"role": "user", "content": "Usa la herramienta para consultar la ficha de 'hidra'."}]
    reply = chat(messages, tools=[CREATURE_TOOL], provider=provider)
    assert reply.tool_calls, "el modelo no pidió la herramienta"
    call = reply.tool_calls[0]
    assert call.name == "get_creature"

    # Segundo turno: devolver el resultado y obtener una respuesta en texto.
    messages += [reply.as_message(), tool_result(call, {"habitat": ["cienaga"], "region": "islas-aureas"})]
    final = chat(messages, tools=[CREATURE_TOOL], provider=provider)
    assert final.text.strip()
