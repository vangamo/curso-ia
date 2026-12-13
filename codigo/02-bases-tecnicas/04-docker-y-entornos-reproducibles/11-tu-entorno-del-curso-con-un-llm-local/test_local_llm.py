import httpx

from comun.llm import FakeProvider
from local_llm import ollama_status, timed_answer


def fake_ollama(request: httpx.Request) -> httpx.Response:
    if request.url.path == "/api/version":
        return httpx.Response(200, json={"version": "0.40.22"})
    return httpx.Response(200, json={"models": [{"name": "lfm3:1.7b"}]})


def test_status_reports_version_and_models():
    client = httpx.Client(transport=httpx.MockTransport(fake_ollama))
    status = ollama_status("http://ollama:11434", client)
    assert status == {"ok": True, "version": "0.40.22", "models": ["lfm3:1.7b"]}


def test_status_reports_an_unreachable_server():
    def refuse(request):
        raise httpx.ConnectError("Connection refused", request=request)

    client = httpx.Client(transport=httpx.MockTransport(refuse))
    status = ollama_status("http://localhost:11434", client)
    assert status["ok"] is False
    assert "ConnectError" in status["error"]


def test_timed_answer_returns_the_text_and_the_time():
    answer, seconds = timed_answer("¿Qué es un cuélebre?", FakeProvider(["Una serpiente alada."]))
    assert answer == "Una serpiente alada."
    assert seconds >= 0
