"""La misma pregunta que hace ask(), pero escrita a mano con HTTP y httpx.

Sin SDK: construimos la petición (URL, cabeceras y cuerpo JSON), la enviamos y
leemos el JSON de la respuesta. Funciona con Gemini y con Mistral AI, según
LLM_PROVIDER, y lee la clave de codigo/.env como el resto del curso.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/03-entorno-de-desarrollo/10-http-rest-y-json/raw_request.py
"""

import os
import sys
from typing import Any

import httpx

# Importar la capa del curso carga codigo/.env y nos da los nombres de las claves y los modelos
from comun.llm import API_KEY_VARS, DEFAULT_MODELS, MissingKeyError

SUPPORTED = ["gemini", "mistral"]


def build_request(provider: str, prompt: str, key: str, model: str | None = None) -> dict[str, Any]:
    """Devuelve el método, la URL, las cabeceras y el cuerpo de la petición de cada proveedor."""
    model = model or DEFAULT_MODELS[provider]
    if provider == "gemini":
        return {
            "method": "POST",
            "url": f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
            "headers": {"x-goog-api-key": key, "Content-Type": "application/json"},
            "json": {"contents": [{"role": "user", "parts": [{"text": prompt}]}]},
        }
    if provider == "mistral":
        return {
            "method": "POST",
            "url": "https://api.mistral.ai/v1/chat/completions",
            "headers": {"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            "json": {"model": model, "messages": [{"role": "user", "content": prompt}]},
        }
    raise ValueError(f"Este ejemplo solo admite {', '.join(SUPPORTED)}, no {provider}")


def parse_response(provider: str, data: dict[str, Any]) -> tuple[str, int, int]:
    """Saca del JSON de la respuesta el texto y los tokens de entrada y de salida."""
    if provider == "gemini":
        parts = data["candidates"][0]["content"]["parts"]
        text = "".join(part.get("text", "") for part in parts if not part.get("thought"))
        usage = data.get("usageMetadata", {})
        return text, usage.get("promptTokenCount", 0), usage.get("candidatesTokenCount", 0)
    usage = data.get("usage", {})
    return data["choices"][0]["message"]["content"], usage.get("prompt_tokens", 0), usage.get("completion_tokens", 0)


def ask_http(prompt: str, provider: str | None = None, client: httpx.Client | None = None) -> str:
    """Hace la pregunta por HTTP y devuelve el texto. Lanza httpx.HTTPStatusError si la API responde con error."""
    provider = (provider or os.environ.get("LLM_PROVIDER") or "gemini").lower()
    var = API_KEY_VARS.get(provider, "")
    key = os.environ.get(var)
    if not key:
        raise MissingKeyError(f"Falta la clave: define {var or 'la clave del proveedor'} en codigo/.env")
    request = build_request(provider, prompt, key, os.environ.get("LLM_MODEL"))
    client = client or httpx.Client(timeout=60)
    response = client.request(request["method"], request["url"], headers=request["headers"], json=request["json"])
    print(f"Código de estado: {response.status_code}", file=sys.stderr)
    response.raise_for_status()
    text, tokens_in, tokens_out = parse_response(provider, response.json())
    print(f"Tokens: {tokens_in} de entrada, {tokens_out} de salida", file=sys.stderr)
    return text


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "¿Dónde vive el cuélebre? Responde en una frase."
    try:
        print(ask_http(question))
    except httpx.HTTPStatusError as error:
        # El cuerpo de un error suele explicar qué ha pasado
        print(f"La API respondió con un error {error.response.status_code}: {error.response.text[:300]}")
