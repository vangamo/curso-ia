"""Pregunta a un LLM y reintenta si la API falla por un motivo pasajero.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/01-python-para-ia/09-errores-y-excepciones/retry.py
"""

import time

from comun.llm import MissingKeyError, Provider, ask


def is_temporary(error: Exception) -> bool:
    """Dice si merece la pena reintentar: límite de uso (429), fallo del servidor (5xx) o red.

    Cada SDK guarda el código de estado HTTP en un atributo distinto: status_code o code.
    Si el error no trae código, suele ser un problema de red, y también se reintenta.
    """
    status = getattr(error, "status_code", None) or getattr(error, "code", None)
    if not isinstance(status, int):
        return True
    return status == 429 or status >= 500


def ask_with_retry(
    prompt: str, attempts: int = 3, wait: float = 2.0, provider: Provider | None = None
) -> str:
    """Llama a ask() y, si falla por un motivo pasajero, espera y lo vuelve a intentar.

    Lo intenta como mucho `attempts` veces. La espera se duplica tras cada fallo (2, 4, 8
    segundos...) para no saturar el servicio. Los errores que no se arreglan esperando, como
    una clave que falta o que no es válida, se lanzan en el primer intento.
    """
    if attempts < 1:
        raise ValueError("attempts tiene que ser al menos 1")
    for attempt in range(1, attempts + 1):
        try:
            return ask(prompt, provider=provider)
        except MissingKeyError:
            raise  # reintentar no sirve de nada: hay que definir la clave
        except Exception as error:
            if attempt == attempts or not is_temporary(error):
                raise  # dejamos que el error llegue a quien llamó
            print(f"Intento {attempt} fallido ({type(error).__name__}). Reintento en {wait} s...")
            time.sleep(wait)
            wait *= 2
    raise AssertionError("no se llega aquí: el bucle devuelve o lanza")


if __name__ == "__main__":
    try:
        print(ask_with_retry("¿Qué es un lindworm? Responde en una frase."))
    except MissingKeyError as error:
        print(f"No puedo preguntar: {error}")
