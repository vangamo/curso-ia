import pytest

from comun.llm import FakeProvider, MissingKeyError
from retry import ask_with_retry, is_temporary


class ApiError(Exception):
    """Imita el error de un SDK, que guarda el código de estado HTTP."""

    def __init__(self, status_code: int) -> None:
        super().__init__(f"HTTP {status_code}")
        self.status_code = status_code


def test_returns_the_answer_at_the_first_try():
    fake = FakeProvider(["En los Fiordos Grises."])
    assert ask_with_retry("¿Dónde?", wait=0, provider=fake) == "En los Fiordos Grises."
    assert len(fake.calls) == 1


def test_retries_after_a_temporary_error():
    fake = FakeProvider([ApiError(503), ApiError(429), "En los Fiordos Grises."])
    assert ask_with_retry("¿Dónde?", wait=0, provider=fake) == "En los Fiordos Grises."
    assert len(fake.calls) == 3


def test_gives_up_after_the_last_attempt():
    fake = FakeProvider([TimeoutError("1"), TimeoutError("2"), TimeoutError("3")])
    with pytest.raises(TimeoutError):
        ask_with_retry("¿Dónde?", attempts=3, wait=0, provider=fake)
    assert len(fake.calls) == 3


def test_does_not_retry_a_bad_request():
    fake = FakeProvider([ApiError(400), "no debería llegar"])
    with pytest.raises(ApiError):
        ask_with_retry("¿Dónde?", wait=0, provider=fake)
    assert len(fake.calls) == 1


def test_missing_key_is_not_retried():
    fake = FakeProvider([MissingKeyError("falta la clave"), "no debería llegar"])
    with pytest.raises(MissingKeyError):
        ask_with_retry("¿Dónde?", wait=0, provider=fake)
    assert len(fake.calls) == 1


def test_which_errors_are_temporary():
    assert is_temporary(ApiError(429))
    assert is_temporary(ApiError(503))
    assert is_temporary(ConnectionError("sin red"))
    assert not is_temporary(ApiError(401))


def test_rejects_zero_attempts():
    with pytest.raises(ValueError):
        ask_with_retry("¿Dónde?", attempts=0)
