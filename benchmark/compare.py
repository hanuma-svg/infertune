import statistics

from workloads.generator import generate_workload
from scheduler.fifo import run_fifo
from scheduler.adaptive import run_adaptive


def percentile(values, p):
    ordered = sorted(values)
    index = round((len(ordered) - 1) * p / 100)
    return ordered[index]


def summarize(name, results):
    waiting = [r.waiting_time for r in results]
    latency = [r.latency for r in results]

    print(f"\n{name}")
    print("-" * 35)
    print(f"Average waiting time: {statistics.mean(waiting):.4f}s")
    print(f"Average latency:      {statistics.mean(latency):.4f}s")
    print(f"P50 latency:          {percentile(latency, 50):.4f}s")
    print(f"P95 latency:          {percentile(latency, 95):.4f}s")
    print(f"Maximum waiting time: {max(waiting):.4f}s")


if __name__ == "__main__":
    workload = generate_workload(
        num_requests=1000,
        arrival_rate=2.0,
        seed=42,
    )

    fifo_results = run_fifo(workload)
    adaptive_results = run_adaptive(workload)

    print("InferTune: FIFO vs Adaptive")
    print("Requests:", len(workload))
    print("Arrival rate: 2.0 requests/second")
    print("Processing rate: 1000 tokens/second")
    print("SIMULATION ONLY")

    summarize("FIFO", fifo_results)
    summarize("Adaptive", adaptive_results)
