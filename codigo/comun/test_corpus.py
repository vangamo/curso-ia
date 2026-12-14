"""Pruebas del corpus de mitologías guardado en el repositorio."""

from comun.corpus import CORPUS_DIR, read_index

REGIONS = {"islas-aureas", "fiordos-grises", "brumas-verdes", "branas", "bosques-de-abedul", "islas-del-alba",
           "tierra-entre-rios"}


def test_index_lists_every_file_and_every_region():
    works = read_index()
    assert {work.file for work in works} == {path.name for path in CORPUS_DIR.glob("*.txt")}
    assert {work.region for work in works} == REGIONS
    assert {work.language for work in works} <= {"es", "en"}


def test_corpus_is_small_and_clean():
    total = 0
    for work in read_index():
        data = work.path.read_bytes()
        total += len(data)
        assert b"\r\n" not in data
        assert b"gutenberg" not in data.lower()
    assert total < 20 * 1024 * 1024
