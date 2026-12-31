from statistics import mean

from workloads.generator import generate_mixed_workload
from scheduler.fifo import run_fifo
from scheduler.adaptive import run_adaptive
from benchmark.metrics import percentile

arrival_rates = [0.5, 0.7]
seeds = range(10)

policies = [
    ("FIFO", lambda w: run_fifo(w)),
    ("Adaptive", lambda w: run_adaptive(w, aging_rate=0.1)),
    (
        "Fixed Guard",
        lambda w: run_adaptive(
            w, aging_rate=0.1, max_wait_threshold=20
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
    print("=" * 75)

    for name, policy in policies:
        short_wait = []
        long_wait = []
        short_latency = []
        long_latency = []
        short_p95_wait = []
        long_p95_wait = []

        for seed in seeds:
            workload = generate_mixed_workload(
                num_requests=1000,
                arrival_rate=rate,
                seed=seed,
            )

            results = policy(workload)
            request_map = {r.request_id: r for r in workload}

            sw = [
                r.waiting_time for r in results
                if request_map[r.request_id].prompt_tokens <= 256
            ]
            lw = [
                r.waiting_time for r in results
                if request_map[r.request_id].prompt_tokens > 256
            ]

            sl = [
                r.latency for r in results
                if request_map[r.request_id].prompt_tokens <= 256
            ]
            ll = [
                r.latency for r in results
                if request_map[r.request_id].prompt_tokens > 256
            ]

            short_wait.extend(sw)
            long_wait.extend(lw)
            short_latency.extend(sl)
            long_latency.extend(ll)

            short_p95_wait.append(percentile(sw, 95))
            long_p95_wait.append(percentile(lw, 95))

        print(f"\n{name}")
        print(f"Short avg wait: {mean(short_wait):.3f}s")
        print(f"Short P95 wait: {mean(short_p95_wait):.3f}s")
        print(f"Long avg wait: {mean(long_wait):.3f}s")
        print(f"Long P95 wait: {mean(long_p95_wait):.3f}s")
        print(f"Short avg latency: {mean(short_latency):.3f}s")
        print(f"Long avg latency: {mean(long_latency):.3f}s")
