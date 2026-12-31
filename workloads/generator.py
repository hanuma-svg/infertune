from dataclasses import dataclass
import random


@dataclass(frozen=True)
class InferenceRequest:
    request_id: int
    arrival_time: float
    prompt_tokens: int
    output_tokens: int


def generate_workload(
    num_requests: int = 100,
    arrival_rate: float = 2.0,
    seed: int = 42,
) -> list[InferenceRequest]:

    if num_requests <= 0:
        raise ValueError("num_requests must be positive")

    if arrival_rate <= 0:
        raise ValueError("arrival_rate must be positive")

    rng = random.Random(seed)
    requests = []
    arrival_time = 0.0

    for request_id in range(num_requests):
        arrival_time += rng.expovariate(arrival_rate)

        requests.append(
            InferenceRequest(
                request_id=request_id,
                arrival_time=arrival_time,
                prompt_tokens=rng.randint(32, 2048),
                output_tokens=rng.randint(16, 512),
            )
        )

    return requests


def generate_mixed_workload(
    num_requests: int = 100,
    arrival_rate: float = 2.0,
    seed: int = 42,
    short_fraction: float = 0.7,
) -> list[InferenceRequest]:
    """Generate a reproducible mix of short and long requests."""

    if num_requests <= 0:
        raise ValueError("num_requests must be positive")

    if arrival_rate <= 0:
        raise ValueError("arrival_rate must be positive")

    if not 0 <= short_fraction <= 1:
        raise ValueError("short_fraction must be between 0 and 1")

    rng = random.Random(seed)
    requests = []
    arrival_time = 0.0

    for request_id in range(num_requests):
        arrival_time += rng.expovariate(arrival_rate)

        if rng.random() < short_fraction:
            prompt_tokens = rng.randint(32, 256)
            output_tokens = rng.randint(16, 128)
        else:
            prompt_tokens = rng.randint(1024, 4096)
            output_tokens = rng.randint(512, 2048)

        requests.append(
            InferenceRequest(
                request_id=request_id,
                arrival_time=arrival_time,
                prompt_tokens=prompt_tokens,
                output_tokens=output_tokens,
            )
        )

    return requests
