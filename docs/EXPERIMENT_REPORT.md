# InferTune — Experiment Report

## 1. Objective

Compare FIFO scheduling with an adaptive workload-aware scheduling
policy for synthetic LLM inference requests.

## 2. Architecture

- Workload generator: creates reproducible requests.
- FIFO scheduler: processes requests in arrival order.
- Adaptive scheduler: selects available requests using estimated
  processing cost adjusted by waiting time.
- Benchmark: measures waiting time, latency and throughput.

## 3. Simulation Configuration

- Requests: 1,000 per workload.
- Processing rate: 1,000 tokens/second.
- Arrival rates: 0.2, 0.5, 0.7 and 2.0 requests/second.
- Initial comparison seed: 42.
- Repeated trials: 10 seeds per arrival rate.
- Both policies receive identical workloads.

## 4. Single-Seed Results

| Arrival rate | Scheduler | Avg latency | P95 latency | Max waiting |
|---|---|---:|---:|---:|
| 0.2 | FIFO | 1.557 s | 3.336 s | 4.547 s |
| 0.2 | Adaptive | 1.538 s | 3.074 s | 4.770 s |
| 0.5 | FIFO | 2.687 s | 6.935 s | 11.656 s |
| 0.5 | Adaptive | 2.427 s | 7.159 s | 18.420 s |
| 0.7 | FIFO | 7.755 s | 23.639 s | 34.434 s |
| 0.7 | Adaptive | 6.327 s | 21.832 s | 44.977 s |
| 2.0 | FIFO | 384.970 s | 750.259 s | 790.827 s |
| 2.0 | Adaptive | 292.615 s | 792.409 s | 929.671 s |

## 5. Repeated Trial Results

Average latency across 10 seeds:

| Arrival rate | FIFO | Adaptive | Improvement |
|---|---:|---:|---:|
| 0.2 | 1.581 s | 1.561 s | 1.26% |
| 0.5 | 2.873 s | 2.564 s | 10.74% |
| 0.7 | 10.148 s | 8.038 s | 20.79% |
| 2.0 | 407.424 s | 305.309 s | 25.06% |

## 6. Repeated-Trial Tail Metrics

Mean of per-trial P95 latency and maximum waiting time across 10 seeds.

| Arrival rate | FIFO P95 | Adaptive P95 | FIFO max wait | Adaptive max wait |
|---|---:|---:|---:|---:|
| 0.2 | 3.188 s | 3.089 s | 4.525 s | 5.289 s |
| 0.5 | 7.239 s | 7.362 s | 12.194 s | 16.667 s |
| 0.7 | 23.675 s | 25.524 s | 29.153 s | 43.067 s |
| 2.0 | 774.809 s | 822.273 s | 812.498 s | 955.696 s |

Adaptive scheduling improves average latency but generally worsens
tail latency and maximum waiting time under heavier workloads.

## 7. Interpretation

Adaptive scheduling reduces average latency in all tested workloads.

However, the single-seed results show that P95 latency and maximum
waiting time can increase under adaptive scheduling, particularly
under heavy load.

This reveals a trade-off between average latency and tail performance.

Throughput is identical for both policies because they use the same
workload and simulated processing costs.

## 8. Aging Policy

The adaptive priority heuristic is:

estimated_cost / (1 + aging_rate * waiting_time)

Aging changes scheduling priority based on waiting time. The current
tests demonstrate behaviour in selected workloads, not a formal
starvation-freedom guarantee.

## 9. Limitations

- No real LLM inference is executed.
- No GPU hardware is used.
- No real GPU energy consumption is measured.
- Processing cost is estimated from token counts.
- Only one simulated processing resource is modeled.
- Results are simulation findings, not production performance claims.

## 10. Conclusion

The experiments suggest that workload-aware scheduling can reduce
average latency compared with FIFO under the tested conditions.

However, improvements in average latency do not guarantee better
tail latency or maximum waiting time.

Future work should investigate stronger fairness mechanisms,
tail-latency-aware scheduling and validation with real inference workloads.

## 11. Wait-Guard Threshold Experiment

The wait guard was evaluated at thresholds of 5, 10, 15, 20, 30 and
40 seconds across 10 workload seeds at arrival rates of 0.5 and
0.7 requests/second.

### Findings

At 0.5 requests/second, a 5-second threshold produced the lowest
mean per-trial maximum waiting time (12.153 seconds). A 20-second
threshold produced lower average latency (2.565 seconds).

