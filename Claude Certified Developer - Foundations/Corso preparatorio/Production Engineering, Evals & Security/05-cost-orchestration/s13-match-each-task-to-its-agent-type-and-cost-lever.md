# Match each task to its agent type and cost lever

*Module 4 · Screen 15 of 23 · S13*

Checkpoint Cost & Orchestration · 8 min

Try it now. For each of the four scenarios below, select the configuration snippet that best matches it. Each snippet is labeled with its agent type and the primary cost lever it uses.

### Labeled configuration snippets

```
A  orchestrator_worker(lead=LARGE, workers=SMALL, n=5)    # lever: parallel split
B  single_agent(model=SMALL, batch=True, cache=True)      # lever: Message Batches API (~50% cost reduction) + prompt caching
C  single_agent(model=SMALL, retrieval="fetch_once")      # lever: model choice
D  single_agent(model=SMALL, stream=True)                 # lever: streaming
```

### A single-fact lookup against a stable reference corpus

A

B

C

D

### A broad research question that splits into independent parts explored at once

A

B

C

D

### A user-facing request where the reply should feel instant

A

B

C

D

### A cost-sensitive, non-urgent batch job

A

B

C

D
---

[← Previous](../05-cost-orchestration/s12-the-parallel-fan-out-that-tripled-the-bill.md) · [Module index](../README.md) · [Next →](../06-security/s14-securing-the-integration-against-untrusted-input-and-a-regulated-review.md)
