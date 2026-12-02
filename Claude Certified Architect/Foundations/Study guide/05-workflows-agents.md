# 5. Workflows and agents: how much autonomy is useful?

[← Architect guide](../../README.md) · [Decision matrix](../../DECISIONS.md) · [Sources](../../SOURCES.md)

[← Guide](README.md) · [Next: MCP →](06-mcp.md)


**Illustrated study card:**

![Foundations study card 07: Choose a workflow or agent pattern](../../study-diagrams/full-course/images/07-foundations-workflows-and-agents.png)

## The distinction is control over the path

In a **workflow**, the application determines the execution path. It can include LLM decisions, branches, and loops; it need not be linear. In an **agent**, the model dynamically chooses how to use tools to pursue a goal.

Do not distinguish them by counting calls. One tool call does not establish an agentic architecture, and a ten-call pipeline can be entirely predefined. Ask who chooses the next step and which observations inform that choice.

Start with the simplest system that meets the task. For a known process, workflows are easier to test, instrument, and constrain. Agents add flexibility when tasks and paths are unpredictable, at the cost of verification effort, latency, and variability.

## Course patterns

| Pattern | Shape | Use it when | Trade-off |
| --- | --- | --- | --- |
| Chaining | A → B → C, with optional intermediate checks. | Tasks depend on previous results. | Cumulative latency and error propagation. |
| Parallelization | Independent subtasks → aggregator. | Separate assessments or independent sections are useful. | More requests, cost, and partial-result handling. |
| Routing | Classification → specialized pipeline. | Recognizable categories need different handling. | The router can choose the wrong branch. |
| Evaluator-optimizer | Produce → evaluate → revise. | Quality can be assessed with actionable criteria. | More iterations and possible apparent convergence. |
| Agent loop | Observe → decide → act → observe. | The path emerges from the environment and results. | Less predictable execution and success. |

**Chaining.** Revision can be a separate step when generation and constraint compliance compete in one prompt. Between steps, run deterministic parsing, checks, or transformations. Do not add an LLM where a function suffices.

**Parallelization.** The course evaluates the same object against different materials using specialized prompts, then aggregates. Concurrent branch latency is roughly the slowest branch plus aggregation and overhead; cost includes all branches. It is not automatically cheaper. Branches modifying shared state need coordination.

**Routing.** Only the selected branch handles the task, unlike fan-out to every specialist. A router may also choose a cheaper model for simpler requests. Evaluate categories, ambiguous inputs, and out-of-domain behavior.

**Evaluator-optimizer.** In the image-to-CAD example, a producer creates the model, a rendering makes it observable, and an evaluator compares it with the original image. Feedback should explain how to improve, rather than only assign a score. Define acceptance criteria and an iteration limit.

## Design tools and observations together

Simple, composable tools let models adapt to unanticipated tasks. Claude Code combines reading, searching, shell commands, and editing to implement features without a dedicated tool for every possible refactoring.

Generic tools offer flexibility but broaden the action space. **Engineering application:** choose the minimum useful abstraction for the domain. A billing assistant may need a specific refund-request tool rather than a shell with unrestricted database access.

Every action needs a verifiable observation. Reading code before editing, inspecting an API result, and taking a screenshot after an interaction apply the same principle: the agent needs to know the current state.

Computer use follows the tool loop: the model proposes mouse or keyboard input, an environment executes it, and observations return. Interfaces change; without feedback, the model may continue acting on a state that is no longer true.

## Success, stopping, and recovery

“The agent says it is done” is a claim, not a success condition. Define observable evidence: passing tests, a generated file, verified system state, or explicit quality criteria.

**Engineering application.** Set turn, time, and cost budgets; preserve checkpoints; distinguish reads, reversible writes, and actions that are difficult to undo. Ask for decisive missing information instead of guessing. After repeated failures with no new information, escalation may be better than another retry.

You do not need one architecture for the whole product. A workflow can contain a bounded agentic phase and pass its result to deterministic validators. This is often useful when only part of the task requires exploration.

## Checkpoint

You must extract contract data and write a report with fixed sections. Do you need an autonomous agent? If the steps are known, prefer extraction, validation, and generation in a workflow. A bounded agent may help search related clauses when document navigation is unpredictable. Additional autonomy needs a concrete justification.

## Sources

- [Agents and workflows](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/076-agents-and-workflows.md)
- [Parallelization workflows](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/077-parallelization-workflows.md)
- [Chaining workflows](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/078-chaining-workflows.md)
- [Routing workflows](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/079-routing-workflows.md)
- [Agents and tools](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/080-agents-and-tools.md)
- [Environment inspection](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/081-environment-inspection.md)
- [Workflows vs agents](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/082-workflows-vs-agents.md)
- [How Computer Use works](../Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/09-agents/080-how-computer-use-works.md)
- [Qualities of agents](../Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/09-agents/081-qualities-of-agents.md)

Source pages include captions and time references where available.

## Professional extension

[Requirements and business value before patterns](../../Professional/01-guide.md#1-requirements-and-business-value-before-patterns) · [Augmented LLMs workflows and agents](../../Professional/01-guide.md#2-augmented-llms-workflows-and-agents) · [When to split work across agents](../../Professional/01-guide.md#3-when-to-split-work-across-agents). Read these sections for the additional architectural conditions and version clarifications; the prerequisite mechanics above are not repeated there.
