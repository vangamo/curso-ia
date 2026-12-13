"""La misma multiplicación de matrices, con bucles de Python y con NumPy.

Desde codigo/:

    uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/01-por-que-la-ia-necesita-hardware-especial/matrix_speed.py
"""

import time

import numpy as np

N = 200  # matrices de 200 x 200: 8 millones de multiplicaciones

rng = np.random.default_rng(0)
a = rng.random((N, N))
b = rng.random((N, N))

# Con bucles: cada elemento del resultado es el producto escalar de una fila por una columna
a_list, b_list = a.tolist(), b.tolist()
start = time.perf_counter()
loops = [[sum(a_list[i][k] * b_list[k][j] for k in range(N)) for j in range(N)] for i in range(N)]
python_seconds = time.perf_counter() - start

# Con NumPy: la misma operación, hecha por una biblioteca optimizada que usa todos los núcleos
start = time.perf_counter()
fast = a @ b
numpy_seconds = time.perf_counter() - start

print(f"Bucles de Python: {python_seconds:.2f} s")
print(f"NumPy:            {numpy_seconds * 1000:.2f} ms")
print(f"NumPy es {python_seconds / numpy_seconds:.0f} veces más rápido, y el resultado es el mismo: {np.allclose(loops, fast)}")
