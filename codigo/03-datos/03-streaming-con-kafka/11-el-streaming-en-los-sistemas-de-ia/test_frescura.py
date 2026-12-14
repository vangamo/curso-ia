from frescura import compare, difficulty


def encounter(event_id, minute, result):
    return {
        "evento_id": event_id, "tipo_evento": "encuentro", "grupo_id": "G1", "region": "branas",
        "criatura_id": "anzu", "resultado": result, "ts": f"2026-07-18T{minute // 60:02d}:{minute % 60:02d}:00",
    }


def test_the_rule():
    assert difficulty(None) == "normal"
    assert difficulty({"racha_derrotas": 2, "racha_victorias": 0}) == "fácil"
    assert difficulty({"racha_derrotas": 0, "racha_victorias": 3}) == "difícil"


def test_an_hourly_batch_misses_a_recent_losing_streak():
    # Dos derrotas a las 10:05 y 10:10, y otro encuentro a las 10:20
    result = compare([encounter("a", 605, "derrota"), encounter("b", 610, "derrota"), encounter("c", 620, "victoria")])
    # Las dos primeras son "normal" con datos o sin ellos. La tercera, al día, ve las dos derrotas: fácil.
    # El lote de las 10:00 no tenía nada del grupo: normal
    assert result["cada hora"]["cambian"] == 1 and result["cada hora"]["sin_datos"] == 1
    # El lote de las 10:15 ya tiene las dos derrotas: decide igual que en flujo
    assert result["cada 15 minutos"]["cambian"] == 0
    assert result["cada hora"]["retraso"] == [5, 10, 20]
