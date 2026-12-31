from statistics import mean

from workloads.generator import generate_workload
from scheduler.fifo import run_fifo
from scheduler.adaptive import run_adaptive


rates = [0.2, 0.5, 0.7, 2.0]

print("InferTune Load Sweep — SIMULATION ONLY")
print("-" * 75)
print(f"{'Rate':<10}{'Policy':<12}{'Avg latency':<18}{'P95 latency':<18}")

for rate in rates:
    workload = generate_workload(
        num_requests=1000,
        arrival_rate=rate,
        seed=42,
    )

    for name, scheduler in [
        ("FIFO", run_fifo),
        ("Adaptive", run_adaptive),
    ]:
        results = scheduler(workload)
        latencies = sorted(r.latency for r in results)
        p95 = latencies[round((len(latencies) - 1) * 0.95)]

        print(
            f"{rate:<10.1f}{name:<12}"
            f"{mean(latencies):<18.3f}{p95:<18.3f}"
        )
