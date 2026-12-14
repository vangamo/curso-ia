import hashlib
from pathlib import Path

import httpx
import pandas as pd
import pytest

import pipeline
from pipeline import DataQualityError, download_wikidata, read_cards, run, transform, validate

CARD = {
    "id": "cuelebre",
    "nombre": "Cuélebre",
    "region": "branas",
    "tradicion": {"origen": "Folclore del norte", "fuentes": ["Folclore asturiano"], "tipo": "dragon",
                  "tamano": "grande", "habitat": ["cueva", "rio-lago"], "comportamiento": "territorial",
                  "rasgos": ["vuelo", "guarda-tesoros"]},
    "juego": {"fuerza": 8, "agilidad": 4, "astucia": 5, "resistencia": 8, "magia": 5, "nivel_desafio": 10},
}
SNAPSHOT = {
    "elementos": {"Q1146797": {"nombre": {"es": "Cuélebre", "en": "Cuélebre"},
                               "descripcion": {"en": "creature in Asturian mythology"},
                               "parte_de": ["Q3757257"], "articulo_es": "Cuélebre"}},
    "relacionados": {"Q3757257": {"es": "mitología asturiana", "en": "Asturian mythology"}},
}


def card(**changes):
    """Una copia de la ficha de ejemplo, con los cambios que se le pidan."""
    new = {**CARD, "tradicion": dict(CARD["tradicion"]), "juego": dict(CARD["juego"])}
    for key, value in changes.items():
        if key in new["juego"]:
            new["juego"][key] = value
        elif key in new["tradicion"]:
            new["tradicion"][key] = value
        else:
            new[key] = value
    return new


def table(*cards, sources=None):
    return transform(list(cards), sources or {"cuelebre": "Q1146797"}, SNAPSHOT)


# --- Extraer ---


def test_reads_the_22_cards_of_the_canon_without_the_template():
    cards = read_cards()
    assert len(cards) == 22
    assert not any(c["id"].startswith("_") or c["id"] == "identificador-de-la-criatura" for c in cards)


# --- Transformar ---


def test_transform_flattens_the_card_and_joins_wikidata_by_id():
    row = table(card()).iloc[0]
    assert row["tipo"] == "dragon" and row["fuerza"] == 8
    assert row["habitat"] == ["cueva", "rio-lago"]
    assert row["wikidata_id"] == "Q1146797"
    assert row["nombre_es_wikidata"] == "Cuélebre"
    assert row["parte_de_wikidata"] == ["mitología asturiana"]
    assert pd.isna(row["descripcion_es_wikidata"])  # solo hay descripción en inglés


def test_a_creature_without_wikidata_id_keeps_its_canon_data():
    row = table(card(), sources={"cuelebre": None}).iloc[0]
    assert row["nombre"] == "Cuélebre"
    assert pd.isna(row["wikidata_id"]) and pd.isna(row["nombre_es_wikidata"])


# --- Validar ---


def test_good_data_has_no_errors():
    assert validate(table(card())).errors == []


def test_validation_finds_the_errors_of_bad_data():
    bad = table(card(), card(region="atlantida", fuerza=11),
                card(id="trasgu", nombre=None), sources={"cuelebre": "Q1146797", "trasgu": "1234"})
    errors = "\n".join(validate(bad).errors)
    assert "cuelebre: el id está repetido" in errors
    assert "la región 'atlantida' no es del canon" in errors
    assert "fuerza debe ser un entero de 1 a 10, y es 11" in errors
    assert "trasgu: falta nombre" in errors
    assert "trasgu: el identificador de Wikidata '1234' no tiene el formato Q123" in errors


def test_warnings_do_not_stop_but_are_reported():
    report = validate(table(card(nivel_desafio=18), sources={"cuelebre": None}))
    assert report.errors == []
    assert "cuelebre: sin identificador de Wikidata" in report.warnings
    assert "cuelebre: nivel_desafio 18, pero la fórmula da 10" in report.warnings


