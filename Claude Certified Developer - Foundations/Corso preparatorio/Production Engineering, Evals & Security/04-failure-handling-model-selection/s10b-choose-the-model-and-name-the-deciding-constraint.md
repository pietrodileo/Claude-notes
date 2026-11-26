# Choose the model and name the deciding constraint

*Module 4 · Screen 12 of 23 · S10B*

Checkpoint Model Selection · 2 min

**For each scenario, pick the model tier (Opus, Sonnet, or Haiku) and identify the one constraint that drives the decision.**

**Scenario 1.** A high-volume classification step labels millions of short messages per day; an eval shows Haiku holding the quality bar. Which choice is best?

A. Opus, the deciding constraint is reasoning depth on ambiguous messages

B. Sonnet, the deciding constraint is balancing quality and speed across volume

C. Haiku, the deciding constraint is cost-at-volume, since the eval confirms the quality bar still holds

D. Opus, the deciding constraint is consistency across millions of requests

**Scenario 2.** A multi-step agent plans a dependent refactor where a wrong early step is expensive; an eval shows Sonnet missing the bar on the hardest cases. Which choice is best?

A. Sonnet, the deciding constraint is cost efficiency on a long agent run

B. Opus, the deciding constraint is quality on hard reasoning where the cost of a wrong answer is high

C. Haiku, the deciding constraint is speed across many sequential steps

D. Sonnet, the deciding constraint is latency on dependent steps

**Scenario 3.** Mixed traffic: most requests are simple lookups, a few are complex synthesis. Which approach is best?

A. Opus for everything, the deciding constraint is guaranteeing quality on the complex requests

B. Haiku for everything, the deciding constraint is minimizing cost across all traffic

C. Sonnet for everything, the deciding constraint is a single balanced model for mixed needs

D. Route: a Sonnet (or Haiku) default with an Opus override on the complex requests, the deciding constraint is that traffic is mixed
---

[← Previous](../04-failure-handling-model-selection/s10a-model-selection-in-production.md) · [Module index](../README.md) · [Next →](../05-cost-orchestration/s11-keeping-cost-latency-and-reliability-in-budget-across-agents.md)
