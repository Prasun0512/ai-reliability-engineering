import unittest

from src.reliability import ReliabilityState, invoke_with_retry


class ReliabilityTests(unittest.TestCase):
    def test_retry_eventually_succeeds(self) -> None:
        state = ReliabilityState()
        result = invoke_with_retry(state, "req-1", fail_until_attempt=1)
        self.assertEqual(result, "primary_success")
        self.assertIn("primary:success", state.audit)

    def test_poison_queue_after_retry_budget(self) -> None:
        state = ReliabilityState()
        result = invoke_with_retry(state, "req-2", fail_until_attempt=99, max_attempts=2)
        self.assertEqual(result, "degraded_response")
        self.assertIn("req-2", state.poison_queue)

    def test_circuit_breaker_degrades_immediately(self) -> None:
        state = ReliabilityState(failures=3)
        result = invoke_with_retry(state, "req-3")
        self.assertEqual(result, "degraded_response")
        self.assertIn("circuit:open", state.audit)


if __name__ == "__main__":
    unittest.main()
