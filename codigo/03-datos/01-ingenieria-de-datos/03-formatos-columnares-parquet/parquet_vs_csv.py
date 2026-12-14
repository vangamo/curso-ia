"""Los mismos datos en CSV y en Parquet: cuánto ocupan, cuánto tardan en leerse y qué tipos conservan.

Genera un millón de avistamientos inventados de las criaturas del canon (siempre los mismos, por la
semilla) en una carpeta temporal, que se borra al terminar. Desde codigo/:

    uv run python 03-datos/01-ingenieria-de-datos/03-formatos-columnares-parquet/parquet_vs_csv.py
"""

import tempfile
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import yaml

CANON_DIR = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "criaturas"
ROWS = 1_000_000


def canon_regions(folder: Path = CANON_DIR) -> pd.DataFrame:
    """El id y la región de cada criatura, leídos del frontmatter de las fichas."""
    rows = []
    for path in sorted(folder.glob("*.md")):
        if not path.name.startswith("_"):
            card = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])
            rows.append({"id": card["id"], "region": card["region"]})
    return pd.DataFrame(rows)


def generate_sightings(rows: int = ROWS, seed: int = 42) -> pd.DataFrame:
    """Avistamientos inventados: una fila por avistamiento, con fecha, criatura, región, peligro y testigos."""
    creatures = canon_regions()
    rng = np.random.default_rng(seed)
    pick = rng.integers(0, len(creatures), rows)
    return pd.DataFrame({
        "fecha": pd.Timestamp("2020-01-01") + pd.to_timedelta(rng.integers(0, 7 * 365, rows), unit="D"),
        "criatura": creatures["id"].to_numpy()[pick],
        "region": creatures["region"].to_numpy()[pick],
        "peligro": rng.integers(1, 11, rows).astype("int16"),
        "testigos": rng.integers(1, 51, rows).astype("int16"),
    })


def best_time(function) -> float:
    """El mejor de tres intentos, en segundos: el primero suele ir más lento."""
    times = []
    for _ in range(3):
        start = time.perf_counter()
        function()
        times.append(time.perf_counter() - start)
    return min(times)


def compare(sightings: pd.DataFrame, folder: Path) -> dict[str, dict[str, float]]:
    """Escribe los datos en los dos formatos y mide tamaño, lectura completa y lectura de dos columnas."""
    csv_file, parquet_file = folder / "avistamientos.csv", folder / "avistamientos.parquet"
    sightings.to_csv(csv_file, index=False)
    sightings.to_parquet(parquet_file, index=False)  # compresión predeterminada: Snappy
    columns = ["region", "peligro"]
    return {
        "CSV": {
            "MB": csv_file.stat().st_size / 1e6,
            "todo (s)": best_time(lambda: pd.read_csv(csv_file)),
            "2 columnas (s)": best_time(lambda: pd.read_csv(csv_file, usecols=columns)),
        },
        "Parquet": {
            "MB": parquet_file.stat().st_size / 1e6,
            "todo (s)": best_time(lambda: pd.read_parquet(parquet_file)),
            "2 columnas (s)": best_time(lambda: pd.read_parquet(parquet_file, columns=columns)),
        },
    }


if __name__ == "__main__":
    sightings = generate_sightings()
    print(f"{len(sightings):,} avistamientos inventados. Las tres primeras filas:".replace(",", "."))
    print(sightings.head(3).to_string(index=False), "\n")
    with tempfile.TemporaryDirectory() as tmp:
        results = compare(sightings, Path(tmp))
        print(pd.DataFrame(results).T.round(2).to_string(), "\n")
        print("Tipos al leer el CSV:    ", dict(pd.read_csv(Path(tmp) / "avistamientos.csv", nrows=5).dtypes.astype(str)))
        print("Tipos al leer el Parquet:", dict(pd.read_parquet(Path(tmp) / "avistamientos.parquet").dtypes.astype(str)))
        print("\nEsquema guardado dentro del Parquet:")
        print(pq.read_schema(Path(tmp) / "avistamientos.parquet").remove_metadata())
