"""Pruebas de la práctica 09. Solo se ejecutan dentro del contenedor de Spark."""

from collections import Counter

import pytest

pytest.importorskip("pyspark")

from corpus_spark import (  # noqa: E402
    STOPWORDS,
    corpus_words,
    creature_mentions,
    creature_variants,
    read_corpus,
    top_words_by_region,
    without_stopwords,
    word_counts,
)

from comun.corpus import read_index, words  # noqa: E402

TEXTS = {
    "uno.txt": ("brumas-verdes", "en", "The pooka ran. The banshee wailed, and the Pooka came back in 1844."),
    "dos.txt": ("branas", "es", "El cuélebre guarda el tesoro; el trasgu, la casa. Ὀδυσσεύς no."),
}


@pytest.fixture(scope="module")
def corpus_dir(tmp_path_factory):
    folder = tmp_path_factory.mktemp("corpus")
    lines = ["fichero,titulo,region,idioma,palabras"]
    for name, (region, language, text) in TEXTS.items():
        (folder / name).write_text(text, encoding="utf-8")
        lines.append(f"{name},{name},{region},{language},0")
    (folder / "indice.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return folder


def test_read_corpus_has_one_row_per_work(spark, corpus_dir):
    rows = read_corpus(spark, corpus_dir).collect()
    assert {(row["fichero"], row["region"], row["idioma"]) for row in rows} == {
        (name, region, language) for name, (region, language, _) in TEXTS.items()
    }


def test_word_counts_match_python(spark, corpus_dir):
    counts = dict(word_counts(corpus_words(read_corpus(spark, corpus_dir))).collect())
    expected = Counter(word for _, _, text in TEXTS.values() for word in words(text))
    assert counts == expected


def test_stopwords_are_removed_by_language(spark, corpus_dir):
    remaining = {row["palabra"] for row in without_stopwords(spark, corpus_words(read_corpus(spark, corpus_dir))).collect()}
    assert "the" not in remaining and "el" not in remaining
    assert {"pooka", "cuélebre", "trasgu"} <= remaining
    assert all(word == word.lower() for language in STOPWORDS.values() for word in language)


def test_top_words_by_region(spark, corpus_dir):
    rows = top_words_by_region(without_stopwords(spark, corpus_words(read_corpus(spark, corpus_dir))), n=1).collect()
    assert {(row["region"], row["palabra"]) for row in rows} == {("brumas-verdes", "pooka"), ("branas", "casa")}


def test_creature_mentions_find_names_and_variants(spark, corpus_dir):
    mentions = creature_mentions(corpus_words(read_corpus(spark, corpus_dir)), creature_variants(spark)).collect()
    found = {(row["nombre"], row["fichero"]): row["menciones"] for row in mentions}
    assert found == {("Púca", "uno.txt"): 2, ("Bean sídhe", "uno.txt"): 1, ("Cuélebre", "dos.txt"): 1,
                     ("Trasgu", "dos.txt"): 1}
    assert all(row["misma_region"] for row in mentions)


def test_real_corpus_counts_match_python(spark):
    """El corpus entero: Spark cuenta las mismas palabras que Python (y que el MapReduce de la lección 03)."""
    counts = dict(word_counts(corpus_words(read_corpus(spark))).collect())
    expected = Counter(word for work in read_index() for word in words(work.path.read_text(encoding="utf-8")))
    assert counts == expected
