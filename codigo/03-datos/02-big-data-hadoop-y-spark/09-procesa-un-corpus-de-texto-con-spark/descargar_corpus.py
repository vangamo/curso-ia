"""Descarga el corpus de mitologías de El Bestiario (Parte III, Módulo 2, lección 09).

Descarga nueve obras de dominio público, una o dos por cada tradición del canon, las limpia y las
guarda en proyectos/el-bestiario/corpus/, con un índice (indice.csv) que dice la tradición y el
idioma de cada una. El README.md de esa carpeta explica de dónde sale cada obra y por qué está en
dominio público.

El corpus ya está guardado en el repositorio: solo hace falta ejecutar este programa para comprobarlo
o para regenerarlo. Desde codigo/:

    uv run python 03-datos/02-big-data-hadoop-y-spark/09-procesa-un-corpus-de-texto-con-spark/descargar_corpus.py

Reglas que sigue:

- Del Proyecto Gutenberg descarga de un espejo (gutenberg.pglaf.org), como pide su política para los
  programas, y quita su cabecera, su licencia y las notas modernas de los voluntarios. Sin la marca
  Proyecto Gutenberg, el texto de dominio público se puede redistribuir libremente.
- Comprueba el SHA-256 de cada descarga: si la fuente ha cambiado el fichero, se detiene en lugar de
  guardar un corpus distinto sin avisar.
- Se identifica con un User-Agent genérico y espera un segundo entre descargas.
"""

import csv
import hashlib
import re
import sys
import time
from dataclasses import dataclass
from pathlib import Path

import httpx

from comun.formato import es

REPO_DIR = Path(__file__).resolve().parents[4]
CORPUS_DIR = REPO_DIR / "proyectos" / "el-bestiario" / "corpus"
USER_AGENT = "curso-ia-bestiario/1.0 (descarga de textos de dominio publico)"
GUTENBERG_MIRROR = "https://gutenberg.pglaf.org/cache/epub/{n}/pg{n}.txt"


@dataclass(frozen=True)
class Source:
    """Una obra del corpus: de dónde se descarga y qué parte del fichero es la obra."""

    file: str  # nombre del fichero en corpus/
    title: str
    tradition: str  # región del canon a la que corresponde su tradición
    language: str  # "es" o "en"
    url: str
    sha256: str  # del fichero descargado, antes de limpiarlo
    starts_at: str | None = None  # expresión regular de la primera línea de la obra
    ends_before: str | None = None  # expresión regular de la primera línea que ya no es de la obra
    ocr: bool = False  # texto reconocido de un escaneo: hay que unir las palabras partidas


def gutenberg(n: int) -> str:
    return GUTENBERG_MIRROR.format(n=n)


