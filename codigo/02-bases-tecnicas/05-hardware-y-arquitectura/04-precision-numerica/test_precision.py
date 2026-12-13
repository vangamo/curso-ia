import numpy as np
import pytest

from precision import dequantize, quantize_int8, to_bf16


def test_bf16_keeps_the_range_of_fp32():
    assert to_bf16(70000.0) == 70144.0  # cabe, aunque redondeado
    with np.errstate(over="ignore"):
        assert np.isinf(np.float16(np.float32(70000)))  # en FP16 no cabe


def test_bf16_has_less_precision_than_fp16():
    assert abs(to_bf16(0.1) - 0.1) > abs(float(np.float16(0.1)) - 0.1)


def test_bf16_leaves_exact_values_alone():
    assert to_bf16(1.0) == 1.0
    assert to_bf16(-2.5) == -2.5


def test_int8_quantization_round_trip():
    weights = np.array([0.42, -1.37, 0.05, 2.10, -0.88], dtype=np.float32)
    quantized, scale = quantize_int8(weights)
    assert quantized.dtype == np.int8
    assert quantized.tolist() == [25, -83, 3, 127, -53]
    assert dequantize(quantized, scale) == pytest.approx(weights, abs=scale / 2 + 1e-6)
