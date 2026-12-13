import httpx
import pytest

from memory_calculator import (MODELS, Model, best_precision, kv_cache_bytes, ollama_loaded_models,
                               total_bytes, weights_bytes)

GB = 1e9


def test_weights_follow_bytes_per_parameter():
    # 7.000 millones de parámetros: 28 GB en FP32, 14 en BF16, 7 en INT8 y 3,5 en INT4
    assert weights_bytes(7e9, "FP32") == pytest.approx(28 * GB)
    assert weights_bytes(7e9, "BF16") == pytest.approx(14 * GB)
    assert weights_bytes(7e9, "INT8") == pytest.approx(7 * GB)
    assert weights_bytes(7e9, "INT4") == pytest.approx(3.5 * GB)


def test_kv_cache_of_a_classic_model():
    # Mistral 7B: 2 x 32 capas x 8 cabezas x 128 x 2 bytes = 131.072 bytes por token
    mistral = MODELS["mistral-7b"]
    assert kv_cache_bytes(mistral, 1) == 131_072
    assert kv_cache_bytes(mistral, 4096) == pytest.approx(0.537 * GB, rel=1e-3)


def test_kv_cache_grows_linearly_with_context():
    model = MODELS["lfm3-1.7b"]
    assert kv_cache_bytes(model, 8192) == 2 * kv_cache_bytes(model, 4096)


def test_total_adds_the_overhead():
    model = Model("prueba", 1e9, attention_layers=0, kv_heads=0, head_dim=0)
    assert total_bytes(model, "BF16", 4096) == pytest.approx(2 * GB * 1.2)


def test_best_precision_is_the_highest_that_fits():
    mistral = MODELS["mistral-7b"]
    assert best_precision(mistral, 4096, 40 * GB) == "FP32"
    assert best_precision(mistral, 4096, 16 * GB) == "INT8"
    assert best_precision(mistral, 4096, 6 * GB) == "INT4"
    assert best_precision(mistral, 4096, 2 * GB) is None


def test_reads_loaded_models_from_ollama():
    def fake(request):
        return httpx.Response(200, json={"models": [
            {"name": "lfm3:1.7b", "size": 1_200_000_000, "size_vram": 0, "context_length": 4096}]})

    loaded = ollama_loaded_models("http://ollama:11434", httpx.Client(transport=httpx.MockTransport(fake)))
    assert loaded == [{"name": "lfm3:1.7b", "size": 1_200_000_000, "size_vram": 0, "context": 4096}]


def test_without_ollama_returns_an_empty_list():
    def refuse(request):
        raise httpx.ConnectError("Connection refused", request=request)

    assert ollama_loaded_models("http://localhost:1", httpx.Client(transport=httpx.MockTransport(refuse))) == []
