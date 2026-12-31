from statistics import mean


def percentile(values, p):
    ordered = sorted(values)
    index = round((len(ordered) - 1) * p / 100)
    return ordered[index]


def calculate_metrics(results):
    waiting = [r.waiting_time for r in results]
    latency = [r.latency for r in results]

    total_duration = (
        max(r.completion_time for r in results)
        - min(r.arrival_time for r in results)
    )

    return {
        "average_waiting": mean(waiting),
        "average_latency": mean(latency),
        "p50_latency": percentile(latency, 50),
        "p95_latency": percentile(latency, 95),
        "max_waiting": max(waiting),
        "throughput": len(results) / total_duration,
    }
