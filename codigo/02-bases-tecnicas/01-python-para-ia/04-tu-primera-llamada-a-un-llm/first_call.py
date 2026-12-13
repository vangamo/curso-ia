"""Tu primera llamada a un LLM: una pregunta y su respuesta.

Antes, guarda tu clave en codigo/.env (lo explica la lección). Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/04-tu-primera-llamada-a-un-llm/first_call.py
"""

from comun.llm import ask

# La pregunta es un texto normal: cámbiala por la que quieras
question = "Describe en dos frases al cuélebre, el dragón del folclore asturiano."

# ask() envía la pregunta al proveedor que elijas en .env y devuelve el texto de la respuesta
answer = ask(question)

print(f"Pregunta: {question}")
print(f"Respuesta: {answer}")
