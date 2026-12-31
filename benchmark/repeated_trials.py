from statistics import mean

from workloads.generator import generate_workload
from scheduler.fifo import run_fifo
from scheduler.adaptive import run_adaptive
from benchmark.metrics import calculate_metrics


rates = [0.2, 0.5, 0.7, 2.0]
seeds = range(10)

print("InferTune: Repeated Trials — SIMULATION ONLY")
print("=" * 75)

for rate in rates:
    fifo_trials = []
    adaptive_trials = []

    for seed in seeds:
        workload = generate_workload(
            num_requests=1000,
            arrival_rate=rate,
            seed=seed,
        )

        fifo = run_fifo(workload)
        adaptive = run_adaptive(workload)

        fifo_trials.append(calculate_metrics(fifo))
        adaptive_trials.append(calculate_metrics(adaptive))

    print(f"\nArrival rate: {rate} requests/second")

    for name, trials in [
        ("FIFO", fifo_trials),
        ("Adaptive", adaptive_trials),
    ]:
        avg_latency = mean(t["average_latency"] for t in trials)
        avg_p95 = mean(t["p95_latency"] for t in trials)
        avg_max_wait = mean(t["max_waiting"] for t in trials)

        print(f"\n{name}")
        print(f"  Average latency:       {avg_latency:.3f}s")
        print(f"  Mean per-trial P95:    {avg_p95:.3f}s")
        print(f"  Mean per-trial max wait: {avg_max_wait:.3f}s")

    fifo_latency = mean(t["average_latency"] for t in fifo_trials)
    adaptive_latency = mean(t["average_latency"] for t in adaptive_trials)

    improvement = (fifo_latency - adaptive_latency) / fifo_latency * 100

    print(f"\nAdaptive average latency improvement: {improvement:.2f}%")
