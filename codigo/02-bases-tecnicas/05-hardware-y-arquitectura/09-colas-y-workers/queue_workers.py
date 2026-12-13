"""Una cola de trabajos y varios workers que la vacían, con reintentos.

Simula que cada trabajo es una llamada lenta a un LLM que a veces falla.

Desde codigo/:

    uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/09-colas-y-workers/queue_workers.py
    uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/09-colas-y-workers/queue_workers.py --workers 1
"""

import argparse
import queue
import random
import threading
import time

MAX_ATTEMPTS = 3


class TemporaryError(Exception):
    """Un fallo que puede desaparecer si se reintenta, como un error 503 del proveedor."""


def describe(creature: str, rng: random.Random) -> str:
    """Hace como si llamara a un LLM: tarda un poco y, a veces, falla."""
    time.sleep(0.2)
    if rng.random() < 0.3:
        raise TemporaryError("el proveedor no responde")
    return f"descripción de {creature}"


def worker(name: str, jobs: queue.Queue, results: dict, failed: list, rng: random.Random, log) -> None:
    """Saca trabajos de la cola hasta que se vacía. Si uno falla, lo devuelve a la cola."""
    while True:
        try:
            creature, attempt = jobs.get_nowait()
        except queue.Empty:
            return
        try:
            results[creature] = describe(creature, rng)
            log(f"{name}: {creature} hecho")
        except TemporaryError:
            if attempt < MAX_ATTEMPTS:
                log(f"{name}: {creature} falló (intento {attempt}), vuelve a la cola")
                jobs.put((creature, attempt + 1))
            else:
                log(f"{name}: {creature} falló {MAX_ATTEMPTS} veces, se aparta")
                failed.append(creature)
        finally:
            jobs.task_done()


def run(creatures: list[str], workers: int, seed: int = 0, log=print) -> tuple[dict, list]:
    """Mete todos los trabajos en la cola, arranca los workers y espera a que terminen."""
    jobs: queue.Queue = queue.Queue()
    for creature in creatures:
        jobs.put((creature, 1))
    results: dict = {}
    failed: list = []
    lock = threading.Lock()
    rng = random.Random(seed)

    def safe_log(message: str) -> None:
        with lock:
            log(message)

    threads = [threading.Thread(target=worker, args=(f"worker {i + 1}", jobs, results, failed, rng, safe_log))
               for i in range(workers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return results, failed


def main() -> None:
    parser = argparse.ArgumentParser(description="Cola y workers")
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()

    creatures = ["hidra", "harpías", "quimera", "basilisco", "draugr", "troles", "lindworm", "cuélebre", "trasgu"]
    start = time.perf_counter()
    results, failed = run(creatures, args.workers, seed=3)
    seconds = time.perf_counter() - start
    print(f"\nHechos: {len(results)}. Apartados: {len(failed)}. Workers: {args.workers}. Tiempo: {seconds:.1f} s")


if __name__ == "__main__":
    main()
