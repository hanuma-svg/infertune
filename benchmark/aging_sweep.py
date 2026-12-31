from statistics import mean

from workloads.generator import generate_workload
from scheduler.adaptive import run_adaptive
from benchmark.metrics import percentile

workload = generate_workload(
    num_requests=1000,
    arrival_rate=0.7,
    seed=42,
)

aging_rates = [0.0, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5]

print("InferTune: Detailed Aging Rate Experiment")
print("SIMULATION ONLY")
print("-" * 75)

for aging_rate in aging_rates:
    results = run_adaptive(
        workload,
        aging_rate=aging_rate,
    )

    waiting = [r.waiting_time for r in results]
    latency = [r.latency for r in results]

    print(f"\nAging rate: {aging_rate}")
    print(f"Average latency: {mean(latency):.3f}s")
    print(f"P95 latency:     {percentile(latency, 95):.3f}s")
    print(f"Maximum waiting: {max(waiting):.3f}s")
