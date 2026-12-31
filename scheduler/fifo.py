from dataclasses import dataclass
from workloads.generator import InferenceRequest


@dataclass
class ScheduledRequest:
    request_id: int
    arrival_time: float
    start_time: float
    completion_time: float
    waiting_time: float
    latency: float


def run_fifo(
    requests: list[InferenceRequest],
    processing_rate: float = 1000.0,
) -> list[ScheduledRequest]:
    """Simulate FIFO scheduling using token-based processing cost."""

    if processing_rate <= 0:
        raise ValueError("processing_rate must be positive")

    results = []
    available_time = 0.0

    for request in requests:
        start_time = max(request.arrival_time, available_time)

        processing_time = (
            request.prompt_tokens + request.output_tokens
        ) / processing_rate

        completion_time = start_time + processing_time

        results.append(
            ScheduledRequest(
                request_id=request.request_id,
                arrival_time=request.arrival_time,
                start_time=start_time,
                completion_time=completion_time,
                waiting_time=start_time - request.arrival_time,
                latency=completion_time - request.arrival_time,
            )
        )

        available_time = completion_time

    return results
