import pandas as pd

from parquet_vs_csv import canon_regions, compare, generate_sightings


def test_the_sightings_are_always_the_same():
    first, second = generate_sightings(1000), generate_sightings(1000)
    pd.testing.assert_frame_equal(first, second)
    assert set(first["region"]) <= set(canon_regions()["region"])
    assert first["peligro"].between(1, 10).all()


def test_parquet_is_smaller_and_keeps_the_types(tmp_path):
    sightings = generate_sightings(20_000)
    results = compare(sightings, tmp_path)
    assert results["Parquet"]["MB"] < results["CSV"]["MB"]
    # El CSV no guarda tipos: la fecha vuelve como texto. El Parquet la guarda como fecha.
    assert pd.read_csv(tmp_path / "avistamientos.csv")["fecha"].dtype != sightings["fecha"].dtype
    pd.testing.assert_frame_equal(pd.read_parquet(tmp_path / "avistamientos.parquet"), sightings)
