"""Muestra que la API no recuerda nada: cada petición lleva el historial entero.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/14-como-funciona-una-api-de-llm/stateless.py
"""

from typing import Any

from comun.llm import Provider, chat

SYSTEM_PROMPT = "Eres el bibliotecario de El Bestiario. Responde en una sola frase."


def run_turns(questions: list[str], provider: Provider | None = None) -> list[dict[str, Any]]:
    """Hace las preguntas en orden, reenviando cada vez el historial completo.

    Devuelve, por cada turno, cuántos mensajes se enviaron y los tokens que contó el proveedor.
    """
    messages: list[dict[str, Any]] = [{"role": "system", "content": SYSTEM_PROMPT}]
    turns = []
    for question in questions:
        messages.append({"role": "user", "content": question})
        reply = chat(messages, provider=provider)
        turns.append(
            {
                "sent_messages": len(messages),
                "input_tokens": reply.input_tokens,
                "output_tokens": reply.output_tokens,
                "answer": reply.text,
            }
        )
        # Sin esta línea, en el turno siguiente el modelo no sabría qué respondió
        messages.append({"role": "assistant", "content": reply.text})
    return turns


if __name__ == "__main__":
    questions = [
        "¿Qué es un kappa?",
        "¿Y qué le pasa si se le derrama el agua de la cabeza?",  # solo tiene sentido con el historial
    ]
    for number, turn in enumerate(run_turns(questions), start=1):
        print(f"Turno {number}: {turn['sent_messages']} mensajes enviados, "
              f"{turn['input_tokens']} tokens de entrada, {turn['output_tokens']} de salida")
        print(f"  {turn['answer']}")
