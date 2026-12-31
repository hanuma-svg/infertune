import pytest
from workloads.generator import generate_workload


def test_generates_requested_number_of_requests():
    requests = generate_workload(10)
    assert len(requests) == 10


def test_request_ids_are_unique():
    requests = generate_workload(20)
    ids = [r.request_id for r in requests]
    assert len(ids) == len(set(ids))


def test_arrival_times_are_increasing():
    requests = generate_workload(20)
    times = [r.arrival_time for r in requests]
    assert times == sorted(times)


def test_seed_produces_reproducible_workload():
    assert generate_workload(10, seed=42) == generate_workload(10, seed=42)


def test_invalid_request_count():
    with pytest.raises(ValueError):
        generate_workload(0)


def test_invalid_arrival_rate():
    with pytest.raises(ValueError):
        generate_workload(10, arrival_rate=0)
