from datetime import date

from comun.caracteristicas import LATE, NEW, REPEATED, FeatureCalculator, batch_features
from comun.flujo import apply_patch, load_day, schedule


def encounter(event_id: str, minute: int, result: str, group: str = "G1", creature: str = "kappa") -> dict:
    return {
        "evento_id": event_id, "tipo_evento": "encuentro", "ts": f"2026-07-18T{minute // 60:02d}:{minute % 60:02d}:00",
        "partida_id": event_id[:-3], "grupo_id": group, "region": "islas-del-alba",
        "criatura_id": creature, "resultado": result,
    }


def test_streaks_last_hour_and_last_values():
    events = [
        encounter("P1-01", 600, "derrota"),
        encounter("P1-02", 610, "victoria"),
        encounter("P1-03", 660, "victoria", creature="nue"),
        encounter("P1-04", 665, "victoria", creature="anzu"),
    ]
    features = batch_features(events)["G1"]
    assert (features["encuentros"], features["victorias"], features["derrotas"]) == (4, 3, 1)
    assert (features["racha_victorias"], features["racha_derrotas"]) == (3, 0)
    # La última hora va de las 10:05 a las 11:05: entran las 10:10, las 11:00 y las 11:05, no las 10:00
    assert features["encuentros_ultima_hora"] == 3
    assert features["ultima_criatura"] == "anzu" and features["ultimo_ts"].endswith("11:05:00")


def test_a_late_event_within_the_margin_still_counts_in_order():
    calculator = FeatureCalculator(margin=10)
    assert calculator.add(encounter("P1-02", 605, "victoria")) == NEW
    assert calculator.add(encounter("P1-01", 600, "derrota")) == NEW  # 5 minutos tarde: entra
    assert calculator.add(encounter("P1-02", 605, "victoria")) == REPEATED
    assert calculator.add(encounter("P1-03", 700, "victoria")) == NEW
    assert calculator.add(encounter("P1-00", 650, "derrota")) == LATE  # 50 minutos tarde: fuera
    features = calculator.features("G1")
    assert features["encuentros"] == 3 and (features["racha_victorias"], features["racha_derrotas"]) == (2, 0)
    assert calculator.counts == {NEW: 3, REPEATED: 1, LATE: 1}


def test_the_stream_gives_the_same_features_as_the_batch(tmp_path):
    events = apply_patch(load_day(date(2024, 1, 6), scale=0.05, cache_dir=tmp_path), rate=1.0)
    calculator = FeatureCalculator()
    for delivery in schedule(events, disorder_rate=0.4, repeat_rate=0.2):
        calculator.add(delivery.event)
    assert calculator.counts[LATE] == 0 and calculator.counts[REPEATED] > 0
    assert calculator.all_features() == batch_features(events)


def test_very_late_events_are_dropped_by_the_stream(tmp_path):
    events = load_day(date(2024, 1, 6), scale=0.05, cache_dir=tmp_path)
    calculator = FeatureCalculator()
    for delivery in schedule(events, very_late=3):
        calculator.add(delivery.event)
    assert calculator.counts[LATE] == 3
    assert calculator.all_features() != batch_features(events)
