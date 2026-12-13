"""Una sola ronda de herramienta: el modelo pide una ficha, el programa la lee y se la devuelve.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/17-herramientas-el-modelo-pide-tu-codigo-ejecuta/one_tool.py
"""

from pathlib import Path
from typing import Any

import yaml

from comun.llm import Provider, chat, tool_result

CANON_DIR = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "criaturas"


def get_creature(creature_id: str) -> dict[str, Any]:
    """Devuelve el frontmatter de la ficha de una criatura, o un error si no existe."""
    path = CANON_DIR / f"{creature_id}.md"
    if not path.exists():
        return {"error": f"No hay ninguna criatura con el identificador '{creature_id}'"}
    _, frontmatter, _ = path.read_text(encoding="utf-8").split("---", 2)
    return yaml.safe_load(frontmatter)


# La descripción que recibe el modelo: nombre, para qué sirve y qué parámetros admite
GET_CREATURE_TOOL = {
    "name": "get_creature",
    "description": (
        "Devuelve la ficha de una criatura del canon de El Bestiario: región, tradición, "
        "fuentes y atributos de juego."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "creature_id": {
                "type": "string",
                "description": "Identificador en minúsculas y sin tildes, por ejemplo 'hidra' o 'cuelebre'",
            }
        },
        "required": ["creature_id"],
    },
}


def answer_with_tool(question: str, provider: Provider | None = None) -> str:
    """Hace la pregunta; si el modelo pide la herramienta, la ejecuta y vuelve a preguntar."""
    messages: list[dict[str, Any]] = [{"role": "user", "content": question}]

    # 1. Primera llamada: el modelo recibe la pregunta y la descripción de la herramienta
    reply = chat(messages, tools=[GET_CREATURE_TOOL], provider=provider)
    if not reply.tool_calls:
        return reply.text  # ha respondido sin usarla

    # 2. El modelo no ejecuta nada: devuelve qué función quiere y con qué argumentos
    messages.append(reply.as_message())
    for call in reply.tool_calls:
        print(f"  El modelo pide {call.name}({call.arguments})")
        # 3. Tu código ejecuta la función de verdad
        result = get_creature(**call.arguments) if call.name == "get_creature" else {"error": "herramienta desconocida"}
        # 4. El resultado vuelve al modelo como un mensaje más
        messages.append(tool_result(call, result))

    # 5. Segunda llamada: con el resultado en el historial, el modelo responde
    return chat(messages, tools=[GET_CREATURE_TOOL], provider=provider).text


if __name__ == "__main__":
    print(answer_with_tool("Según El Bestiario, ¿qué nivel de desafío tiene el cuélebre y en qué fuentes aparece?"))
