"""Aprender el peso de la fórmula del nivel de desafío con descenso de gradiente.

La plantilla de las fichas calcula el nivel base como la suma de los cinco
atributos por 0,3. Aquí el programa busca ese peso por su cuenta, a partir de
los niveles de las 22 fichas, y lo compara con el 0,3.

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/02-matematicas-para-ia/09-descenso-de-gradiente-aprender-bajando-la-pendiente/gradient_descent.py
"""

from collections.abc import Callable

import numpy as np

from comun.canon import challenge_levels, load_canon


def loss(weight: float, sums: np.ndarray, levels: np.ndarray) -> float:
    """El error cuadrático medio de predecir cada nivel como weight * suma de atributos."""
    return float(((weight * sums - levels) ** 2).mean())


def numeric_derivative(f: Callable[[float], float], x: float, h: float = 1e-3) -> float:
    """La pendiente de f en x: cuánto cambia f al mover x un poco, dividido por ese poco."""
    return (f(x + h) - f(x)) / h


def numeric_gradient(f: Callable[[np.ndarray], float], point: np.ndarray, h: float = 1e-3) -> np.ndarray:
    """El gradiente: la derivada respecto a cada variable, moviendo una y dejando quietas las demás."""
    gradient = np.zeros(len(point))
    for i in range(len(point)):
        step = np.zeros(len(point))
        step[i] = h
        gradient[i] = (f(point + step) - f(point)) / h
    return gradient


def loss_derivative(weight: float, sums: np.ndarray, levels: np.ndarray) -> float:
    """La derivada exacta de la pérdida respecto al peso: 2 * media((w * suma - nivel) * suma)."""
    return float(2 * ((weight * sums - levels) * sums).mean())


def descend(
    sums: np.ndarray, levels: np.ndarray, learning_rate: float, steps: int, weight: float = 0.0
) -> list[tuple[float, float]]:
    """Baja por la pendiente de la pérdida y devuelve el peso y la pérdida de cada paso."""
    history = []
    for _ in range(steps):
        history.append((weight, loss(weight, sums, levels)))
        weight = weight - learning_rate * loss_derivative(weight, sums, levels)
    history.append((weight, loss(weight, sums, levels)))
    return history


if __name__ == "__main__":
    _, matrix, cards = load_canon()
    sums, levels = matrix.sum(axis=1), challenge_levels(cards)

    print(f"Pérdida con el 0,3 de la plantilla: {loss(0.3, sums, levels):.2f}")
    slope = numeric_derivative(lambda w: loss(w, sums, levels), 0.3)
    print(f"Pendiente de la pérdida en 0,3: {slope:.1f} (negativa: subir el peso reduce el error)")

    for rate in [0.0001, 0.0005, 0.001, 0.0012]:
        history = descend(sums, levels, rate, steps=30)
        steps = ", ".join(f"{w:.3f}" for w, _ in history[:6])
        final_weight, final_loss = history[-1]
        print(f"Tasa {rate}: pesos {steps}...  tras 30 pasos: peso {final_weight:.4g}, pérdida {final_loss:.4g}")
