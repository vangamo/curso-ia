import json

import httpx
import pytest

from comun.llm import MissingKeyError
from raw_request import ask_http, build_request, parse_response


def test_gemini_request_puts_the_key_in_a_header_and_the_prompt_in_the_body():
    request = build_request("gemini", "Hola", key="clave-de-prueba", model="modelo-x")
    assert request["method"] == "POST"
    assert request["url"].endswith("/models/modelo-x:generateContent")
    assert request["headers"]["x-goog-api-key"] == "clave-de-prueba"
    assert request["json"]["contents"][0]["parts"][0]["text"] == "Hola"


def test_mistral_request_uses_a_bearer_token():
    request = build_request("mistral", "Hola", key="k", model="m")
    assert request["headers"]["Authorization"] == "Bearer k"
    assert request["json"]["messages"] == [{"role": "user", "content": "Hola"}]


def test_parse_both_formats():
    gemini = {"candidates": [{"content": {"parts": [{"text": "En Asturias."}]}}],
              "usageMetadata": {"promptTokenCount": 8, "candidatesTokenCount": 3}}
    mistral = {"choices": [{"message": {"content": "En Asturias."}}], "usage": {"prompt_tokens": 9, "completion_tokens": 4}}
    assert parse_response("gemini", gemini) == ("En Asturias.", 8, 3)
    assert parse_response("mistral", mistral) == ("En Asturias.", 9, 4)


def fake_client(status: int, body: dict) -> tuple[httpx.Client, list[httpx.Request]]:
    """Un cliente de httpx que no sale a la red: responde siempre lo mismo y guarda las peticiones."""
    sent: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(status, json=body)

    return httpx.Client(transport=httpx.MockTransport(handler)), sent


def test_ask_http_sends_json_and_reads_the_answer(monkeypatch):
    monkeypatch.setenv("MISTRAL_API_KEY", "k")
    client, sent = fake_client(200, {"choices": [{"message": {"content": "En Asturias."}}]})
    assert ask_http("¿Dónde vive el cuélebre?", provider="mistral", client=client) == "En Asturias."
    assert json.loads(sent[0].content)["messages"][0]["content"] == "¿Dónde vive el cuélebre?"


def test_an_error_status_raises(monkeypatch):
    monkeypatch.setenv("MISTRAL_API_KEY", "k")
    client, _ = fake_client(401, {"message": "Unauthorized"})
    with pytest.raises(httpx.HTTPStatusError):
        ask_http("Hola", provider="mistral", client=client)


def test_missing_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(MissingKeyError):
        ask_http("Hola", provider="gemini")


@pytest.mark.real
def test_real_request():
    try:
        answer = ask_http("Responde solo con la palabra: Asturias")
    except MissingKeyError:
        pytest.skip("Sin clave del proveedor elegido")
    assert "asturias" in answer.lower()
