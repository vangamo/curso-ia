import queue_workers
from queue_workers import run


def test_every_job_ends_done_or_set_aside():
    creatures = [f"criatura {i}" for i in range(20)]
    results, failed = run(creatures, workers=4, seed=1, log=lambda message: None)
    assert set(results) | set(failed) == set(creatures)
    assert not set(results) & set(failed)


def test_a_job_that_always_fails_is_set_aside(monkeypatch):
    def always_fails(creature, rng):
        raise queue_workers.TemporaryError("caído")

    monkeypatch.setattr(queue_workers, "describe", always_fails)
    messages = []
    results, failed = run(["hidra"], workers=2, log=messages.append)
    assert results == {}
    assert failed == ["hidra"]
    assert len(messages) == queue_workers.MAX_ATTEMPTS


def test_without_failures_all_jobs_are_done(monkeypatch):
    monkeypatch.setattr(queue_workers, "describe", lambda creature, rng: f"descripción de {creature}")
    results, failed = run(["hidra", "kappa", "nue"], workers=2, log=lambda message: None)
    assert results == {c: f"descripción de {c}" for c in ["hidra", "kappa", "nue"]}
    assert failed == []
