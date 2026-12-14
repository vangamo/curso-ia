"""Pruebas de la práctica 12, con una escala diminuta. Solo se ejecutan dentro del contenedor de Spark."""

import gzip
import json
from collections import Counter
from datetime import date

import pytest

pytest.importorskip("pyspark")

from camino_a import compare_with_reference, save_table  # noqa: E402
from registros import clean, daily_activity, differences, group_history, read_raw, reference_totals, write_events  # noqa: E402

from comun.partidas import write_logs  # noqa: E402


@pytest.fixture(scope="module")
def logs(tmp_path_factory):
    out = tmp_path_factory.mktemp("registros")
    write_logs(out, scale=0.002, start=date(2024, 12, 30), end=date(2025, 1, 2))
    return out


@pytest.fixture(scope="module")
def cleaned(spark, logs):
    return clean(read_raw(spark, str(logs)))


def python_events(logs):
    """Lo que debería quedar después de limpiar, calculado en Python: líneas, cortadas, repetidas y eventos."""
    lines, broken, events = 0, 0, {}
    for path in sorted(logs.glob("fecha=*/eventos.jsonl.gz")):
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                lines += 1
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    broken += 1
                    continue
                events[event["evento_id"]] = event
    return lines, broken, events


def test_clean_reports_broken_and_repeated_lines(logs, cleaned):
    events, report = cleaned
    lines, broken, expected = python_events(logs)
    assert report == {"lineas": lines, "cortadas": broken, "repetidas": lines - broken - len(expected),
                      "eventos": len(expected)}
    assert events.count() == len(expected)


def test_clean_counts_one_broken_and_one_repeated_line(spark, tmp_path):
    folder = tmp_path / "fecha=2024-07-01"
    folder.mkdir()
    good = '{"evento_id":"P1-00","tipo_evento":"inicio_partida","ts":"2024-07-01T20:00:00","region":"branas"}'
    other = '{"evento_id":"P1-01","tipo_evento":"encuentro","ts":"2024-07-01T20:05:00","region":"branas"}'
    lines = [good, good, other, other[:40]]  # una línea repetida y otra cortada
    with gzip.open(folder / "eventos.jsonl.gz", "wt", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    events, report = clean(read_raw(spark, str(tmp_path)))
    assert report == {"lineas": 4, "cortadas": 1, "repetidas": 1, "eventos": 2}
    assert sorted(row["evento_id"] for row in events.collect()) == ["P1-00", "P1-01"]


def test_daily_activity_adds_up(logs, cleaned):
    events, _ = cleaned
    _, _, expected = python_events(logs)
    rows = daily_activity(events).collect()
    assert sum(row["partidas"] for row in rows) == sum(e["tipo_evento"] == "inicio_partida" for e in expected.values())
    assert sum(row["encuentros"] for row in rows) == sum(row["victorias"] + row["derrotas"] + row["huidas"] for row in rows)
    assert {row["fecha"] for row in rows} == {date(2024, 12, 30), date(2024, 12, 31), date(2025, 1, 1), date(2025, 1, 2)}


def test_group_history_matches_python(logs, cleaned):
    events, _ = cleaned
    _, _, expected = python_events(logs)
    encounters = Counter((e["grupo_id"], e["criatura_id"]) for e in expected.values() if e["tipo_evento"] == "encuentro")
    rows = group_history(events).collect()
    assert {(row["grupo_id"], row["criatura_id"]): row["encuentros"] for row in rows} == dict(encounters)


def test_write_events_and_totals_survive_the_round_trip(spark, cleaned, tmp_path):
    events, report = cleaned
    write_events(events, str(tmp_path / "eventos"))
    reread = spark.read.parquet(str(tmp_path / "eventos"))
    assert reread.count() == report["eventos"]
    assert sorted(p.parent.name for p in (tmp_path / "eventos").glob("mes=*/*.parquet")) == ["mes=2024-12", "mes=2025-01"]
    before = reference_totals(report, daily_activity(events), group_history(events))
    after = reference_totals(report, daily_activity(reread), group_history(reread))
    assert before == after
    assert list(before["partidas_por_anio"]) == ["2024", "2025"]
    assert len(before["criaturas_mas_vistas"]) == 5


def test_tables_are_written_with_the_same_bytes(spark, cleaned, tmp_path):
    events, _ = cleaned
    table = group_history(events).toPandas()
    first = [p.read_bytes() for p in save_table(table, "historial_grupos", tmp_path)]
    second = [p.read_bytes() for p in save_table(group_history(events).toPandas(), "historial_grupos", tmp_path)]
    assert first == second


def test_compare_with_reference(tmp_path):
    reference = tmp_path / "referencia.json"
    reference.write_text(json.dumps({"escalas": {"1": {"eventos": 10, "cortadas": 1}}}), encoding="utf-8")
    assert compare_with_reference({"eventos": 10, "cortadas": 1}, "1", reference) == []
    assert compare_with_reference({"eventos": 9, "cortadas": 1}, "1", reference) == ["eventos: esperado 10, obtenido 9"]
    assert compare_with_reference({}, "0.1", reference) == ["La referencia no tiene la escala 0.1"]


def test_differences_lists_only_what_changes():
    reference = {"eventos": 10, "cortadas": 1}
    assert differences({"eventos": 10, "cortadas": 1}, reference, "1") == []
    assert differences({"eventos": 9, "cortadas": 1}, reference, "1") == ["eventos: esperado 10, obtenido 9"]
    assert differences({"eventos": 10}, None, "0.5") == ["La referencia no tiene la escala 0.5"]
