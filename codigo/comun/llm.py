"""Capa de proveedores de LLM del curso.

Llama a varios proveedores con la misma interfaz:

    from comun.llm import ask, chat

    answer = ask("¿Dónde vive el cuélebre?")
    reply = chat(messages, tools=[get_creature_tool])

El proveedor se elige con la variable de entorno LLM_PROVIDER (gemini, mistral,
anthropic, openai u ollama) y el modelo, si no quieres el predeterminado, con
LLM_MODEL. Las claves se leen del entorno o del fichero codigo/.env.
Lo explica la lección 02-01-15, "Las API de LLM de hoy".

Los mensajes son diccionarios sencillos, iguales para todos los proveedores:

    {"role": "system", "content": "..."}
    {"role": "user", "content": "..."}
    {"role": "assistant", "content": "...", "tool_calls": [ToolCall, ...]}
    {"role": "tool", "tool_call_id": "...", "name": "...", "content": "..."}

Cada adaptador traduce esos mensajes al formato de su proveedor y traduce la
respuesta a un objeto Reply.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol

from dotenv import load_dotenv

# Carga codigo/.env si existe. Las variables ya definidas en el entorno mandan.
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

DEFAULT_PROVIDER = "gemini"

# Modelo predeterminado de cada proveedor: uno pequeño y barato con llamada a
# herramientas. Se comprueban al revisar la lección 02-01-15.
DEFAULT_MODELS = {
    "gemini": "gemini-3.8-flash",
    "mistral": "mistral-small-latest",
    "anthropic": "claude-haiku-5-5",
    "openai": "gpt-6-luna",
    "ollama": "lfm3:1.7b",
}

# Variable de entorno con la clave de cada proveedor (Ollama no necesita clave).
API_KEY_VARS = {
    "gemini": "GEMINI_API_KEY",
    "mistral": "MISTRAL_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
    "openai": "OPENAI_API_KEY",
}

HELP_LESSON = "curso/02-bases-tecnicas/01-python-para-ia/15-las-api-de-llm-de-hoy.md"


# --- Tipos comunes ---------------------------------------------------------


@dataclass
class ToolCall:
    """Una petición del modelo para que tu código ejecute una herramienta."""

    id: str
    name: str
    arguments: dict[str, Any]
    # Datos propios del proveedor que hay que devolverle tal cual, como la
    # firma de razonamiento de Gemini. No hace falta mirarlos.
    extra: dict[str, Any] = field(default_factory=dict)


@dataclass
class Reply:
    """La respuesta del modelo: texto, peticiones de herramienta o las dos cosas."""

    text: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    input_tokens: int = 0
    output_tokens: int = 0

    def as_message(self) -> dict[str, Any]:
        """Convierte la respuesta en un mensaje para añadirlo al historial."""
        return {"role": "assistant", "content": self.text, "tool_calls": self.tool_calls}


def tool_result(call: ToolCall, result: Any) -> dict[str, Any]:
    """Crea el mensaje que devuelve al modelo el resultado de una herramienta."""
    content = result if isinstance(result, str) else json.dumps(result, ensure_ascii=False)
    return {"role": "tool", "tool_call_id": call.id, "name": call.name, "content": content}


class Provider(Protocol):
    """Lo que tiene que saber hacer cualquier proveedor."""

    def chat(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None) -> Reply: ...


class MissingKeyError(RuntimeError):
    """Falta la clave de API del proveedor elegido."""


def _require_key(provider: str) -> str:
    var = API_KEY_VARS[provider]
    key = os.environ.get(var)
    if not key:
        raise MissingKeyError(
            f"Falta la clave de {provider}: define la variable {var} en codigo/.env "
            f"o en el entorno. Cómo obtenerla: {HELP_LESSON}"
        )
    return key


def _split_system(messages: list[dict[str, Any]]) -> tuple[str | None, list[dict[str, Any]]]:
    """Separa el prompt de sistema del resto de mensajes."""
    system = [m["content"] for m in messages if m["role"] == "system"]
    rest = [m for m in messages if m["role"] != "system"]
    return ("\n\n".join(system) if system else None), rest


# --- Proveedores con formato "chat completions" (OpenAI, Mistral, Ollama) ---


def _to_openai_messages(messages: list[dict[str, Any]], args_as_text: bool) -> list[dict[str, Any]]:
    """Formato de mensajes de OpenAI, que también usan Mistral y Ollama."""
    converted = []
    for m in messages:
        if m["role"] == "assistant" and m.get("tool_calls"):
            calls = []
            for c in m["tool_calls"]:
                args = json.dumps(c.arguments, ensure_ascii=False) if args_as_text else c.arguments
                calls.append({"id": c.id, "type": "function", "function": {"name": c.name, "arguments": args}})
            converted.append({"role": "assistant", "content": m.get("content") or "", "tool_calls": calls})
        elif m["role"] == "tool":
            converted.append(
                {"role": "tool", "tool_call_id": m["tool_call_id"], "name": m["name"], "content": m["content"]}
            )
        else:
            converted.append({"role": m["role"], "content": m["content"]})
    return converted


def _to_openai_tools(tools: list[dict[str, Any]] | None) -> list[dict[str, Any]] | None:
    if not tools:
        return None
    return [{"type": "function", "function": t} for t in tools]


def _parse_arguments(raw: Any) -> dict[str, Any]:
    """Los argumentos llegan como texto JSON o ya como diccionario."""
    if isinstance(raw, dict):
        return raw
    return json.loads(raw or "{}")


class OpenAIProvider:
    def __init__(self, model: str) -> None:
        from openai import OpenAI

        self.client = OpenAI(api_key=_require_key("openai"))
        self.model = model

    def chat(self, messages, tools):
        kwargs = {"model": self.model, "messages": _to_openai_messages(messages, args_as_text=True)}
        if tools:
            kwargs["tools"] = _to_openai_tools(tools)
        response = self.client.chat.completions.create(**kwargs)
        message = response.choices[0].message
        calls = [
            ToolCall(c.id, c.function.name, _parse_arguments(c.function.arguments))
            for c in (message.tool_calls or [])
        ]
        usage = response.usage
        return Reply(message.content or "", calls, usage.prompt_tokens, usage.completion_tokens)


class MistralProvider:
    def __init__(self, model: str) -> None:
        from mistralai.client import Mistral

        self.client = Mistral(api_key=_require_key("mistral"))
        self.model = model

    def chat(self, messages, tools):
        kwargs = {"model": self.model, "messages": _to_openai_messages(messages, args_as_text=True)}
        if tools:
            kwargs["tools"] = _to_openai_tools(tools)
        response = self.client.chat.complete(**kwargs)
        message = response.choices[0].message
        calls = [
            ToolCall(c.id, c.function.name, _parse_arguments(c.function.arguments))
            for c in (message.tool_calls or [])
        ]
        usage = response.usage
        return Reply(message.content or "", calls, usage.prompt_tokens, usage.completion_tokens)


class OllamaProvider:
    def __init__(self, model: str) -> None:
        from ollama import Client

        # OLLAMA_HOST permite apuntar a otro equipo o a un contenedor.
        self.client = Client(host=os.environ.get("OLLAMA_HOST") or "http://localhost:11434")
        self.model = model

    def chat(self, messages, tools):
        response = self.client.chat(
            model=self.model,
            messages=_to_openai_messages(messages, args_as_text=False),
            tools=_to_openai_tools(tools),
        )
        message = response.message
        # Ollama no da identificadores a las peticiones: usamos el nombre y la posición.
        calls = [
            ToolCall(f"{c.function.name}-{i}", c.function.name, _parse_arguments(c.function.arguments))
            for i, c in enumerate(message.tool_calls or [])
        ]
        return Reply(message.content or "", calls, response.prompt_eval_count or 0, response.eval_count or 0)


# --- Anthropic ---------------------------------------------------------------


def _to_anthropic_messages(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    converted: list[dict[str, Any]] = []
    for m in messages:
        if m["role"] == "assistant":
            blocks: list[dict[str, Any]] = []
            if m.get("content"):
                blocks.append({"type": "text", "text": m["content"]})
            for c in m.get("tool_calls") or []:
                blocks.append({"type": "tool_use", "id": c.id, "name": c.name, "input": c.arguments})
            converted.append({"role": "assistant", "content": blocks})
        elif m["role"] == "tool":
            block = {"type": "tool_result", "tool_use_id": m["tool_call_id"], "content": m["content"]}
            # Anthropic agrupa los resultados de herramienta en un mensaje del usuario.
            if converted and converted[-1]["role"] == "user" and isinstance(converted[-1]["content"], list):
                converted[-1]["content"].append(block)
            else:
                converted.append({"role": "user", "content": [block]})
        else:
            converted.append({"role": "user", "content": m["content"]})
    return converted


class AnthropicProvider:
    def __init__(self, model: str) -> None:
        from anthropic import Anthropic

        self.client = Anthropic(api_key=_require_key("anthropic"))
        self.model = model

    def chat(self, messages, tools):
        system, rest = _split_system(messages)
        kwargs: dict[str, Any] = {
            "model": self.model,
            "max_tokens": 2048,
            "messages": _to_anthropic_messages(rest),
        }
        if system:
            kwargs["system"] = system
        if tools:
            kwargs["tools"] = [
                {"name": t["name"], "description": t["description"], "input_schema": t["parameters"]} for t in tools
            ]
        response = self.client.messages.create(**kwargs)
        text = "".join(b.text for b in response.content if b.type == "text")
        calls = [ToolCall(b.id, b.name, dict(b.input)) for b in response.content if b.type == "tool_use"]
        return Reply(text, calls, response.usage.input_tokens, response.usage.output_tokens)


# --- Gemini ------------------------------------------------------------------


def _to_gemini_contents(messages: list[dict[str, Any]]) -> list[Any]:
    from google.genai import types

    contents: list[types.Content] = []
    for m in messages:
        if m["role"] == "assistant":
            parts = []
            if m.get("content"):
                parts.append(types.Part(text=m["content"]))
            for c in m.get("tool_calls") or []:
                parts.append(
                    types.Part(
                        function_call=types.FunctionCall(id=c.id, name=c.name, args=c.arguments),
                        thought_signature=c.extra.get("thought_signature"),
                    )
                )
            contents.append(types.Content(role="model", parts=parts))
        elif m["role"] == "tool":
            part = types.Part.from_function_response(
                name=m["name"], response={"result": m["content"]}, id=m["tool_call_id"]
            )
            # Gemini solo acepta los roles user y model: los resultados de
            # herramienta van en un turno user, todos juntos.
            last = contents[-1] if contents else None
            if last and last.role == "user" and last.parts[0].function_response:
                last.parts.append(part)
            else:
                contents.append(types.Content(role="user", parts=[part]))
        else:
            contents.append(types.Content(role="user", parts=[types.Part(text=m["content"])]))
    return contents


class GeminiProvider:
    def __init__(self, model: str) -> None:
        from google import genai

        self.client = genai.Client(api_key=_require_key("gemini"))
        self.model = model

    def chat(self, messages, tools):
        from google.genai import types

        system, rest = _split_system(messages)
        config = types.GenerateContentConfig(
            system_instruction=system,
            # El curso ejecuta las herramientas en su propio bucle, no el SDK.
            automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
        )
        if tools:
            config.tools = [
                types.Tool(
                    function_declarations=[
                        types.FunctionDeclaration(
                            name=t["name"], description=t["description"], parameters_json_schema=t["parameters"]
                        )
                        for t in tools
                    ]
                )
            ]
        response = self.client.models.generate_content(
            model=self.model, contents=_to_gemini_contents(rest), config=config
        )
        text, calls = "", []
        parts = []
        if response.candidates and response.candidates[0].content:
            parts = response.candidates[0].content.parts or []
        for i, part in enumerate(parts):
            if part.function_call:
                fc = part.function_call
                extra = {"thought_signature": part.thought_signature} if part.thought_signature else {}
                calls.append(ToolCall(fc.id or f"{fc.name}-{i}", fc.name, dict(fc.args or {}), extra))
            elif part.text and not part.thought:
                text += part.text
        usage = response.usage_metadata
        return Reply(text, calls, usage.prompt_token_count or 0, usage.candidates_token_count or 0)


# --- Proveedor falso para las pruebas ---------------------------------------


class FakeProvider:
    """Devuelve respuestas guionizadas, en orden, sin llamar a ningún servicio.

    Guarda los mensajes que recibe en cada llamada para que las pruebas
    puedan comprobar qué se envió al modelo. Si una respuesta del guion es
    una excepción, la lanza: así se prueba qué hace un programa cuando la
    API falla.
    """

    def __init__(self, replies: list[Reply | str | Exception]) -> None:
        self.replies = [Reply(text=r) if isinstance(r, str) else r for r in replies]
        self.calls: list[list[dict[str, Any]]] = []

    def chat(self, messages, tools):
        self.calls.append([dict(m) for m in messages])
        if not self.replies:
            raise RuntimeError("El proveedor falso se ha quedado sin respuestas guionizadas")
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply


# --- Interfaz pública ------------------------------------------------------

_PROVIDERS = {
    "gemini": GeminiProvider,
    "mistral": MistralProvider,
    "anthropic": AnthropicProvider,
    "openai": OpenAIProvider,
    "ollama": OllamaProvider,
}


def get_provider(name: str | None = None, model: str | None = None) -> Provider:
    """Crea el proveedor indicado o, si no se indica, el de LLM_PROVIDER."""
    name = (name or os.environ.get("LLM_PROVIDER") or DEFAULT_PROVIDER).lower()
    if name not in _PROVIDERS:
        raise ValueError(f"Proveedor desconocido: {name}. Opciones: {', '.join(_PROVIDERS)}")
    model = model or os.environ.get("LLM_MODEL") or DEFAULT_MODELS[name]
    return _PROVIDERS[name](model)


def chat(
    messages: list[dict[str, Any]],
    tools: list[dict[str, Any]] | None = None,
    provider: Provider | None = None,
) -> Reply:
    """Envía la conversación al modelo y devuelve su respuesta."""
    return (provider or get_provider()).chat(messages, tools)


def ask(prompt: str, provider: Provider | None = None) -> str:
    """Hace una sola pregunta y devuelve el texto de la respuesta."""
    return chat([{"role": "user", "content": prompt}], provider=provider).text
