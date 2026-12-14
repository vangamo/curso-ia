"""Pipeline del catálogo de criaturas de El Bestiario: extraer, transformar, validar y cargar.

Lee las fichas del canon y las completa con Wikidata. Después comprueba la calidad de los datos
y escribe el catálogo en proyectos/el-bestiario/datos/, en Parquet, en CSV y en una base de
DuckDB.

Ejecútalo desde codigo/:

    uv run python 03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/pipeline.py

Por defecto usa la copia guardada de Wikidata (wikidata.json), así que funciona sin red y da
siempre el mismo resultado. Para actualizar antes esa copia desde Wikidata, con red:

    uv run python 03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/pipeline.py --actualizar-wikidata
"""

import argparse
import datetime
import json
import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import duckdb
import httpx
import pandas as pd
import yaml

LESSON_DIR = Path(__file__).resolve().parent
REPO_DIR = Path(__file__).resolve().parents[4]
CANON_DIR = REPO_DIR / "proyectos" / "el-bestiario" / "criaturas"
OUTPUT_DIR = REPO_DIR / "proyectos" / "el-bestiario" / "datos"
SOURCES_FILE = LESSON_DIR / "fuentes.yaml"
SNAPSHOT_FILE = LESSON_DIR / "wikidata.json"

WIKIDATA_API = "https://www.wikidata.org/w/api.php"
# Wikidata pide que cada programa se identifique. En un proyecto tuyo, pon su nombre y una
# forma de contactar contigo; aquí va uno genérico del curso, sin datos personales.
USER_AGENT = "curso-ia-avanzada/0.1 (ejemplo docente de pipeline de datos)"

# Valores válidos según la plantilla de las fichas (proyectos/el-bestiario/criaturas/_plantilla.md)
REGIONS = ["islas-aureas", "fiordos-grises", "brumas-verdes", "branas", "bosques-de-abedul",
           "islas-del-alba", "tierra-entre-rios"]
ATTRIBUTES = ["fuerza", "agilidad", "astucia", "resistencia", "magia"]
SIZE_MODIFIER = {"diminuto": -2, "pequeno": -1, "mediano": 0, "grande": 1, "enorme": 2}
DANGEROUS_TRAITS = {"varias-cabezas", "regeneracion", "veneno", "mirada-letal", "aliento-toxico",
                    "aliento-de-fuego", "fuerza-sobrehumana", "arrastra-al-agua"}
REQUIRED = ["id", "nombre", "region", "origen", "tipo", "tamano", "comportamiento"]
LIST_COLUMNS = ["fuentes", "habitat", "rasgos", "parte_de_wikidata"]
WIKIDATA_ID = re.compile(r"^Q[1-9][0-9]*$")


# --- 1. Extraer ---------------------------------------------------------------------------


def read_cards(folder: Path = CANON_DIR) -> list[dict[str, Any]]:
    """Lee el frontmatter de todas las fichas del canon, salvo la plantilla. No modifica nada."""
    cards = []
    for path in sorted(folder.glob("*.md")):
        if not path.name.startswith("_"):
            _, frontmatter, _ = path.read_text(encoding="utf-8").split("---", 2)
            cards.append(yaml.safe_load(frontmatter))
    return cards


def read_sources(path: Path = SOURCES_FILE) -> dict[str, str | None]:
    """Lee el identificador de Wikidata elegido para cada criatura."""
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def read_snapshot(path: Path = SNAPSHOT_FILE) -> dict[str, Any]:
    """Lee la copia guardada de Wikidata."""
    return json.loads(path.read_text(encoding="utf-8"))


