from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ReliabilityState:
    failures: int = 0
    circuit_open: bool = False
    poison_queue: list[str] = field(default_factory=list)
    audit: list[str] = field(default_factory=list)


def circuit_breaker_allows(state: ReliabilityState, threshold: int = 3) -> bool:
    state.circuit_open = state.failures >= threshold
    if state.circuit_open:
        state.audit.append("circuit:open")
        return False
    state.audit.append("circuit:closed")
    return True


def invoke_with_retry(
    state: ReliabilityState,
    request_id: str,
    fail_until_attempt: int = 0,
    max_attempts: int = 3,
) -> str:
    if not circuit_breaker_allows(state):
        return fallback_response(state, "circuit_open")

    for attempt in range(1, max_attempts + 1):
        state.audit.append(f"attempt:{attempt}")
        if attempt > fail_until_attempt:
            state.failures = 0
            state.audit.append("primary:success")
            return "primary_success"
        state.failures += 1
        state.audit.append("primary:failure")

    state.poison_queue.append(request_id)
    state.audit.append("poison_queue:published")
    return fallback_response(state, "max_attempts_exceeded")


def fallback_response(state: ReliabilityState, reason: str) -> str:
    state.audit.append(f"fallback:{reason}")
    return "degraded_response"
