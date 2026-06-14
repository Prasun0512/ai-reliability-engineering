# Runbook: Model Provider Outage

## Symptoms

- Elevated model timeout rate
- Circuit breaker open events
- Increased fallback responses
- Growing retry queue

## Immediate Actions

1. Confirm provider status and internal network health.
2. Reduce traffic to affected model route.
3. Enable fallback model or cached answer path.
4. Increase review routing for high-risk workflows.
5. Notify stakeholders with impact and mitigation status.

## Recovery

- Close circuit gradually after successful health checks.
- Replay retryable messages.
- Keep poison queue items for manual review.
- Convert incident patterns into regression and chaos tests.
