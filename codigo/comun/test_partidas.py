"""Pruebas del generador de partidas de El Bestiario. No usan la red."""

import gzip
import json
import re
from datetime import date

from comun.partidas import (
    DUPLICATE_RATE,
    TRUNCATED_RATE,
    GameSimulator,
    add_log_errors,
    load_creatures,
    write_logs,
)


def _read(path):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return f.read().splitlines()


def test_same_seed_and_scale_give_the_same_bytes(tmp_path):
    for name in ("a", "b"):
        write_logs(tmp_path / name, scale=0.002, start=date(2024, 1, 1), end=date(2024, 1, 10))
    files_a = sorted(p.relative_to(tmp_path / "a") for p in (tmp_path / "a").rglob("*.gz"))
    files_b = sorted(p.relative_to(tmp_path / "b") for p in (tmp_path / "b").rglob("*.gz"))
    assert files_a == files_b and len(files_a) == 10
    for relative in files_a:
        assert (tmp_path / "a" / relative).read_bytes() == (tmp_path / "b" / relative).read_bytes()


def test_a_different_seed_gives_different_logs(tmp_path):
    write_logs(tmp_path / "a", seed=1, scale=0.002, start=date(2024, 1, 6), end=date(2024, 1, 6))
    write_logs(tmp_path / "b", seed=2, scale=0.002, start=date(2024, 1, 6), end=date(2024, 1, 6))
    day = "fecha=2024-01-06/eventos.jsonl.gz"
    assert (tmp_path / "a" / day).read_bytes() != (tmp_path / "b" / day).read_bytes()


def test_events_are_well_formed_and_groups_are_synthetic():
    simulator = GameSimulator(load_creatures(), scale=0.005, start=date(2024, 3, 1), end=date(2024, 3, 7))
    creatures = set(load_creatures().ids)
    kinds = set()
    for _, lines in simulator.iter_days():
        events = [json.loads(line) for line in lines]
        assert [e["ts"] for e in events] == sorted(e["ts"] for e in events)
        assert len({e["evento_id"] for e in events}) == len(events)
        for event in events:
            kinds.add(event["tipo_evento"])
            assert re.fullmatch(r"G\d{6}", event["grupo_id"])
            if event["tipo_evento"] == "encuentro":
                assert event["criatura_id"] in creatures
                assert event["resultado"] in {"victoria", "derrota", "huida"}
    assert kinds == {"inicio_partida", "encuentro", "fin_partida"}


def test_every_game_has_a_start_and_an_end_with_its_encounters():
    simulator = GameSimulator(load_creatures(), scale=0.005, start=date(2024, 3, 2), end=date(2024, 3, 2))
    (_, lines), = list(simulator.iter_days())
    games = {}
    for event in map(json.loads, lines):
        games.setdefault(event["partida_id"], []).append(event)
    for events in games.values():
        assert events[0]["tipo_evento"] == "inicio_partida" and events[-1]["tipo_evento"] == "fin_partida"
        meetings = [e for e in events if e["tipo_evento"] == "encuentro"]
        assert events[-1]["encuentros"] == len(meetings)
        assert events[-1]["victorias"] == sum(e["resultado"] == "victoria" for e in meetings)


def test_weekly_and_yearly_seasonality_can_be_measured():
    simulator = GameSimulator(load_creatures(), scale=0.03, start=date(2024, 1, 1), end=date(2024, 12, 31))
    weekday, weekend, july, november = [], [], [], []
    for day, lines in simulator.iter_days():
        games = sum('"inicio_partida"' in line for line in lines)
        (weekend if day.weekday() >= 5 else weekday).append(games)
        if day.month == 7:
            july.append(games)
        elif day.month == 11 and day.day > 2:  # sin la Noche de las Ánimas
            november.append(games)
    assert sum(weekend) / len(weekend) > 1.4 * sum(weekday) / len(weekday)
    # Noviembre tiene más grupos que julio (tendencia), pero se juega menos (estación)
    assert sum(july) / len(july) > 1.1 * sum(november) / len(november)


def test_log_errors_duplicate_and_cut_a_small_fixed_fraction():
    lines = [json.dumps({"evento_id": f"E{i}"}) for i in range(200_000)]
    damaged = add_log_errors(lines, seed=42, day_offset=0)
    assert damaged == add_log_errors(lines, seed=42, day_offset=0)
    cut = sum(not line.endswith("}") for line in damaged)
    duplicated = len(damaged) - len(lines)
    # Es aleatorio: comprobamos el orden de magnitud, no la cifra exacta
    assert 0.5 * TRUNCATED_RATE < cut / len(lines) < 1.5 * TRUNCATED_RATE
    assert 0.5 * DUPLICATE_RATE < duplicated / len(lines) < 1.5 * DUPLICATE_RATE


def test_written_logs_have_one_gzip_file_per_day(tmp_path):
    total = write_logs(tmp_path, scale=0.002, start=date(2024, 2, 27), end=date(2024, 3, 1))
    days = sorted(p.parent.name for p in tmp_path.rglob("eventos.jsonl.gz"))
    assert days == ["fecha=2024-02-27", "fecha=2024-02-28", "fecha=2024-02-29", "fecha=2024-03-01"]
    assert total == sum(len(_read(p)) for p in tmp_path.rglob("*.gz"))


def test_a_day_is_the_same_whatever_the_range_requested(tmp_path):
    write_logs(tmp_path / "corto", scale=0.002, start=date(2024, 2, 1), end=date(2024, 2, 1))
    write_logs(tmp_path / "largo", scale=0.002, start=date(2024, 1, 1), end=date(2024, 2, 3))
    day = "fecha=2024-02-01/eventos.jsonl.gz"
    assert (tmp_path / "corto" / day).read_bytes() == (tmp_path / "largo" / day).read_bytes()
