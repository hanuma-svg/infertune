import pytest

from workloads.generator import InferenceRequest
from scheduler.adaptive import run_adaptive


def test_adaptive_reorders_waiting_requests():
    requests = [
        InferenceRequest(0, 0.0, 1000, 100),
        InferenceRequest(1, 0.1, 500, 100),
        InferenceRequest(2, 0.1, 50, 50),
    ]

    results = run_adaptive(requests)

    # Request 0 starts immediately.
    # Once it finishes, request 2 is shorter than request 1.
    assert [r.request_id for r in results] == [0, 2, 1]


def test_adaptive_processes_all_requests():
    requests = [
        InferenceRequest(0, 0.0, 100, 100),
        InferenceRequest(1, 0.1, 50, 50),
    ]
    results = run_adaptive(requests)
    assert len(results) == 2


def test_invalid_processing_rate():
    with pytest.raises(ValueError):
        run_adaptive([], processing_rate=0)


def test_invalid_aging_rate():
    with pytest.raises(ValueError):
        run_adaptive([], aging_rate=-0.1)


def test_wait_guard_prioritizes_overdue_request():
    requests = [
        InferenceRequest(0, 0.0, 100000, 0),
        InferenceRequest(1, 0.1, 5000, 5000),
        InferenceRequest(2, 100.0, 50, 50),
    ]

    results = run_adaptive(
        requests,
        aging_rate=0.0,
        max_wait_threshold=20.0,
    )

    order = [r.request_id for r in results]

    assert order == [0, 1, 2]


def test_wait_guard_rejects_invalid_threshold():
    requests = [
        InferenceRequest(0, 0.0, 100, 100),
    ]

    with pytest.raises(ValueError):
        run_adaptive(requests, max_wait_threshold=0)
