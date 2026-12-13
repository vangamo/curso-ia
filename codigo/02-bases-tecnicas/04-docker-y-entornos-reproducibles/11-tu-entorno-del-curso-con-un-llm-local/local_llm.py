"""Comprueba el LLM local del entorno del curso y lo compara con otro proveedor.

Dentro del contenedor, desde codigo/ en el anfitrión:

    docker compose exec curso uv run python 02-bases-tecnicas/04-docker-y-entornos-reproducibles/11-tu-entorno-del-curso-con-un-llm-local/local_llm.py

Con un segundo proveedor para comparar (necesita su clave en .env):

    docker compose exec curso uv run python 02-bases-tecnicas/04-docker-y-entornos-reproducibles/11-tu-entorno-del-curso-con-un-llm-local/local_llm.py mistral
"""

import os
import sys
import time

import httpx

from comun.llm import Provider, ask, get_provider

QUESTION = "¿Qué es un cuélebre? Responde en una sola frase."


def ollama_status(host: str, client: httpx.Client | None = None) -> dict:
    """La versión de Ollama y los modelos descargados, o el error si no responde."""
    client = client or httpx.Client(timeout=10)
    try:
        version = client.get(f"{host}/api/version").json()["version"]
        models = [model["name"] for model in client.get(f"{host}/api/tags").json()["models"]]
    except httpx.HTTPError as error:
        return {"ok": False, "error": f"{type(error).__name__}: {error}"}
    return {"ok": True, "version": version, "models": models}


def timed_answer(question: str, provider: Provider) -> tuple[str, float]:
    """La respuesta del modelo y los segundos que ha tardado."""
    start = time.perf_counter()
    answer = ask(question, provider=provider)
    return answer, time.perf_counter() - start


if __name__ == "__main__":
    host = os.environ.get("OLLAMA_HOST") or "http://localhost:11434"
    status = ollama_status(host)
    if not status["ok"]:
        sys.exit(f"No hay respuesta de Ollama en {host}: {status['error']}")
    print(f"Ollama {status['version']} en {host}")
    print(f"Modelos: {', '.join(status['models']) or 'ninguno (descarga uno con ollama pull)'}")

    for name in ["ollama", *sys.argv[1:]]:
        provider = get_provider(name, model=os.environ.get("LLM_MODEL") if name == "ollama" else None)
        answer, seconds = timed_answer(QUESTION, provider)
        print(f"\n[{name}, {seconds:.1f} s] {answer}")
