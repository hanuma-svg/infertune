from statistics import mean

from workloads.generator import generate_workload
from scheduler.adaptive import run_adaptive
from benchmark.metrics import calculate_metrics

arrival_rates = [0.5, 0.7]
thresholds = [5, 10, 15, 20, 30, 40]
seeds = range(10)

for rate in arrival_rates:
    print(f"\nArrival rate: {rate} requests/second")
    print("=" * 65)

    for threshold in thresholds:
        trials = []

        for seed in seeds:
            workload = generate_workload(
                num_requests=1000,
                arrival_rate=rate,
                seed=seed,
            )

            results = run_adaptive(
                workload,
                aging_rate=0.1,
                max_wait_threshold=threshold,
            )

            trials.append(calculate_metrics(results))

        print(f"\nWait threshold: {threshold}s")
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
