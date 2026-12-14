from collections import Counter
from datetime import date

from comun.flujo import (
    MAX_DELAY_MIN,
    PATCH_CREATURE,
    PATCH_HOUR,
    apply_patch,
    load_day,
    minute_of,
    read_truth,
    schedule,
    write_truth,
)

DAY = date(2024, 1, 6)  # un sábado al principio: generarlo es rápido


def small_day(tmp_path):
    return load_day(DAY, scale=0.05, cache_dir=tmp_path)


def test_the_day_is_generated_and_kept_for_next_time(tmp_path):
    events = small_day(tmp_path)
    assert len(events) > 100
    assert len({e["evento_id"] for e in events}) == len(events)
    assert [minute_of(e) for e in events] == sorted(minute_of(e) for e in events)
    assert len(list(tmp_path.glob("dia-*.jsonl.gz"))) == 1
    assert small_day(tmp_path) == events  # la segunda vez lo lee de la caché


def test_the_same_seed_gives_the_same_deliveries(tmp_path):
    events = small_day(tmp_path)
    first = [(d.minute, d.event["evento_id"]) for d in schedule(events, very_late=3)]
    assert first == [(d.minute, d.event["evento_id"]) for d in schedule(events, very_late=3)]
    assert first != [(d.minute, d.event["evento_id"]) for d in schedule(events, seed=7, very_late=3)]


def test_disorder_and_repeats_stay_within_the_maximum_delay(tmp_path):
    events = small_day(tmp_path)
    deliveries = schedule(events, disorder_rate=0.3, repeat_rate=0.1)
    delays = [d.minute - minute_of(d.event) for d in deliveries]
    assert max(delays) <= MAX_DELAY_MIN and min(delays) >= 0
    assert sum(delay > 0 for delay in delays) > 0
    # Llegan desordenados: algún evento llega después de otro con una hora posterior
    minutes = [minute_of(d.event) for d in deliveries]
    assert minutes != sorted(minutes)
    repeated = Counter(d.event["evento_id"] for d in deliveries)
    assert len(deliveries) - len(events) == sum(n - 1 for n in repeated.values()) > 0


def test_very_late_events_arrive_an_hour_late(tmp_path):
    events = small_day(tmp_path)
    late = [d for d in schedule(events, very_late=3) if d.minute - minute_of(d.event) > MAX_DELAY_MIN]
    assert len(late) == 3 and all(d.event["tipo_evento"] == "encuentro" for d in late)


def test_the_patch_only_turns_victories_into_defeats_after_its_hour(tmp_path):
    events = small_day(tmp_path)
    patched = apply_patch(events, rate=1.0)
    assert len(patched) == len(events)
    changed = [(a, b) for a, b in zip(events, patched) if a != b]
    encounters = [(a, b) for a, b in changed if a["tipo_evento"] == "encuentro"]
    assert encounters, "el día de prueba debe tener victorias contra la criatura del parche"
    for before, after in encounters:
        assert before["criatura_id"] == PATCH_CREATURE and minute_of(before) >= PATCH_HOUR * 60
        assert (before["resultado"], after["resultado"]) == ("victoria", "derrota")
    # Las victorias del fin de cada partida cuadran con sus encuentros
    won = Counter(e["partida_id"] for e in patched if e["tipo_evento"] == "encuentro" and e["resultado"] == "victoria")
    for end in (e for e in patched if e["tipo_evento"] == "fin_partida"):
        assert end["victorias"] == won[end["partida_id"]]
    assert apply_patch(events, rate=1.0) == patched  # reproducible


def test_the_truth_is_written_and_read_back(tmp_path):
    events = apply_patch(small_day(tmp_path))
    write_truth(events, tmp_path / "verdad.jsonl")
    assert read_truth(tmp_path / "verdad.jsonl") == events
