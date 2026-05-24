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

## Logger: Strategy Pattern Implementation

This project includes a `Logger` that demonstrates the **Strategy pattern** for configurable log formatting.

### Strategy Pattern Overview

The Strategy pattern allows behavior to be selected at runtime by injecting a strategy object. Here, the `Formatter` protocol defines the strategy interface, and different implementations (`JSONFormatter`, `TextFormatter`) provide concrete formatting algorithms.

The `Logger` delegates formatting to the injected strategy without inspecting its type or using conditional logic. New formatters can be added without modifying `Logger`.

### Usage Example

```python
from logger import Logger, JSONFormatter, TextFormatter

# JSON formatting
json_logger = Logger(JSONFormatter())
json_logger.emit('INFO', 'hello')
# Returns: {"level": "INFO", "message": "hello"}

# Text formatting
text_logger = Logger(TextFormatter())
text_logger.emit('WARN', 'oops')
# Returns: [WARN] oops
```

### Extensibility

New formatters can be added by implementing the `Formatter` protocol:

```python
class XMLFormatter:
    def format(self, level: str, message: str) -> str:
        return f'<log level="{level}">{message}</log>'

xml_logger = Logger(XMLFormatter())
xml_logger.emit('ERROR', 'failed')
# Returns: <log level="ERROR">failed</log>
```

This requires no changes to `Logger` — the Strategy pattern enables open/closed extensibility.