import json

from read_canon import read_canon, read_card, summarize_by_region, write_json, CANON_DIR


def test_reads_all_cards_and_skips_the_template():
    cards = read_canon()
    assert len(cards) == 22
    assert all(not card["id"].startswith("_") for card in cards)


def test_card_has_tradition_and_game_data():
    hydra = read_card(CANON_DIR / "hidra.md")
    assert hydra["tradicion"]["habitat"] == ["cienaga"]
    assert hydra["juego"]["nivel_desafio"] == 16


def test_summary_groups_by_region():
    summary = summarize_by_region(read_canon())
    assert sorted(summary["fiordos-grises"]) == ["draugr", "lindworm", "troles"]
    assert sum(len(ids) for ids in summary.values()) == 22


def test_write_json_keeps_accents(tmp_path):
    path = tmp_path / "out.json"
    write_json({"region": "Fiordos Grises", "nota": "ciénaga"}, path)
    assert "ciénaga" in path.read_text(encoding="utf-8")
    assert json.loads(path.read_text(encoding="utf-8"))["nota"] == "ciénaga"
