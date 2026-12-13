"""Un bucle agéntico mínimo que responde preguntas sobre el canon de El Bestiario.

El bucle repite tres pasos hasta que el modelo responde con texto:
1. Llamar al LLM con la conversación y la descripción de las herramientas.
2. Si el modelo pide una herramienta, ejecutarla y añadir el resultado.
3. Repetir, con un máximo de pasos para que no se quede dando vueltas.

Uso, desde la carpeta codigo/:
    uv run python 02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/agent.py "¿Qué criaturas de los Fiordos Grises son hostiles?"
"""

import sys
from pathlib import Path
from typing import Any

import yaml

from comun.llm import Provider, chat, tool_result

# Las fichas del canon están en proyectos/el-bestiario/criaturas, en la raíz del repositorio.
CANON_DIR = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "criaturas"

SYSTEM_PROMPT = (
    "Eres el bibliotecario de El Bestiario, el compendio de criaturas de Confluencia. "
    "Responde en castellano y solo con datos que obtengas de las herramientas. "
    "Si las herramientas no tienen el dato, dilo."
)

MAX_STEPS = 6


# --- Las herramientas: funciones normales de Python -------------------------


def read_card(path: Path) -> dict[str, Any]:
    """Lee el frontmatter YAML de una ficha de criatura."""
    text = path.read_text(encoding="utf-8")
    # El frontmatter va entre las dos primeras líneas "---".
    _, frontmatter, _ = text.split("---", 2)
    return yaml.safe_load(frontmatter)


def list_creatures(region: str | None = None) -> list[dict[str, str]]:
    """Devuelve el identificador, el nombre, la región y el comportamiento de cada criatura."""
    creatures = []
    for path in sorted(CANON_DIR.glob("*.md")):
        if path.name.startswith("_"):  # la plantilla no es una criatura
            continue
        card = read_card(path)
        if region is None or card["region"] == region:
            creatures.append(
                {
                    "id": card["id"],
                    "nombre": card["nombre"],
                    "region": card["region"],
                    "comportamiento": card["tradicion"]["comportamiento"],
                }
            )
    return creatures


def get_creature(creature_id: str) -> dict[str, Any]:
    """Devuelve la ficha completa de una criatura, o un error si no existe."""
    path = CANON_DIR / f"{creature_id}.md"
    if not path.exists():
        return {"error": f"No hay ninguna criatura con el identificador '{creature_id}'"}
    return read_card(path)


# --- La descripción de las herramientas para el modelo ----------------------

REGIONS = [
    "islas-aureas",
    "fiordos-grises",
    "brumas-verdes",
    "branas",
    "bosques-de-abedul",
    "islas-del-alba",
    "tierra-entre-rios",
]

TOOLS = [
    {
        "name": "list_creatures",
        "description": (
            "Lista las criaturas del canon con su identificador, nombre, región y comportamiento. "
            "Sin región, lista todas."
        ),
        "parameters": {
            "type": "object",
            "properties": {"region": {"type": "string", "enum": REGIONS}},
        },
    },
    {
        "name": "get_creature",
        "description": "Devuelve la ficha completa de una criatura: tradición, fuentes y atributos de juego.",
        "parameters": {
            "type": "object",
            "properties": {"creature_id": {"type": "string", "description": "Por ejemplo, 'hidra'"}},
            "required": ["creature_id"],
        },
    },
]

# Qué función de Python corresponde a cada nombre de herramienta.
TOOL_FUNCTIONS = {
    "list_creatures": list_creatures,
    "get_creature": get_creature,
}


def run_tool(name: str, arguments: dict[str, Any]) -> Any:
    """Ejecuta la herramienta que pide el modelo y devuelve su resultado."""
    function = TOOL_FUNCTIONS.get(name)
    if function is None:
        return {"error": f"La herramienta '{name}' no existe"}
    try:
        return function(**arguments)
    except TypeError as error:  # argumentos que la función no admite
        return {"error": f"Argumentos no válidos para '{name}': {error}"}


# --- El bucle ---------------------------------------------------------------


def run_agent(question: str, provider: Provider | None = None, max_steps: int = MAX_STEPS) -> str:
    """Responde la pregunta usando las herramientas tantas veces como haga falta."""
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]
    for step in range(max_steps):
        reply = chat(messages, tools=TOOLS, provider=provider)
        if not reply.tool_calls:
            return reply.text  # el modelo ya tiene la respuesta
        messages.append(reply.as_message())
        for call in reply.tool_calls:
            print(f"  [paso {step + 1}] {call.name}({call.arguments})", file=sys.stderr)
            messages.append(tool_result(call, run_tool(call.name, call.arguments)))
    return f"No he llegado a una respuesta en {max_steps} pasos."


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or input("Pregunta sobre El Bestiario: ")
    print(run_agent(question))
