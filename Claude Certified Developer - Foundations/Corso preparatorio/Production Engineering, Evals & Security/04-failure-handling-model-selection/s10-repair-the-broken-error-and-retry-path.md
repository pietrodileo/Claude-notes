# Repair the broken error and retry path

*Module 4 · Screen 10 of 23 · S10*

Checkpoint Failure Handling · 8 min

The block below has one defect. Identify it and write the corrected version.

### Broken code shown to the learner

```
def call_with_retry(make_call, max_attempts=5):
    for attempt in range(max_attempts):
        try:
            return make_call()
        except Exception:
            time.sleep(0)
    raise RetryBudgetExhausted()
```

[Free-response field: Name the defect, then write the corrected version of call_with_retry()…]
---

[← Previous](../04-failure-handling-model-selection/s09-the-call-that-never-failed-in-development.md) · [Module index](../README.md) · [Next →](../04-failure-handling-model-selection/s10a-model-selection-in-production.md)
