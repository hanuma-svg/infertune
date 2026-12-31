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
