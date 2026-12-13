"""De puntuaciones a probabilidades con softmax, y elegir la siguiente palabra.

Las puntuaciones son inventadas, y dan la misma distribución que la tabla de la
lección 01-01-04 para "El basilisco petrifica con su...".

Ejecútalo desde codigo/:

    uv run python 02-bases-tecnicas/02-matematicas-para-ia/11-de-puntuaciones-a-probabilidades-softmax/softmax.py
"""

import numpy as np

WORDS = ["mirada", "aliento", "veneno", "canto", "(el resto)"]
SCORES = np.array([5.0, 2.9, 2.5, 0.7, 3.0])


def softmax(scores: np.ndarray, temperature: float = 1.0) -> np.ndarray:
    """Convierte puntuaciones en probabilidades positivas que suman 1."""
    scaled = scores / temperature
    # Restar el máximo no cambia el resultado y evita desbordar exp() con puntuaciones grandes
    exps = np.exp(scaled - scaled.max())
    return exps / exps.sum()


def sample(words: list[str], probabilities: np.ndarray, rng: np.random.Generator) -> str:
    """Elige una palabra al azar, cada una con su probabilidad."""
    return str(rng.choice(words, p=probabilities))


if __name__ == "__main__":
    probabilities = softmax(SCORES)
    for word, score, p in zip(WORDS, SCORES, probabilities):
        print(f"{word:12} puntuación {score:4.1f}  probabilidad {p:6.1%}")

    rng = np.random.default_rng(seed=8)
    print("Diez muestras:", ", ".join(sample(WORDS, probabilities, rng) for _ in range(10)))

    for temperature in [0.5, 1.0, 2.0]:
        print(f"Temperatura {temperature}: mirada {softmax(SCORES, temperature)[0]:.0%}")
