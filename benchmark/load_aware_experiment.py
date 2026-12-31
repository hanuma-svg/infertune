from statistics import mean

from workloads.generator import generate_workload
from scheduler.fifo import run_fifo
from scheduler.adaptive import run_adaptive
from benchmark.metrics import calculate_metrics

arrival_rates = [0.5, 0.7]
seeds = range(10)

policies = [
    ("FIFO", lambda w: run_fifo(w)),
    ("Adaptive", lambda w: run_adaptive(w, aging_rate=0.1)),
    (
        "Fixed Guard",
        lambda w: run_adaptive(
            w,
            aging_rate=0.1,
            max_wait_threshold=20,
        ),
    ),
    (
        "Load-Aware Guard",
        lambda w: run_adaptive(
            w,
            aging_rate=0.1,
            max_wait_threshold=20,
            min_wait_threshold=5,
            queue_reference=10,
            load_aware_wait_guard=True,
        ),
    ),
]

for rate in arrival_rates:
    print(f"\nArrival rate: {rate} requests/second")
    print("=" * 70)

    for name, policy in policies:
        trials = []

        for seed in seeds:
            workload = generate_workload(
                num_requests=1000,
                arrival_rate=rate,
                seed=seed,
            )

            results = policy(workload)
            trials.append(calculate_metrics(results))

        print(f"\n{name}")
        print(
            f"Average latency: "
            f"{mean(t['average_latency'] for t in trials):.3f}s"
        )
        print(
            f"Mean P95 latency: "
            f"{mean(t['p95_latency'] for t in trials):.3f}s"
        )
        print(
            f"Mean maximum waiting: "
            f"{mean(t['max_waiting'] for t in trials):.3f}s"
        )
