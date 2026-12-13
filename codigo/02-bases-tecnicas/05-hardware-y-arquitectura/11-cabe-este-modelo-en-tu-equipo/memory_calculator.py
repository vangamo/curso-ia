"""¿Cabe este modelo en tu equipo? Una calculadora de memoria para inferencia.

Desde codigo/:

    uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/11-cabe-este-modelo-en-tu-equipo/memory_calculator.py mistral-7b
    uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/11-cabe-este-modelo-en-tu-equipo/memory_calculator.py lfm3-1.7b --contexto 32768
    uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/11-cabe-este-modelo-en-tu-equipo/memory_calculator.py --parametros 70

La estimación es aproximada: sirve para saber si un modelo cabe, no para medir al megabyte.
"""

import argparse
import os
import shutil
import subprocess
from dataclasses import dataclass

import httpx
import psutil

GB = 1e9  # gigabytes decimales, como los que dan los fabricantes y Ollama

# Bytes que ocupa cada parámetro según la precisión (lección 02-05-04)
BYTES_PER_PARAMETER = {"FP32": 4.0, "BF16": 2.0, "INT8": 1.0, "INT4": 0.5}

# La caché de claves y valores se guarda normalmente en 16 bits, aunque los pesos estén cuantizados
KV_CACHE_BYTES = 2.0

# Margen para el motor de inferencia, las activaciones y lo que la fórmula no cuenta
OVERHEAD = 0.20


@dataclass
class Model:
    name: str
    parameters: float  # número total de parámetros
    attention_layers: int  # capas que guardan caché de claves y valores
    kv_heads: int  # cabezas de claves y valores por capa
    head_dim: int  # tamaño de cada cabeza


# Datos de los config.json de cada modelo en Hugging Face, diciembre de 2026.
# LFM3 y Qwen3.5 son híbridos: solo algunas de sus capas son de atención y guardan caché.
MODELS = {
    "lfm3-1.7b": Model("LFM3 1.7B", 1_728_801_536, attention_layers=11, kv_heads=4, head_dim=128),
    "mistral-7b": Model("Mistral 7B v0.3", 7_248_023_552, attention_layers=32, kv_heads=8, head_dim=128),
    "qwen3.5-9b": Model("Qwen3.5 9B", 9_653_104_368, attention_layers=8, kv_heads=4, head_dim=256),
}


def weights_bytes(parameters: float, precision: str) -> float:
    """Memoria de los pesos: parámetros por bytes por parámetro."""
    return parameters * BYTES_PER_PARAMETER[precision]


def kv_cache_bytes(model: Model, context: int, kv_bytes: float = KV_CACHE_BYTES) -> float:
    """Memoria de la caché de claves y valores para un contexto de `context` tokens.

    Por cada token y cada capa de atención se guardan dos vectores (la clave y el valor),
    con kv_heads cabezas de head_dim números cada una.
    """
    return 2 * model.attention_layers * model.kv_heads * model.head_dim * context * kv_bytes


def total_bytes(model: Model, precision: str, context: int) -> float:
    """Pesos más caché, más el margen."""
    return (weights_bytes(model.parameters, precision) + kv_cache_bytes(model, context)) * (1 + OVERHEAD)


def best_precision(model: Model, context: int, available: float) -> str | None:
    """La precisión más alta con la que el modelo cabe, o None si no cabe con ninguna."""
    for precision in BYTES_PER_PARAMETER:  # de más a menos precisión
        if total_bytes(model, precision, context) <= available:
            return precision
    return None


def system_memory() -> dict[str, float]:
    """La RAM total y disponible y, si hay una GPU de NVIDIA, su memoria."""
    ram = psutil.virtual_memory()
    memory = {"ram_total": ram.total, "ram_available": ram.available}
    if shutil.which("nvidia-smi"):
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader,nounits"],
            capture_output=True, text=True,
        )
        if result.returncode == 0 and result.stdout.strip():
            # nvidia-smi da MiB; si hay varias GPU, se toma la primera
            memory["vram_total"] = float(result.stdout.splitlines()[0]) * 1024 * 1024
    return memory


def ollama_loaded_models(host: str, client: httpx.Client | None = None) -> list[dict]:
    """Los modelos cargados en Ollama ahora mismo, con la memoria que ocupan de verdad."""
    client = client or httpx.Client(timeout=5)
    try:
        models = client.get(f"{host}/api/ps").json()["models"]
    except (httpx.HTTPError, KeyError, ValueError):
        return []
    return [{"name": m["name"], "size": m["size"], "size_vram": m.get("size_vram", 0),
             "context": m.get("context_length")} for m in models]


def main() -> None:
    parser = argparse.ArgumentParser(description="¿Cabe este modelo en tu equipo?")
    parser.add_argument("modelo", nargs="?", choices=MODELS, help="un modelo de la lista")
    parser.add_argument("--parametros", type=float, help="o un tamaño en miles de millones de parámetros")
    parser.add_argument("--contexto", type=int, default=4096, help="longitud de contexto en tokens")
    args = parser.parse_args()

    if args.parametros:
        # Sin datos de arquitectura, se toma la caché de un modelo clásico de tamaño parecido
        model = Model(f"{args.parametros:g}B", args.parametros * 1e9, attention_layers=32, kv_heads=8, head_dim=128)
    else:
        model = MODELS[args.modelo or "lfm3-1.7b"]

    memory = system_memory()
    print(f"Tu equipo: {memory['ram_total'] / GB:.1f} GB de RAM, {memory['ram_available'] / GB:.1f} GB disponibles", end="")
    print(f"; GPU con {memory['vram_total'] / GB:.1f} GB" if "vram_total" in memory else "; sin GPU de NVIDIA")

    print(f"\n{model.name}, {model.parameters / 1e9:.2f} mil millones de parámetros, contexto de {args.contexto} tokens")
    print(f"Caché de claves y valores: {kv_cache_bytes(model, args.contexto) / GB:.2f} GB")
    print(f"{'Precisión':<10}{'Pesos':>11}{'Total':>11}")
    for precision in BYTES_PER_PARAMETER:
        print(f"{precision:<10}{weights_bytes(model.parameters, precision) / GB:>8.1f} GB"
              f"{total_bytes(model, precision, args.contexto) / GB:>8.1f} GB")

    budgets = [("la GPU", memory.get("vram_total")), ("la RAM total", memory["ram_total"]),
               ("la RAM disponible ahora", memory["ram_available"])]
    for label, available in budgets:
        if available:
            best = best_precision(model, args.contexto, available)
            print(f"En {label}: " + (f"cabe en {best}" if best else "no cabe con ninguna precisión"))

    loaded = ollama_loaded_models(os.environ.get("OLLAMA_HOST") or "http://localhost:11434")
    for m in loaded:
        print(f"\nOllama tiene cargado {m['name']}: ocupa {m['size'] / GB:.2f} GB de verdad "
              f"({m['size_vram'] / GB:.2f} GB en la GPU), con contexto de {m['context']}")


if __name__ == "__main__":
    main()
