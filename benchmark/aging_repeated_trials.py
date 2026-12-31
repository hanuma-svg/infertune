from statistics import mean

from workloads.generator import generate_workload
from scheduler.adaptive import run_adaptive
from benchmark.metrics import calculate_metrics

arrival_rates = [0.5, 0.7]
aging_rates = [0.0, 0.05, 0.1, 0.2]
seeds = range(10)

print("InferTune: Repeated Aging Experiments")
print("SIMULATION ONLY")
print("=" * 75)

for arrival_rate in arrival_rates:
    print(f"\nArrival rate: {arrival_rate} requests/second")

    for aging_rate in aging_rates:
        trials = []

        for seed in seeds:
            workload = generate_workload(
                num_requests=1000,
                arrival_rate=arrival_rate,
                seed=seed,
            )

            results = run_adaptive(
                workload,
                aging_rate=aging_rate,
            )

            trials.append(calculate_metrics(results))

        avg_latency = mean(t["average_latency"] for t in trials)
        avg_p95 = mean(t["p95_latency"] for t in trials)
        avg_max_wait = mean(t["max_waiting"] for t in trials)

        print(f"\nAging rate: {aging_rate}")
        print(f"  Average latency: {avg_latency:.3f}s")
        print(f"  Mean per-trial P95: {avg_p95:.3f}s")
        print(f"  Mean per-trial max wait: {avg_max_wait:.3f}s")
