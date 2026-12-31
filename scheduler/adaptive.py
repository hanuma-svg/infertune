from workloads.generator import InferenceRequest
from scheduler.fifo import ScheduledRequest


def run_adaptive(
    requests: list[InferenceRequest],
    processing_rate: float = 1000.0,
    aging_rate: float = 0.1,
    max_wait_threshold: float | None = None,
    load_aware_wait_guard: bool = False,
    min_wait_threshold: float = 5.0,
    queue_reference: float = 10.0,
) -> list[ScheduledRequest]:
    """Shortest-job scheduling with aging and optional load-aware wait guard."""

    if processing_rate <= 0:
        raise ValueError("processing_rate must be positive")
    if aging_rate < 0:
        raise ValueError("aging_rate cannot be negative")
    if max_wait_threshold is not None and max_wait_threshold <= 0:
        raise ValueError("max_wait_threshold must be positive")
    if min_wait_threshold <= 0:
        raise ValueError("min_wait_threshold must be positive")
    if queue_reference <= 0:
        raise ValueError("queue_reference must be positive")
    if load_aware_wait_guard and max_wait_threshold is None:
        raise ValueError(
            "max_wait_threshold is required for load-aware mode"
        )
    if (
        load_aware_wait_guard
        and min_wait_threshold > max_wait_threshold
    ):
        raise ValueError(
            "min_wait_threshold cannot exceed max_wait_threshold"
        )

    pending = list(requests)
    results = []
    current_time = 0.0

    while pending:
        available = [
            r for r in pending if r.arrival_time <= current_time
        ]

        if not available:
            current_time = min(r.arrival_time for r in pending)
            available = [
                r for r in pending if r.arrival_time <= current_time
            ]

        threshold = max_wait_threshold

        if load_aware_wait_guard:
            queue_work = sum(
                (r.prompt_tokens + r.output_tokens) / processing_rate
                for r in available
            )

            threshold = max(
                min_wait_threshold,
                max_wait_threshold
                / (1 + queue_work / queue_reference),
            )

        overdue = []

        if threshold is not None:
            overdue = [
                r for r in available
                if current_time - r.arrival_time >= threshold
            ]

        if overdue:
            selected = min(overdue, key=lambda r: r.arrival_time)
        else:
            def priority(request):
                cost = (
                    request.prompt_tokens + request.output_tokens
                ) / processing_rate

                waited = current_time - request.arrival_time

                return cost / (1 + aging_rate * waited)

            selected = min(available, key=priority)

        pending.remove(selected)

        start_time = current_time
        processing_time = (
            selected.prompt_tokens + selected.output_tokens
        ) / processing_rate
        completion_time = start_time + processing_time

        results.append(
            ScheduledRequest(
                request_id=selected.request_id,
                arrival_time=selected.arrival_time,
                start_time=start_time,
                completion_time=completion_time,
                waiting_time=start_time - selected.arrival_time,
                latency=completion_time - selected.arrival_time,
            )
        )

        current_time = completion_time

    return results
