import pandas as pd
import pytest
from prefect.testing.utilities import prefect_test_harness

import prefect_flow
from prefect_flow import catalog_flow, pipeline


@pytest.fixture(scope="module", autouse=True)
def prefect_server():
    """Un servidor de Prefect temporal, con su propia base de datos, para todas las pruebas."""
    with prefect_test_harness(server_startup_timeout=120):
        yield


def test_the_flow_builds_the_same_catalog_as_the_pipeline(tmp_path):
    assert catalog_flow(output_dir=tmp_path) == 22
    pd.testing.assert_frame_equal(pd.read_parquet(tmp_path / "catalogo.parquet"),
                                  pd.read_parquet(pipeline.OUTPUT_DIR / "catalogo.parquet"))


def test_the_extraction_is_retried_when_it_fails(tmp_path, monkeypatch):
    calls = []
    real_extract = pipeline.extract

    def flaky_extract():
        calls.append(1)
        if len(calls) == 1:
            raise ConnectionError("fallo de prueba")
        return real_extract()

    monkeypatch.setattr(pipeline, "extract", flaky_extract)
    # Sin esperar entre intentos, para que la prueba sea rápida
    monkeypatch.setattr(prefect_flow, "extract", prefect_flow.extract.with_options(retry_delay_seconds=0))
    assert catalog_flow(output_dir=tmp_path) == 22
    assert len(calls) == 2


def test_the_flow_stops_before_loading_if_there_are_errors(tmp_path, monkeypatch):
    monkeypatch.setattr(pipeline, "validate", lambda table: pipeline.QualityReport(errors=["error de prueba"]))
    with pytest.raises(pipeline.DataQualityError, match="error de prueba"):
        catalog_flow(output_dir=tmp_path / "salida")
    assert not (tmp_path / "salida").exists()
