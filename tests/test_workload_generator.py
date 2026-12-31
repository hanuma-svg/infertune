import pytest
from workloads.generator import generate_workload, generate_mixed_workload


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


def test_mixed_workload_generates_requested_number():
    requests = generate_mixed_workload(100)
    assert len(requests) == 100


def test_mixed_workload_is_reproducible():
    assert generate_mixed_workload(100, seed=42) == generate_mixed_workload(100, seed=42)


def test_mixed_workload_has_short_and_long_requests():
    requests = generate_mixed_workload(1000, seed=42)
    short = [r for r in requests if r.prompt_tokens <= 256]
    long = [r for r in requests if r.prompt_tokens > 256]

    assert len(short) > 0
    assert len(long) > 0


def test_mixed_workload_respects_token_ranges():
    requests = generate_mixed_workload(1000, seed=42)

    for r in requests:
        if r.prompt_tokens <= 256:
            assert 32 <= r.prompt_tokens <= 256
            assert 16 <= r.output_tokens <= 128
        else:
            assert 1024 <= r.prompt_tokens <= 4096
            assert 512 <= r.output_tokens <= 2048


def test_mixed_workload_invalid_short_fraction():
    with pytest.raises(ValueError):
        generate_mixed_workload(100, short_fraction=1.5)


def test_mixed_workload_invalid_request_count():
    with pytest.raises(ValueError):
        generate_mixed_workload(0)
