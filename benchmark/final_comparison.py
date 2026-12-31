from workloads.generator import generate_workload
from scheduler.fifo import run_fifo
from scheduler.adaptive import run_adaptive
from benchmark.metrics import calculate_metrics


print("InferTune Benchmark — SIMULATION ONLY")
print("=" * 65)

for rate in [0.2, 0.5, 0.7, 2.0]:
    workload = generate_workload(1000, arrival_rate=rate, seed=42)

    print(f"\nArrival rate: {rate} requests/second")

    for name, scheduler in [
        ("FIFO", run_fifo),
        ("Adaptive", run_adaptive),
    ]:
        metrics = calculate_metrics(scheduler(workload))

        print(f"\n{name}")
        for metric, value in metrics.items():
            print(f"  {metric}: {value:.4f}")