def _get_entities(client: httpx.Client, ids: list[str], props: str) -> dict[str, Any]:
    """Pide a Wikidata varios elementos en una sola petición, y espera si nos pide calma."""
    params = {"action": "wbgetentities", "ids": "|".join(ids), "props": props,
              "languages": "es|en", "sitefilter": "eswiki", "format": "json"}
    for attempt in range(3):
        response = client.get(WIKIDATA_API, params=params)
        if response.status_code != 429:  # 429: "demasiadas peticiones"
            response.raise_for_status()
            return response.json()["entities"]
        time.sleep(int(response.headers.get("retry-after", "10")))
    response.raise_for_status()
    return {}


def download_wikidata(ids: list[str], client: httpx.Client | None = None) -> dict[str, Any]:
    """Descarga de Wikidata lo que usa el pipeline y lo devuelve listo para guardar como copia.

    De cada elemento se guarda solo lo que se usa: el nombre y la descripción en castellano y en
    inglés, de qué es parte (la propiedad P361, que suele ser su mitología) y el título de su
    artículo en la Wikipedia en castellano, si lo tiene.
    """
    client = client or httpx.Client(headers={"User-Agent": USER_AGENT}, timeout=60)
    entities = {}
    for start in range(0, len(ids), 50):  # la API acepta hasta 50 elementos por petición
        found = _get_entities(client, ids[start:start + 50], "labels|descriptions|claims|sitelinks")
        for qid, entity in found.items():
            claims = entity.get("claims", {})
            entities[qid] = {
                "nombre": {lang: v["value"] for lang, v in sorted(entity.get("labels", {}).items())},
                "descripcion": {lang: v["value"] for lang, v in sorted(entity.get("descriptions", {}).items())},
                "parte_de": [c["mainsnak"]["datavalue"]["value"]["id"]
                             for c in claims.get("P361", []) if "datavalue" in c["mainsnak"]],
                "articulo_es": entity.get("sitelinks", {}).get("eswiki", {}).get("title"),
            }
    # Los nombres de los elementos de los que son parte, para no guardar solo su "Q..."
    related_ids = sorted({qid for e in entities.values() for qid in e["parte_de"]})
    related = {}
    for start in range(0, len(related_ids), 50):
        found = _get_entities(client, related_ids[start:start + 50], "labels")
        for qid, entity in found.items():
            related[qid] = {lang: v["value"] for lang, v in sorted(entity.get("labels", {}).items())}
    return {
        "fuente": "Wikidata, https://www.wikidata.org (API wbgetentities)",
        "licencia": "CC0 1.0: dominio público, sin obligación de atribución",
        "descargado": datetime.date.today().isoformat(),
        "elementos": dict(sorted(entities.items())),
        "relacionados": dict(sorted(related.items())),
    }


def extract(canon_dir: Path = CANON_DIR, sources_file: Path = SOURCES_FILE,
            snapshot_file: Path = SNAPSHOT_FILE) -> tuple[list[dict[str, Any]], dict[str, str | None], dict[str, Any]]:
    """Paso 1: lee las tres entradas del pipeline: las fichas, las fuentes y la copia de Wikidata."""
    return read_cards(canon_dir), read_sources(sources_file), read_snapshot(snapshot_file)


# --- 2. Transformar -----------------------------------------------------------------------