SOURCES = [
    Source(
        "iliada.txt", "La Ilíada (Homero, trad. Luis Segalá y Estalella)", "islas-aureas", "es",
        gutenberg(57654), "67e4402b72927b4cdbc73d710a641c2b0293b594e26b8083323e7193932b3efd",
        starts_at=r"^LA ILÍADA$",
    ),
    Source(
        "odisea.txt", "La Odisea (Homero, trad. Luis Segalá y Estalella)", "islas-aureas", "es",
        gutenberg(58221), "5a07183328d9ff6fc4b9d49fc9c7b15f9b793a8add1ef001908694de8341acce",
        starts_at=r"^LA ODISEA$",
    ),
    Source(
        "edda-poetica.txt", "The Poetic Edda (trad. Henry Adams Bellows)", "fiordos-grises", "en",
        gutenberg(73533), "be983f2e4f2f97a57bb72095354eb9574bb656d185f16ce460efc7da2574438b",
    ),
    Source(
        "leyendas-del-sur-de-irlanda.txt", "Fairy Legends and Traditions of the South of Ireland (T. Crofton Croker)",
        "brumas-verdes", "en",
        gutenberg(39752), "ec5de800b7b34077aaac64ccb295003cc54c432364ead60305c994753517d519",
    ),
    Source(
        "folklore-asturiano.txt", "Del folklore asturiano: mitos, supersticiones, costumbres (Aurelio de Llano)",
        "branas", "es",
        "https://archive.org/download/delfolkloreastur00llanuoft/delfolkloreastur00llanuoft_djvu.txt",
        "eb338e3d8d252fcbebd7a3907414ed677797f0538da2895bec0c22f755f80562",
        # Empieza en "A los lectores", del propio Llano: así queda fuera el prólogo de Ramón
        # Menéndez Pidal, que murió en 1968 y cuyo texto aún no es de dominio público en España
        starts_at=r"^A\s+LOS\s+LECTORE", ends_before=r"^\s*ÍNDICE\s*$", ocr=True,
    ),
    Source(
        "cuentos-rusos.txt", "Russian Fairy Tales (trad. W. R. S. Ralston)", "bosques-de-abedul", "en",
        gutenberg(22373), "86edaebcf605d422bce4133e12c8a65c5b67e1b68eca6853be531978ca5084d7",
        ends_before=r"^Transcriber's Note:",
    ),
    Source(
        "kwaidan.txt", "Kwaidan: Stories and Studies of Strange Things (Lafcadio Hearn)", "islas-del-alba", "en",
        gutenberg(1210), "7a65d208d24f0cae80afb1b8ae2787df7f40b331d6d28f4c3eb5166a70928fb2",
        # Empieza en la nota del propio Hearn: quedan fuera la nota del digitalizador (1998) y una
        # introducción sin firmar
        starts_at=r"^Most of the following _Kwaidan_",
    ),
    Source(
        "cuentos-japoneses.txt", "Japanese Fairy Tales (Yei Theodora Ozaki)", "islas-del-alba", "en",
        gutenberg(4018), "881d87f7b494e06d60c7bf5205870481afa470d008b24d1a919ba60d59c0c66b",
    ),
    Source(
        "gilgamesh.txt", "An Old Babylonian Version of the Gilgamesh Epic (M. Jastrow y A. T. Clay)",
        "tierra-entre-rios", "en",
        gutenberg(11000), "5c031b38575310168898753578b03ed23fe51f6ddac3b7437aea441959505a8f",
    ),
]


def download(client: httpx.Client, source: Source) -> bytes:
    """Descarga la obra y comprueba que es exactamente el fichero que se eligió."""
    response = client.get(source.url, follow_redirects=True)
    response.raise_for_status()
    digest = hashlib.sha256(response.content).hexdigest()
    if digest != source.sha256:
        sys.exit(f"{source.file}: la fuente ha cambiado (SHA-256 {digest}). Revisa la obra antes de usarla.")
    return response.content


def clean(source: Source, raw: bytes) -> str:
    """Se queda con el texto de la obra: sin la cabecera ni la licencia del Proyecto Gutenberg."""
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    start, end = text.find("*** START OF"), text.find("*** END OF")
    if start != -1:
        text = text[text.index("\n", start) + 1 : end]
    lines = text.split("\n")
    if source.starts_at:
        lines = lines[next(i for i, line in enumerate(lines) if re.search(source.starts_at, line)) :]
    if source.ends_before:
        lines = lines[: max(i for i, line in enumerate(lines) if re.search(source.ends_before, line))]
    # Fuera los créditos de los voluntarios y las marcas de ilustraciones
    lines = [
        line.rstrip()
        for line in lines
        if not re.match(r"\s*(Produced by|This eBook was produced|\[Ilustración|\[Illustration)", line)
    ]
    text = "\n".join(lines)
    if source.ocr:
        text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)  # palabras partidas al final de la línea
        text = re.sub(r"[ \t]+", " ", text)  # el reconocimiento deja varios espacios entre palabras
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    if "gutenberg" in text.lower():
        sys.exit(f"{source.file}: aún menciona el Proyecto Gutenberg; revisa la limpieza.")
    return text


def main() -> None:
    CORPUS_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    with httpx.Client(headers={"User-Agent": USER_AGENT}, timeout=60) as client:
        for source in SOURCES:
            text = clean(source, download(client, source))
            (CORPUS_DIR / source.file).write_text(text, encoding="utf-8", newline="\n")
            rows.append({"fichero": source.file, "titulo": source.title, "region": source.tradition,
                         "idioma": source.language, "palabras": len(text.split())})
            print(f"{source.file:35} {es(len(text) / 1e6, 2):>5} MB  {es(len(text.split())):>7} palabras")
            time.sleep(1)
    with open(CORPUS_DIR / "indice.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    total = sum(f.stat().st_size for f in CORPUS_DIR.glob("*.txt"))
    print(f"Corpus: {len(rows)} obras, {es(total / 1e6, 1)} MB, en {CORPUS_DIR}")


if __name__ == "__main__":
    main()
