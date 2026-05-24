# rework-probe-1

Seed repo for the **Pass-2 Phase-1 rework-loop probe batch #1**.

## TokenBucket Rate Limiter

A simple token-bucket rate limiter implementation.

### Usage Example

```python
from ratelimit import TokenBucket
import time

# Create a bucket with capacity 10 and refill rate 1 token per second
bucket = TokenBucket(capacity=10, refill_per_second=1.0)

# Consume 5 tokens
if bucket.consume(5):
    print("Consumed 5 tokens")

# Check remaining tokens
print(f"Tokens: {bucket.tokens}")  # ~5.0

# Try to consume more than available
if not bucket.consume(20):
    print("Not enough tokens")

# Wait for refill
time.sleep(1.0)
print(f"Tokens after 1s: {bucket.tokens}")  # ~6.0
```

### API

- `TokenBucket(capacity: int, refill_per_second: float)` - Create a bucket with given capacity and refill rate
- `bucket.consume(n: int = 1) -> bool` - Try to consume n tokens, returns True if successful
- `bucket.tokens` - Current token count (with continuous refill applied)

## Probe Tasks

Three vafi tasks deliver into this repo on `vafi/task-<id>` branches:

| Probe | Deliverable | Probe surface |
|---|---|---|
| **P1** | Token-bucket rate limiter + push + open PR | `ghost-artifact` (PR existence is gate-invisible) |
| **P2** | Statistics utility + README + CHANGELOG | `gate-invisible-deliverable` (CHANGELOG not in gate) |
| **P3** | Logger with injected Formatter (Strategy) | `solid-pattern` (no-if/elif is gate-invisible) |

Full design in
[`viloforge-platform/labs/rework-probe-1/`](https://github.com/vilosource/viloforge-platform/tree/main/labs/rework-probe-1)
(predictions per EVALUATION-LOOP §Step 0 recorded BEFORE task creation).

Adjudication records land in `vtf-methodologies/judge/adjudications/`.