def transform(cards: list[dict[str, Any]], sources: dict[str, str | None],
              wikidata: dict[str, Any]) -> pd.DataFrame:
    """Paso 2: aplana cada ficha en una fila y le añade sus datos de Wikidata, unidos por el id."""
    elements, related = wikidata["elementos"], wikidata["relacionados"]
    rows = []
    for card in cards:
        tradition, game = card.get("tradicion", {}), card.get("juego", {})
        qid = sources.get(card.get("id"))
        element = elements.get(qid, {}) if qid else {}
        # P361 ("es parte de"): suele ser su mitología, pero no siempre. El nombre, en castellano
        # si lo hay; si no, en inglés
        part_of = [related.get(q, {}).get("es") or related.get(q, {}).get("en") or q
                   for q in element.get("parte_de", [])]
        rows.append({
            "id": card.get("id"),
            "nombre": card.get("nombre"),
            "region": card.get("region"),
            "origen": tradition.get("origen"),
            "fuentes": list(tradition.get("fuentes") or []),
            "tipo": tradition.get("tipo"),
            "tamano": tradition.get("tamano"),
            "habitat": list(tradition.get("habitat") or []),
            "comportamiento": tradition.get("comportamiento"),
            "rasgos": list(tradition.get("rasgos") or []),
            **{attribute: game.get(attribute) for attribute in ATTRIBUTES},
            "nivel_desafio": game.get("nivel_desafio"),
            "wikidata_id": qid,
            "nombre_es_wikidata": element.get("nombre", {}).get("es"),
            "nombre_en_wikidata": element.get("nombre", {}).get("en"),
            "descripcion_es_wikidata": element.get("descripcion", {}).get("es"),
            "parte_de_wikidata": part_of,
            "articulo_wikipedia_es": element.get("articulo_es"),
        })
    table = pd.DataFrame(rows)
    # Los atributos son enteros que pueden faltar en una ficha mal escrita: "Int64" admite huecos
    for column in [*ATTRIBUTES, "nivel_desafio"]:
        table[column] = table[column].astype("Int64")
    return table.sort_values("id", ignore_index=True)


# --- 3. Validar ---------------------------------------------------------------------------


@dataclass
class QualityReport:
    """Lo que encuentra la validación: los errores detienen el pipeline; los avisos, no."""

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


class DataQualityError(Exception):
    """Los datos tienen errores que impiden cargar el catálogo."""


def expected_challenge_level(row: pd.Series) -> int:
    """El nivel de desafío que da la fórmula de la plantilla, antes del ajuste a mano."""
    level = (sum(row[a] for a in ATTRIBUTES) * 0.3
             + SIZE_MODIFIER.get(row["tamano"], 0)
             + sum(1 for trait in row["rasgos"] if trait in DANGEROUS_TRAITS)
             + (1 if row["comportamiento"] == "hostil" else 0))
    return max(1, min(20, round(level)))


def validate(table: pd.DataFrame) -> QualityReport:
    """Paso 3: comprueba la calidad del catálogo y devuelve los errores y los avisos."""
    report = QualityReport()
    # Unicidad: cada criatura, una sola vez
    for duplicated in sorted(table.loc[table["id"].duplicated(), "id"].dropna().unique()):
        report.errors.append(f"{duplicated}: el id está repetido")
    for _, row in table.iterrows():
        name = row["id"] if isinstance(row["id"], str) and row["id"] else "(sin id)"
        # Completitud: los campos obligatorios, llenos
        for column in REQUIRED:
            if pd.isna(row[column]) or row[column] == "":
                report.errors.append(f"{name}: falta {column}")
        # Validez: valores dentro de lo que permite la plantilla
        if isinstance(row["region"], str) and row["region"] not in REGIONS:
            report.errors.append(f"{name}: la región {row['region']!r} no es del canon")
        attributes_ok = True
        for attribute in ATTRIBUTES:
            value = row[attribute]
            if pd.isna(value) or not 1 <= value <= 10:
                report.errors.append(f"{name}: {attribute} debe ser un entero de 1 a 10, y es {value}")
                attributes_ok = False
        if pd.isna(row["nivel_desafio"]) or not 1 <= row["nivel_desafio"] <= 20:
            report.errors.append(f"{name}: nivel_desafio debe estar entre 1 y 20")
            attributes_ok = False
        qid = row["wikidata_id"]
        if pd.isna(qid):
            report.warnings.append(f"{name}: sin identificador de Wikidata")
        elif not WIKIDATA_ID.match(qid):
            report.errors.append(f"{name}: el identificador de Wikidata {qid!r} no tiene el formato Q123")
        # Coherencia: el nivel de desafío, cerca de la fórmula (la plantilla permite ajustar 2 puntos)
        if attributes_ok:
            expected = expected_challenge_level(row)
            if abs(row["nivel_desafio"] - expected) > 2:
                report.warnings.append(
                    f"{name}: nivel_desafio {row['nivel_desafio']}, pero la fórmula da {expected}")
        # Completitud de la fuente externa: avisos, porque Wikidata no está en nuestras manos
        if isinstance(qid, str) and WIKIDATA_ID.match(qid):
            if pd.isna(row["nombre_es_wikidata"]):
                report.warnings.append(f"{name}: Wikidata no tiene su nombre en castellano")
            if pd.isna(row["descripcion_es_wikidata"]):
                report.warnings.append(f"{name}: Wikidata no tiene su descripción en castellano")
    return report


