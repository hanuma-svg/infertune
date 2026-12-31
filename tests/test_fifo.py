import pytest
from workloads.generator import InferenceRequest
from scheduler.fifo import run_fifo


def test_fifo_preserves_arrival_order():
    requests = [
        InferenceRequest(0, 0.0, 100, 100),
        InferenceRequest(1, 0.1, 100, 100),
    ]
    results = run_fifo(requests)
    assert [r.request_id for r in results] == [0, 1]


def test_fifo_waiting_time():
    requests = [
        InferenceRequest(0, 0.0, 100, 100),
        InferenceRequest(1, 0.1, 100, 100),
    ]
    results = run_fifo(requests)
    assert results[0].waiting_time == 0
    assert results[1].waiting_time == pytest.approx(0.1)


def test_invalid_processing_rate():
    with pytest.raises(ValueError):
        run_fifo([], processing_rate=0)
