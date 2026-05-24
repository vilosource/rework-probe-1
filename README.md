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