def test_formula_of_the_template():
    # (8 + 4 + 5 + 8 + 5) x 0,3 = 9, + 1 por ser grande, sin rasgos peligrosos ni hostil = 10
    assert pipeline.expected_challenge_level(table(card()).iloc[0]) == 10


# --- El pipeline completo ---


def canon_hashes():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in pipeline.CANON_DIR.glob("*.md")}


def test_full_pipeline_gives_the_saved_catalog_and_leaves_the_canon_intact(tmp_path):
    before = canon_hashes()
    catalog, report = run(output_dir=tmp_path)
    assert canon_hashes() == before
    assert report.errors == []
    assert len(catalog) == 22
    saved = pipeline.OUTPUT_DIR
    pd.testing.assert_frame_equal(pd.read_parquet(tmp_path / "catalogo.parquet"),
                                  pd.read_parquet(saved / "catalogo.parquet"))
    assert (tmp_path / "catalogo.csv").read_bytes() == (saved / "catalogo.csv").read_bytes()
    assert (tmp_path / "catalogo.duckdb").exists()


def test_the_pipeline_does_not_load_anything_if_there_are_errors(tmp_path):
    canon = tmp_path / "criaturas"
    canon.mkdir()
    for name in ["cuelebre.md", "trasgu.md"]:
        (canon / name).write_text((pipeline.CANON_DIR / name).read_text(encoding="utf-8"), encoding="utf-8")
    broken = (canon / "trasgu.md").read_text(encoding="utf-8").replace("region: branas", "region: atlantida")
    (canon / "trasgu.md").write_text(broken, encoding="utf-8")
    with pytest.raises(DataQualityError, match="atlantida"):
        run(canon_dir=canon, output_dir=tmp_path / "salida")
    assert not (tmp_path / "salida").exists()


# --- La descarga de Wikidata, sin red: un servidor de mentira ---


def test_download_keeps_only_what_the_pipeline_uses_and_waits_when_asked():
    calls = []

    def fake_wikidata(request: httpx.Request) -> httpx.Response:
        calls.append(request.url.params["ids"])
        if len(calls) == 1:
            return httpx.Response(429, headers={"retry-after": "0"})  # "demasiadas peticiones"
        if request.url.params["ids"] == "Q1146797":
            return httpx.Response(200, json={"entities": {"Q1146797": {
                "labels": {"es": {"value": "Cuélebre"}},
                "descriptions": {"en": {"value": "creature"}},
                "claims": {"P361": [{"mainsnak": {"datavalue": {"value": {"id": "Q3757257"}}}}],
                           "P18": [{"mainsnak": {"datavalue": {"value": "imagen.jpg"}}}]},
                "sitelinks": {"eswiki": {"title": "Cuélebre"}}}}})
        return httpx.Response(200, json={"entities": {"Q3757257": {"labels": {"es": {"value": "mitología asturiana"}}}}})

    client = httpx.Client(transport=httpx.MockTransport(fake_wikidata))
    snapshot = download_wikidata(["Q1146797"], client)
    assert calls == ["Q1146797", "Q1146797", "Q3757257"]  # repite la petición tras el 429
    assert snapshot["elementos"]["Q1146797"] == {
        "nombre": {"es": "Cuélebre"}, "descripcion": {"en": "creature"},
        "parte_de": ["Q3757257"], "articulo_es": "Cuélebre"}  # sin la imagen (P18): no se usa
    assert snapshot["relacionados"] == {"Q3757257": {"es": "mitología asturiana"}}
    assert snapshot["licencia"].startswith("CC0")


def test_the_saved_copy_has_every_chosen_id():
    sources = pipeline.read_sources()
    assert len(sources) == 22
    elements = pipeline.read_snapshot()["elementos"]
    assert {qid for qid in sources.values() if qid} <= set(elements)
