# Checkpoint 6: Diagnose the platform mismatch from a comparison trace

*Module 5 · Screen 17 of 25 · S13*

Checkpoint Comparing platforms on latency, compliance, and cost · 3 min

Try it now. The comparison trace below shows a deployment platform selected on familiarity failing a customer requirement. Identify the mechanism, then pick the targeted fix from the three options.

### The trace

```
platform_selected = "team_default" # chosen on familiarity
latency_test: measured from dev laptop -> 180ms (looked fine)
customer_region: eu-west, payload 12 KB
compliance_check: data residency = EU-only required
result: REJECTED  reason="data processed outside EU on selected platform"
```

A. Option 1: Optimize the parser to cut the 180ms latency measured on the laptop.

B. Option 2: Remeasure latency from EU-west and select the platform whose region satisfies EU-only residency.

C. Option 3: Add a caching layer to reduce per call cost on the selected platform.
---

[← Previous](../06-comparing-platforms/s12-the-platform-picked-on-familiarity-that-failed-residency.md) · [Module index](../README.md) · [Next →](../07-trust-boundaries/s14-coordinating-several-claude-deployments-with-the-trust-boundaries-holding-under-review.md)
