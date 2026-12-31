# InferTune Scheduler Design — Version 1

## Objective
Compare FIFO scheduling against an adaptive workload-aware scheduling policy.

## 1. FIFO Baseline
- Process requests in arrival order.
- Never reorder queued requests.
- Use the same simulated compute resources as the adaptive policy.

## 2. Adaptive Policy
- Estimate request processing cost from prompt and output token counts.
- Consider queued request sizes when selecting the next request.
- Prioritize requests with lower estimated processing cost.
- Include an aging mechanism to prevent long requests from waiting indefinitely.

## 3. Metrics
- Average waiting time.
- Average completion time.
- P50 and P95 latency.
- Throughput.
- Maximum waiting time.
- Long-request starvation.

## 4. Experiment Requirements
- Both policies receive identical workloads.
- Both use identical simulated processing-cost assumptions.
- Use fixed random seeds.
- Report simulated results only.
- Test low, medium and high arrival rates.

## 5. Limitations
- No real LLM inference is executed.
- No GPU performance is measured.
- Energy consumption is not measured in this experiment.
- Results represent a scheduling simulation, not production GPU performance.