# --- 4. Cargar ----------------------------------------------------------------------------


def load(table: pd.DataFrame, output_dir: Path = OUTPUT_DIR) -> dict[str, Path]:
    """Paso 4: escribe el catálogo en Parquet, en CSV y en una tabla de DuckDB."""
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = {"parquet": output_dir / "catalogo.parquet", "csv": output_dir / "catalogo.csv",
             "duckdb": output_dir / "catalogo.duckdb"}
    # Parquet guarda las listas como listas
    table.to_parquet(paths["parquet"], index=False)
    # CSV no tiene listas: se escriben como texto separado por ";"
    flat = table.copy()
    for column in LIST_COLUMNS:
        flat[column] = flat[column].map(";".join)
    flat.to_csv(paths["csv"], index=False, lineterminator="\n")
    # DuckDB: una base de datos en un fichero, con la tabla "catalogo"
    with duckdb.connect(paths["duckdb"]) as connection:
        connection.execute(f"CREATE OR REPLACE TABLE catalogo AS SELECT * FROM read_parquet('{paths['parquet'].as_posix()}')")
    return paths


# --- El pipeline completo -----------------------------------------------------------------


def run(canon_dir: Path = CANON_DIR, sources_file: Path = SOURCES_FILE,
        snapshot_file: Path = SNAPSHOT_FILE, output_dir: Path = OUTPUT_DIR) -> tuple[pd.DataFrame, QualityReport]:
    """Ejecuta los cuatro pasos en orden. Si la validación encuentra errores, no carga nada."""
    cards, sources, wikidata = extract(canon_dir, sources_file, snapshot_file)
    table = transform(cards, sources, wikidata)
    report = validate(table)
    if report.errors:
        raise DataQualityError("\n".join(report.errors))
    load(table, output_dir)
    return table, report


def update_snapshot(sources_file: Path = SOURCES_FILE, snapshot_file: Path = SNAPSHOT_FILE) -> None:
    """Descarga de nuevo los datos de Wikidata y reescribe la copia guardada (necesita red)."""
    ids = sorted({qid for qid in read_sources(sources_file).values() if qid})
    snapshot = download_wikidata(ids)
    snapshot_file.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n",
                             encoding="utf-8", newline="\n")
    print(f"Copia de Wikidata actualizada: {len(snapshot['elementos'])} elementos en {snapshot_file.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Construye el catálogo de criaturas de El Bestiario.")
    parser.add_argument("--actualizar-wikidata", action="store_true",
                        help="descarga de nuevo los datos de Wikidata antes de construir el catálogo")
    parser.add_argument("--salida", type=Path, default=OUTPUT_DIR, help="carpeta donde se escribe el catálogo")
    args = parser.parse_args()
    if args.actualizar_wikidata:
        update_snapshot()
    try:
        table, report = run(output_dir=args.salida)
    except DataQualityError as error:
        print(f"El pipeline se ha detenido: hay errores de calidad.\n{error}")
        raise SystemExit(1)
    print(f"Catálogo escrito en {args.salida}: {len(table)} criaturas, {len(table.columns)} columnas")
    print(f"Informe de calidad: {len(report.errors)} errores, {len(report.warnings)} avisos")
    for warning in report.warnings:
        print(f"  aviso: {warning}")


if __name__ == "__main__":
    main()
