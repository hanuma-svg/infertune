from workloads.generator import InferenceRequest
from scheduler.adaptive import run_adaptive


def test_aging_prioritizes_older_request_over_new_short_request():
    requests = [
        InferenceRequest(0, 0.0, 100000, 100000),
        InferenceRequest(1, 0.1, 500, 500),
        InferenceRequest(2, 200.0, 25, 25),
    ]

    no_aging = run_adaptive(requests, aging_rate=0.0)
    with_aging = run_adaptive(requests, aging_rate=0.1)

    no_aging_order = [r.request_id for r in no_aging]
    aging_order = [r.request_id for r in with_aging]

    print("Without aging:", no_aging_order)
    print("With aging:", aging_order)

    assert no_aging_order == [0, 2, 1]
    assert aging_order == [0, 1, 2]
