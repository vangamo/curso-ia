"""Precisión numérica: el mismo número en FP32, FP16 y BF16, y una cuantización a INT8.

Desde codigo/:

    uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/04-precision-numerica/precision.py
"""

import numpy as np


def to_bf16(value: float) -> float:
    """Redondea un número a BF16. NumPy no tiene BF16, así que se imita.

    BF16 son los 16 bits más altos de un FP32: el mismo exponente (el mismo rango) y una mantisa
    mucho más corta (menos precisión). Se redondea al más cercano y se descartan los 16 bits bajos.
    """
    bits = np.array([value], dtype=np.float32).view(np.uint32)
    bits = ((bits + 0x7FFF + ((bits >> 16) & 1)) >> 16) << 16
    return float(bits.view(np.float32)[0])


def quantize_int8(weights: np.ndarray) -> tuple[np.ndarray, float]:
    """Cuantización simétrica: cada peso pasa a un entero entre -127 y 127, más una escala común."""
    scale = float(np.abs(weights).max()) / 127
    return np.round(weights / scale).astype(np.int8), scale


def dequantize(quantized: np.ndarray, scale: float) -> np.ndarray:
    """Vuelve de los enteros a números con decimales, multiplicando por la escala."""
    return quantized.astype(np.float32) * scale


def main() -> None:
    print("El número 0,1 en cada precisión:")
    print(f"  FP32: {np.float32(0.1):.12f}")
    print(f"  FP16: {np.float16(0.1):.12f}")
    print(f"  BF16: {to_bf16(0.1):.12f}")

    print("\nEl número 70.000 en cada precisión:")
    print(f"  FP32: {np.float32(70000):.1f}")
    with np.errstate(over="ignore"):
        print(f"  FP16: {np.float16(70000)}   (el máximo de FP16 es {np.finfo(np.float16).max:.0f})")
    print(f"  BF16: {to_bf16(70000):.1f}")

    weights = np.array([0.42, -1.37, 0.05, 2.10, -0.88], dtype=np.float32)
    quantized, scale = quantize_int8(weights)
    restored = dequantize(quantized, scale)
    print("\nCinco pesos cuantizados a INT8:")
    print("  pesos:      ", weights)
    print("  INT8:       ", quantized)
    print("  recuperados:", restored.round(4))
    print("  error máximo:", round(float(np.abs(weights - restored).max()), 4))


if __name__ == "__main__":
    main()
