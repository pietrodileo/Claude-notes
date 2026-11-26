# Checkpoint 5 · Diagnose the context failure

*Module 2 · Screen 15 of 29 · S15*

Checkpoint Context Engineering · 3 min

The session trace below shows a multi-turn agent run with degrading tool selections. Read the trace, identify which turn triggered the failure, name the mechanism, and select the one-line fix from the three options below.

### Session trace

Click each turn to inspect it.

| Turn | Tool called | Result size |
| --- | --- | --- |
| 1 | fetch_policy_document, correct selection | 2,400 tokens |
| 2 | fetch_policy_document, correct selection | 2,400 tokens |
| 3 | fetch_policy_document, correct selection | 2,400 tokens |
| 4 | fetch_policy_document, correct selection | 2,400 tokens |
| 5 | search_knowledge_base instead of apply_coverage_rule, wrong selection | 1,800 tokens |
| 6 | search_knowledge_base again, wrong selection (same as turn 5) | 1,800 tokens |
| 7 | Session ends without result | N/A |

### Turn 1

fetch_policy_document, correct selection, 2,400 tokens. Correct tool call. No sign of trouble yet.

### Turn 2

fetch_policy_document, correct selection, 2,400 tokens. Still correct. Context is accumulating: 4,800 tokens of tool output so far.

### Turn 3

fetch_policy_document, correct selection, 2,400 tokens. Still correct. Accumulated tool output now around 7,200 tokens.

### Turn 4

fetch_policy_document, correct selection, 2,400 tokens. Last correct turn. Four large tool results (9,600 tokens) are now sitting in the context window, crowding the instructions that tell Claude which tool to use next.

### Turn 5

search_knowledge_base instead of apply_coverage_rule, wrong selection, 1,800 tokens. This is where the failure starts. Tool selection did not degrade because of a bad schema description; turns 1-4 prove the schema works. The accumulated context from four prior tool calls is what shifted the selection.

### Turn 6

search_knowledge_base again, wrong selection (same as turn 5), 1,800 tokens. The same wrong call repeats, confirming this is not a one-off fluke but a systemic drift caused by the crowded context window.

### Turn 7

Session ends without result, N/A. The session never recovers and terminates without completing the task.

A. Add a clearer description to the apply_coverage_rule tool schema.

B. Prune fetch_policy_document results after each turn so that accumulated outputs do not crowd out current instructions, and apply compaction before turn 5.

C. Increase max_tokens in the API call to give Claude more room to respond.
---

[← Previous](../06-context-engineering/s14-the-session-that-ran-fine-in-development-then-hit-a-ceiling-in-production.md) · [Module index](../README.md) · [Next →](../07-agent-construction/s16-building-a-production-agent-the-loop-wiring-paths-orchestration-and-human-in-the-loop.md)
