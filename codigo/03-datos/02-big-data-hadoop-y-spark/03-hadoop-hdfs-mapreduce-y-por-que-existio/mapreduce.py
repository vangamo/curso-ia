"""MapReduce en Python: cuenta las palabras del corpus de El Bestiario (Parte III, Módulo 2, lección 03).

Imita lo que hace Hadoop, en un solo equipo y con varios procesos en lugar de varias máquinas:

1. **Mapeo.** Cada tarea lee una parte de la entrada (aquí, una obra) y escribe un par "palabra 1"
   por cada palabra. No lo guarda en memoria: lo escribe en disco, en un fichero por reductor. La
   palabra decide el reductor, así que todas las apariciones de una palabra acaban en el mismo.
2. **Mezcla.** Cada reductor junta los ficheros que le tocan de todas las tareas de mapeo y los ordena
   por palabra, para tener juntos todos los pares de cada palabra.
3. **Reducción.** Suma los unos de cada palabra y escribe el resultado, otra vez en disco.

Desde codigo/:

    uv run python 03-datos/02-big-data-hadoop-y-spark/03-hadoop-hdfs-mapreduce-y-por-que-existio/mapreduce.py
"""

import argparse
import heapq
import multiprocessing
import shutil
import tempfile
import time
import zlib
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path

from comun.corpus import read_index, words
from comun.formato import es


def partition(word: str, reducers: int) -> int:
    """El reductor que se ocupa de una palabra. Siempre el mismo para la misma palabra.

    No sirve hash(): en Python cambia de un proceso a otro, y cada tarea de mapeo es un proceso.
    """
    return zlib.crc32(word.encode("utf-8")) % reducers


def map_task(task_id: int, path: Path, work_dir: Path, reducers: int) -> int:
    """Mapeo de una obra: escribe "palabra<TAB>1" en el fichero de su reductor. Devuelve los bytes escritos."""
    outputs = [open(work_dir / f"map-{task_id:03d}-r{r:02d}.txt", "w", encoding="utf-8") for r in range(reducers)]
    try:
        for word in words(path.read_text(encoding="utf-8")):
            outputs[partition(word, reducers)].write(f"{word}\t1\n")
    finally:
        for f in outputs:
            f.close()
    return sum(Path(f.name).stat().st_size for f in outputs)


def shuffle(work_dir: Path, reducer: int) -> Iterator[tuple[str, list[int]]]:
    """Mezcla para un reductor: junta lo que le escribieron todas las tareas de mapeo, ordenado por palabra."""
    pairs = []
    for path in sorted(work_dir.glob(f"map-*-r{reducer:02d}.txt")):
        with open(path, encoding="utf-8") as f:
            pairs.extend((word, int(count)) for word, count in (line.rstrip("\n").split("\t") for line in f))
    pairs.sort()
    for word, group in groupby(pairs, key=lambda pair: pair[0]):
        yield word, [count for _, count in group]


def reduce_task(word: str, counts: list[int]) -> tuple[str, int]:
    """Reducción de una palabra: suma sus apariciones."""
    return word, sum(counts)


def run_reducer(work_dir: Path, out_dir: Path, reducer: int) -> int:
    """Mezcla y reduce una partición, y escribe su resultado en part-r-NNNNN, como Hadoop. Devuelve los bytes."""
    path = out_dir / f"part-r-{reducer:05d}"
    with open(path, "w", encoding="utf-8") as f:
        for word, counts in shuffle(work_dir, reducer):
            word, total = reduce_task(word, counts)
            f.write(f"{word}\t{total}\n")
    return path.stat().st_size


@dataclass
class Result:
    counts: dict[str, int]
    input_bytes: int
    intermediate_bytes: int  # lo que escribe el mapeo en disco para la mezcla
    output_bytes: int
    seconds: dict[str, float]


def read_output(out_dir: Path) -> dict[str, int]:
    """Lee el resultado de todos los reductores."""
    counts = {}
    for path in sorted(out_dir.glob("part-r-*")):
        with open(path, encoding="utf-8") as f:
            for line in f:
                word, count = line.rstrip("\n").split("\t")
                counts[word] = int(count)
    return counts


def run(paths: Iterable[Path], work_dir: Path, reducers: int = 4, processes: int = 4) -> Result:
    """Ejecuta el trabajo completo: una tarea de mapeo por fichero y `reducers` reductores."""
    paths = list(paths)
    map_dir, out_dir = work_dir / "intermedio", work_dir / "salida"
    for directory in (map_dir, out_dir):
        shutil.rmtree(directory, ignore_errors=True)
        directory.mkdir(parents=True)
    seconds = {}
    # "spawn": cada proceso arranca un Python nuevo, igual en Windows, macOS y Linux
    with multiprocessing.get_context("spawn").Pool(processes) as pool:
        start = time.perf_counter()
        written = pool.starmap(map_task, [(i, path, map_dir, reducers) for i, path in enumerate(paths)])
        seconds["mapeo"] = time.perf_counter() - start
        # Hadoop no empieza a reducir hasta que acaba el último mapeo: la mezcla necesita todos los pares
        start = time.perf_counter()
        output = pool.starmap(run_reducer, [(map_dir, out_dir, r) for r in range(reducers)])
        seconds["mezcla y reducción"] = time.perf_counter() - start
    return Result(
        counts=read_output(out_dir),
        input_bytes=sum(path.stat().st_size for path in paths),
        intermediate_bytes=sum(written),
        output_bytes=sum(output),
        seconds=seconds,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Cuenta las palabras del corpus con MapReduce en Python.")
    parser.add_argument("--reductores", type=int, default=4)
    parser.add_argument("--procesos", type=int, default=4)
    args = parser.parse_args()

    works = read_index()
    with tempfile.TemporaryDirectory(prefix="mapreduce-") as tmp:
        result = run([work.path for work in works], Path(tmp), args.reductores, args.procesos)

    mb = 1024 * 1024
    print(f"{len(works)} tareas de mapeo, {args.reductores} reductores, {args.procesos} procesos")
    for phase, seconds in result.seconds.items():
        print(f"  {phase}: {es(seconds, 1)} s")
    print(f"Entrada:     {es(result.input_bytes / mb, 1):>6} MB")
    print(f"Intermedio:  {es(result.intermediate_bytes / mb, 1):>6} MB escritos en disco entre el mapeo y la reducción")
    print(f"Salida:      {es(result.output_bytes / mb, 1):>6} MB")
    total = sum(result.counts.values())
    print(f"{es(total)} palabras, {es(len(result.counts))} distintas")
    print("Las diez más frecuentes:")
    for word, count in heapq.nlargest(10, result.counts.items(), key=lambda item: (item[1], item[0])):
        print(f"  {word:10} {es(count):>7}")


if __name__ == "__main__":
    main()
