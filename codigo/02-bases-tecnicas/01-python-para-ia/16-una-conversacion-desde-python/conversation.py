"""Una conversación con un LLM desde la terminal, con el historial recortado.

Ejecútalo desde codigo/ y escribe "salir" para terminar:

    uv run python 02-bases-tecnicas/01-python-para-ia/16-una-conversacion-desde-python/conversation.py

Con la opción --ficha, pide al modelo una ficha de criatura en JSON y la convierte en diccionario:

    uv run python 02-bases-tecnicas/01-python-para-ia/16-una-conversacion-desde-python/conversation.py --ficha "un dragón de los Andes"
"""

import json
import sys
from typing import Any

from comun.llm import Provider, chat

SYSTEM_PROMPT = (
    "Eres el bibliotecario de El Bestiario, un compendio de criaturas del folclore. "
    "Responde en castellano, en dos o tres frases."
)
MAX_MESSAGES = 10  # sin contar el prompt de sistema: unos cinco turnos de pregunta y respuesta


def trim_history(messages: list[dict[str, Any]], max_messages: int = MAX_MESSAGES) -> list[dict[str, Any]]:
    """Conserva el prompt de sistema y solo los últimos max_messages mensajes de la conversación."""
    system = [m for m in messages if m["role"] == "system"]
    rest = [m for m in messages if m["role"] != "system"]
    recent = rest[-max_messages:]
    # La conversación recortada debe empezar con una pregunta, no con una respuesta suelta
    while recent and recent[0]["role"] != "user":
        recent = recent[1:]
    return system + recent


def run_chat(provider: Provider | None = None) -> None:
    """Conversa por la terminal hasta que el usuario escribe "salir"."""
    messages: list[dict[str, Any]] = [{"role": "system", "content": SYSTEM_PROMPT}]
    while True:
        question = input("Tú: ").strip()
        if question.lower() == "salir":
            break
        if not question:
            continue
        messages.append({"role": "user", "content": question})
        messages = trim_history(messages)
        reply = chat(messages, provider=provider)
        messages.append({"role": "assistant", "content": reply.text})
        print(f"Bibliotecario: {reply.text}\n")


CARD_PROMPT = """Inventa una criatura de fantasía a partir de esta idea: {idea}.
Responde solo con un objeto JSON, sin texto antes ni después, con estas claves:
"nombre" (texto), "region" (texto), "comportamiento" (uno de: hostil, territorial, embaucador,
travieso, neutral, protector), "rasgos" (lista de textos) y "fuerza" (número entero del 1 al 10)."""


def extract_json(text: str) -> dict[str, Any]:
    """Convierte en diccionario el JSON de una respuesta, aunque venga entre marcas de código ```."""
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]        # quita la primera línea: ``` o ```json
        text = text.rsplit("```", 1)[0]      # quita las marcas del final
    return json.loads(text)


def request_card(idea: str, provider: Provider | None = None) -> dict[str, Any]:
    """Pide al modelo una ficha en JSON y la devuelve como diccionario."""
    reply = chat([{"role": "user", "content": CARD_PROMPT.format(idea=idea)}], provider=provider)
    return extract_json(reply.text)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--ficha":
        card = request_card(sys.argv[2])
        print(json.dumps(card, ensure_ascii=False, indent=2))
        print(f"\n{card['nombre']} tiene fuerza {card['fuerza']}.")
    else:
        run_chat()
