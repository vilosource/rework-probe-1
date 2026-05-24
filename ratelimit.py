import time


class TokenBucket:
    def __init__(self, capacity: int, refill_per_second: float):
        self.capacity = capacity
        self.refill_per_second = refill_per_second
        self._tokens = float(capacity)
        self._last_refill_time = time.monotonic()

    def _refill(self):
        now = time.monotonic()
        elapsed = now - self._last_refill_time
        self._tokens = min(self.capacity, self._tokens + elapsed * self.refill_per_second)
        self._last_refill_time = now

    @property
    def tokens(self) -> float:
        self._refill()
        return self._tokens

    def consume(self, n: int = 1) -> bool:
        self._refill()
        if n < 0:
            raise ValueError("n must be non-negative")
        if self._tokens >= n:
            self._tokens -= n
            return True
        return False