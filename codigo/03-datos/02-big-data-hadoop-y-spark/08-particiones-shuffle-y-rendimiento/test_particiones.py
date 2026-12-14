"""Pruebas de los experimentos de la lección 08. Solo se ejecutan dentro del contenedor de Spark."""

import pytest

pytest.importorskip("pyspark")

from particiones import creature_encounters, has_shuffle, join_strategy, rows_per_partition  # noqa: E402
from pyspark.sql import functions as F  # noqa: E402

from comun.eventos_spark import read_catalog  # noqa: E402


@pytest.fixture(scope="module")
def events(spark):
    rows = [
        (f"E{i}", "encuentro" if i % 4 else "inicio_partida", ["kappa", "hidra", "zmey"][i % 3], "branas")
        for i in range(200)
    ]
    return spark.createDataFrame(rows, "evento_id STRING, tipo_evento STRING, criatura_id STRING, region STRING")


def test_narrow_operations_do_not_shuffle(events):
    assert not has_shuffle(events.where(F.col("tipo_evento") == "encuentro").select("criatura_id"))
    assert has_shuffle(events.groupBy("criatura_id").count())


def test_small_catalog_is_broadcast_unless_forbidden(spark, events):
    joined = creature_encounters(events, read_catalog(spark))
    assert join_strategy(joined) == "BroadcastHashJoin"
    spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")
    try:
        assert join_strategy(creature_encounters(events, read_catalog(spark))) == "SortMergeJoin"
    finally:
        spark.conf.unset("spark.sql.autoBroadcastJoinThreshold")
    assert sum(row["count"] for row in joined.collect()) == 150


def test_rows_per_partition_shows_skew(events):
    counts = rows_per_partition(events.repartition(8, "tipo_evento"))
    assert len(counts) == 8
    assert sum(counts) == 200
    assert sorted(c for c in counts if c) == [50, 150]  # dos tipos de evento: dos particiones con datos