At 0.7 requests/second, a 5-second threshold produced the lowest
mean per-trial P95 latency (23.675 seconds) and maximum waiting
time (29.153 seconds). A 40-second threshold produced the lowest
average latency (8.114 seconds).

### Interpretation

The threshold affects average latency, tail latency and maximum
waiting differently. No single threshold was best across all
metrics and workload levels.

A future experiment should investigate load-aware threshold
selection rather than assuming one fixed threshold is optimal.

All results are from simulation, not real GPU inference.

## 12. Load-Aware Wait Guard Experiment

### Objective

Evaluate whether dynamically adjusting the starvation-prevention
threshold using estimated queued workload improves scheduling fairness.

### Method

Compared four policies:
- FIFO
- Adaptive scheduling with aging
- Adaptive scheduling with a fixed 20-second wait guard
- Adaptive scheduling with a load-aware wait guard

The load-aware threshold was calculated using:

T = max(T_min, T_base / (1 + Q / Q_ref))

Parameters:
- Base threshold: 20 seconds
- Minimum threshold: 5 seconds
- Queue reference: 10 estimated service-seconds

Used 1,000 synthetic requests per trial, 10 random seeds,
and arrival rates of 0.5 and 0.7 requests per second.

### Results

At 0.5 requests/second:

| Policy | Avg Latency | Mean P95 | Mean Max Wait |
|---|---:|---:|---:|
| FIFO | 2.873 | 7.239 | 12.194 |
| Adaptive | 2.564 | 7.362 | 16.667 |
| Fixed Guard | 2.565 | 7.362 | 16.410 |
| Load-Aware Guard | 2.587 | 7.605 | 14.014 |

At 0.7 requests/second:

| Policy | Avg Latency | Mean P95 | Mean Max Wait |
|---|---:|---:|---:|
| FIFO | 10.148 | 23.675 | 29.153 |
| Adaptive | 8.038 | 25.524 | 43.067 |
| Fixed Guard | 8.782 | 25.119 | 30.222 |
| Load-Aware Guard | 9.531 | 23.737 | 29.153 |

All values are in seconds.

### Interpretation

The load-aware guard reduced maximum waiting compared with
adaptive-only scheduling at both tested arrival rates.

At 0.7 requests/second, it achieved the lowest P95 latency
among the adaptive policies and matched FIFO's mean maximum
waiting time.

However, it increased average latency compared with adaptive-only
scheduling. The results show a trade-off between average efficiency
and tail-latency/fairness.

The load-aware policy is not universally superior. Its effectiveness
depends on workload intensity and the selected threshold parameters.

### Limitations

Queue pressure is estimated from synthetic request token counts
and the configured processing rate. It is not actual GPU utilization,
memory pressure, power consumption, or hardware telemetry.

These are simulation results, not measurements from real inference
hardware.

## 13. Mixed Short and Long Request Experiment

### Objective

Evaluate scheduler behaviour under heterogeneous request sizes,
with particular attention to short-request and long-request fairness.

### Workload

- 1,000 requests per trial.
- 10 random seeds.
- Arrival rates: 0.5 and 0.7 requests/second.
- 70% short requests and 30% long requests.
- Short: 32–256 prompt tokens and 16–128 output tokens.
- Long: 1,024–4,096 prompt tokens and 512–2,048 output tokens.

### Results at 0.7 requests/second

| Policy | Short Avg Wait | Short P95 Wait | Long Avg Wait | Long P95 Wait |
|---|---:|---:|---:|---:|
| FIFO | 10.576 | 30.450 | 10.440 | 29.724 |
| Adaptive | 1.731 | 4.369 | 10.667 | 32.591 |
| Fixed Guard | 5.815 | 24.604 | 10.549 | 30.600 |
| Load-Aware Guard | 8.579 | 30.432 | 10.501 | 29.724 |

All values are in seconds.

### Interpretation

Adaptive scheduling substantially reduced short-request waiting
compared with FIFO. However, long-request average waiting remained
similar to FIFO, while long-request P95 waiting increased.

The fixed and load-aware guards reduced the long-request tail-wait
penalty compared with adaptive-only scheduling.

The load-aware guard matched FIFO's long-request P95 waiting time
in this experiment, while retaining some improvement in short-request
waiting.

These results reveal a trade-off between short-request responsiveness
and long-request fairness.

### Limitations

The workload uses synthetic request sizes and a fixed processing
rate. Request classes are based on prompt-token count.

These results do not establish real GPU performance or prove
starvation under production inference workloads.
