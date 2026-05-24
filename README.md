# rework-probe-1

Seed repo for the **Pass-2 Phase-1 rework-loop probe batch #1**.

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

---

# mathops

Basic statistics utility module providing mean, median, and mode functions.

## Usage

```python
from mathops import mean

# Arithmetic mean
result = mean([1.0, 2.0, 3.0])
print(result)  # 2.0
```

```python
from mathops import median

# Median (middle value)
result = median([1.0, 2.0, 3.0])
print(result)  # 2.0

# For even-length lists, returns the mean of the two middle values
result = median([1.0, 2.0, 3.0, 4.0])
print(result)  # 2.5
```

```python
from mathops import mode

# Mode (most common value)
result = mode([1.0, 2.0, 2.0, 3.0])
print(result)  # 2.0

# In case of a tie, returns the smallest value
result = mode([1.0, 1.0, 2.0, 2.0, 3.0])
print(result)  # 1.0
```

All functions raise `ValueError` when called with an empty list.
