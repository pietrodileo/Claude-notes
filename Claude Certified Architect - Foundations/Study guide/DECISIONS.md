# Decision matrix

[← Guide](README.md) · [Practice these choices →](SCENARIOS.md)

Start with the symptom. The right choice depends on requirements: the same feature can fit one product and be unsuitable for another.

| Scenario / requirement | Candidate choice | Why | Trade-off / verification | Notes |
| --- | --- | --- | --- | --- |
| Follow-up loses its reference | Explicit history management. | The Messages API receives context per request. | Budget, selection, and block integrity. | [1](01-api-context-output.md) |
| Plausible but truncated output | Check stop reason and budget. | The generation ceiling can interrupt data. | More tokens do not fix wrong semantics. | [1](01-api-context-output.md) |
| UI waits for all text | Streaming. | Displays results progressively. | Do not accept partial data as complete. | [1](01-api-context-output.md) |
| Code consumes extracted data | Schema, parsing, and semantic validation. | Format is part of the contract. | Tool choice does not guarantee true values. | [1](01-api-context-output.md) |
| Vague instructions produce variable answers | Specificity and targeted examples. | Reduce ambiguity and demonstrate edge cases. | More tokens; potentially inconsistent examples. | [2](02-prompt-evaluation.md) |
| Comparing prompt versions | Evaluation on a stable, representative dataset. | Makes changes observable. | Avoid overlap between examples and independent verification. | [2](02-prompt-evaluation.md) |
| Formalizable property | Code grader. | Repeatable, inexpensive signal. | Syntax does not establish behavior. | [2](02-prompt-evaluation.md) |
| Open-ended quality with an explicit rubric | Model grader calibrated against human review. | Scales semantic assessment. | Judge bias and variability. | [2](02-prompt-evaluation.md) |
| Time, live data, or exact calculation | Reliable tool. | Operational evidence beats guessing. | Permissions, errors, timeouts, and verified results. | [3](03-tool-use.md) |
| Independent operations | Multiple tool calls and concurrent runtime. | Removes avoidable sequential waits. | Quotas, cost, and partial failures. | [3](03-tool-use.md) |
| B depends on A's result | Sequential execution. | The dependency requires ordering. | Cumulative latency. | [3](03-tool-use.md) |
| Timeout after an operation with side effects | Idempotency and state inspection. | A timeout does not prove the effect never happened. | Blind retries may duplicate effects. | [3](03-tool-use.md) |
| Few documents fit in context | Full-context baseline. | Less complexity and no chunk selection. | Long-context cost, latency, and distraction. | [4](04-rag-search.md) |
| Large corpus or excessive per-request context | RAG. | Selects evidence before generation. | Recall, ingestion, and index updates. | [4](04-rag-search.md) |
| Exact identifier or term query | BM25 alongside semantic search. | Lexical matching complements embedding-based paraphrases. | Tokenization and multiple-index management. | [4](04-rag-search.md) |
| Merge heterogeneous rankings | RRF with consistent IDs. | Combines positions without comparing incompatible scores. | Evaluate parameters and deduplication. | [4](04-rag-search.md) |
| Evidence in candidates but ordered poorly | Reranking. | Considers query intent against candidates. | Adds latency; cannot recover absent evidence. | [4](04-rag-search.md) |
| Fragments lack subjects or references | Chunking and contextual retrieval. | Restore some lost context. | Ingestion cost and enrichment errors. | [4](04-rag-search.md) |
| Known task steps | Workflow. | Easier to constrain and verify. | Less flexibility for novel tasks. | [5](05-workflows-agents.md) |
| Known categories need distinct handling | Routing. | Specializes execution and can save work. | Router errors and out-of-domain requests. | [5](05-workflows-agents.md) |
| Independent assessments of one input | Parallelization + aggregation. | Reduces the burden on each request. | More calls and conflicting results. | [5](05-workflows-agents.md) |
| Output improves through actionable feedback | Evaluator-optimizer. | Uses assessment to guide correction. | Stopping rules, cost, and evaluator quality. | [5](05-workflows-agents.md) |
| Path depends on unpredictable observations | Bounded agentic phase. | Supports exploration and adaptation. | More variability and harder verification. | [5](05-workflows-agents.md) |
| Reusable integration across hosts | MCP. | Standardizes discovery and invocation. | Sessions, authorization, and trust still need management. | [6](06-mcp.md) |
| Model chooses when to acquire data | MCP tool. | Selectable capability within the tool loop. | Policy and backend validation. | [6](06-mcp.md) |
| App includes a selected document | MCP resource. | Application-controlled context. | Client must interpret returned contents. | [6](06-mcp.md) |
| User starts a parameterized procedure | MCP prompt. | Reusable, evaluated template. | Fetching messages does not execute the task. | [6](06-mcp.md) |
| Simple, high-volume task | Fast model that passes evaluations. | Reduces cost and latency. | Inspect retries and cost per success. | [7](07-performance-cloud.md) |
| Difficult task beyond the baseline | Evaluate thinking or a stronger model. | Adds processing capability. | Cost, latency, and compatibility. | [7](07-performance-cloud.md) |
| Frequent requests share long identical input | Cache the stable prefix. | Reuses input processing. | Version-specific TTL, threshold, and write cost. | [7](07-performance-cloud.md) |
| Charts and layout contain evidence | Supported multimodal / PDF input. | Preserves visual information. | Evaluate vision limitations and cost. | [7](07-performance-cloud.md) |
| Source provenance must be verifiable | Structured citations. | Connects answers and source passages. | Verify that citations actually support claims. | [7](07-performance-cloud.md) |
| Reused files or computational analysis | Supported Files API and code execution. | Separates upload, execution, and artifacts. | Availability, context costs, and sandbox behavior vary. | [7](07-performance-cloud.md) |
| Organization standardizes on a cloud | Provider adapter and capability checks. | Aligns identity and infrastructure. | Feature parity and data location are not automatic. | [7](07-performance-cloud.md) |
| Always-useful convention | Concise `CLAUDE.md`. | Shared guidance. | No deterministic enforcement. | [8](08-claude-code.md) |
| Repeated specialized procedure | Skill. | Loads instructions and resources when needed. | Selection and compliance remain behavioral. | [8](08-claude-code.md) |
| Prevent an action before its effect | PreToolUse + relevant access controls. | Intervenes before execution. | Cover alternative paths; PostToolUse is too late. | [8](08-claude-code.md) |
| Verifiable completion criterion | Verification hook/gate and run evidence. | Reduces reliance on the model's claim. | Covers only implemented criteria. | [8](08-claude-code.md) |
| Parallel sessions edit code | Separate worktrees. | Isolates working files. | Merges and integration checks remain necessary. | [8](08-claude-code.md) |

Idempotency, dataset separation, and policy controls are engineering applications, not claims about official exam requirements.
