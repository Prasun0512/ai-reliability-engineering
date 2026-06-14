from __future__ import annotations

from .reliability import ReliabilityState, invoke_with_retry


def main() -> None:
    state = ReliabilityState()
    print(invoke_with_retry(state, "req-1", fail_until_attempt=2))
    print(state)


if __name__ == "__main__":
    main()
