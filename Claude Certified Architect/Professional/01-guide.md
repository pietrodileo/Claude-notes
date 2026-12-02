# Thematic study guide

[← Architect guide](../README.md) · [Professional index](README.md) · [Decision matrix](../DECISIONS.md) · [Sources](../SOURCES.md)

Preparation for Claude Certified Architect – Professional on 6 December 2026. English edition dated 1 December 2026, integrating the supplied V1 full-course transcript and the supplied T2 transcript. T2’s title, author, and publication date remain unverified. The reference syllabus is Exam Guide v1.1 effective November 2026; the 7 December revision is excluded from the mapping.

**Attribution.** Unlabelled paragraphs synthesise the source courses. **Clarification** corrects or qualifies a course claim; **Additional explanation** identifies reasoning or design choices added here. V1 references use timestamps from its attachment and video link; they were checked against the text, not audiovisual playback. T2 references use editorial lesson segments because its transcript has no timecodes. See the [archived T2 transcript](transcripts/T2-supplied-transcript.txt) and source register. D1–D7 identify official domains, not invented objective numbers.

## 1 Requirements and business value before patterns

**Key idea.** Turn a feature request into a problem with acceptance criteria: inputs, useful outcomes, constraints, and consequences of failure. “We want an agent” assumes a solution; “reduce report preparation time within a budget” allows alternatives to be compared.

The course connects decisions to efficiency, transformation, productivity, cost, and performance SLAs. State the value of a design together with its cost on other dimensions. Greater autonomy can improve coverage of exploratory work while worsening cost, latency, and predictability.

Before selecting a pattern, involve the sponsor, people doing the work, data owners, security and compliance, and the operations team. Observe the actual process and collect representative hard cases; record data quality, volume, latency, cost, integration, and regulatory constraints. Separate functional, non-functional, and quality requirements. Set different tolerances for different errors—for example, a missed fraud signal and an incorrect fraud flag have different costs—and tie each acceptance criterion to an evaluation. A short, time-boxed prototype on real samples tests feasibility without turning the demo into proof of production quality.

**Additional explanation.** Do not assume there is always one dominant constraint: list all hard constraints, eliminate designs that violate any of them, then compare the remaining options against preferences. A budget does not justify violating access requirements; good aggregate accuracy can hide unacceptable errors in a rare class.

Complete the architecture with four stages: input → processing → output → feedback. Feedback captures corrections and outcomes and feeds them into datasets, prompts, and revisions. **Clarification:** a feedback loop does not imply automatic model learning or safe autonomous updates; changes still need selection and validation.

**Sources:** V1 [12:41](https://www.youtube.com/watch?v=YjjeATv2Edc&t=761), [20:54](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1254), [108:44](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6524), [148:20](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8900); T2 L1 and L16 (editorial lesson segments; no timecodes). D1 and D6.

**Foundations refresher:** [Workflows and agents: how much autonomy is useful?](../Foundations/Study%20guide/05-workflows-agents.md).

**Illustrated study card — Define value and hard constraints first.**

![Professional card 14: Define value and hard constraints first](../study-diagrams/full-course/images/14-professional-requirements-and-value.png)
## 2 Augmented LLMs workflows and agents

An **augmented LLM** is a model with retrieval, tools, or memory. A **workflow** defines execution paths in code; an **agent** lets the model dynamically choose its process and tools based on intermediate results. These patterns compose: a workflow can contain a bounded agentic step.

**Architectural decision.** Use a workflow when steps and checks are known. An augmented LLM may suffice for a response grounded in context or a lookup. An agent is justified when the useful sequence cannot be predetermined and requires adaptation, such as an investigation that changes direction as evidence emerges. This distinction matches [Building effective agents](https://www.anthropic.com/research/building-effective-agents), although that 2024 article is not an up-to-date product availability matrix.

Decomposition makes subtasks independently verifiable through clear contracts. For a commercial proposal: extract requirements → build a compliance matrix → draft the response, with checks between stages. Each transformation does not need its own agent.

**Trade-offs and failure modes.** More stages mean more calls and opportunities for error propagation; a faulty extraction can contaminate the entire chain. An agent adds variability in execution paths, call counts, and duration. **Additional explanation:** define turn and cost budgets, timeouts, stopping conditions, and fallbacks; check intermediate results before proceeding.

**Important clarification.** At 14:23–15:04, the course brings fixed workflows, reproducibility, and determinism close together. A more predictable code path does not guarantee identical LLM output. An agent can also produce auditable traces. For an audit, record inputs, outputs, prompt and model versions, tool calls, and results; distinguish reconstructing an execution from replaying it exactly. These audit details are additional design guidance.

**Connections:** Foundations API lessons 076–082 on agents and workflows. **Sources:** V1 [09:22](https://www.youtube.com/watch?v=YjjeATv2Edc&t=562), [12:06](https://www.youtube.com/watch?v=YjjeATv2Edc&t=726), [14:23](https://www.youtube.com/watch?v=YjjeATv2Edc&t=863); T2 L2 (no timecodes). D1.

**Foundations refresher:** [Workflows and agents: how much autonomy is useful?](../Foundations/Study%20guide/05-workflows-agents.md).

**Illustrated study card — Bound workflow and agent autonomy.**

![Professional card 15: Bound workflow and agent autonomy](../study-diagrams/full-course/images/15-professional-workflow-agent-choice.png)
## 3 When to split work across agents

**Mechanism.** A subagent works with its own context window, assignment, and tools, then returns a result to the coordinator. Isolation reduces interference between investigations; parallel execution explores independent directions. The benefit must outweigh delegation and synthesis costs.

Split work when sufficiently valuable, independent subproblems exist. Avoid splitting when each step depends closely on the previous one or needs almost all the shared context: you would duplicate context and reconstruct dependencies during merging. Reviewing contracts with shared definitions requires more care than researching independent markets.

**Additional explanation.** Each delegation should specify scope, required evidence, return format, and budget. Check coverage, duplication, and conflicts during synthesis. Context isolation separates what models see; it becomes a security boundary only when the runtime also separates credentials, network access, and permissions.

**Additional explanation.** Long-running orchestration needs durable progress state, checkpoints, and trace links across coordinator and worker calls. Otherwise a retry can repeat completed work and synthesis can hide missing or conflicting coverage. On a new deployment, route new runs gradually and let old-version runs finish, or make persisted state explicitly compatible before resuming them. These recovery and rollout details are design implications, not claims that context separation alone provides fault tolerance.

**Quantitative clarification.** The approximately 15× token figure compares Anthropic’s observed multi-agent research system with ordinary chats, not with every equivalent single agent. It describes that system and workload, not a universal capacity-planning constant. [Original Anthropic report](https://www.anthropic.com/research/multi-agent-research-system).

**Connections:** depends on decomposition and context management; requires evaluations of the overall outcome. **Sources:** V1 [18:28](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1108), [19:24](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1164), [21:43](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1303); T2 L3 (no timecodes). D1.

**Foundations refresher:** [API, context, and structured output](../Foundations/Study%20guide/01-api-context-output.md) · [Workflows and agents: how much autonomy is useful?](../Foundations/Study%20guide/05-workflows-agents.md).

**Illustrated study card — Split multi-agent work only when it pays.**

![Professional card 16: Split multi-agent work only when it pays](../study-diagrams/full-course/images/16-professional-multiagent-decomposition.png)
## 4 Model selection prompting and output format

Model selection balances capability, latency, and cost on your workload. Start with an inexpensive model and move up until it meets requirements, or establish a reference with a capable model and optimise downward. Let the evaluation set decide. A router makes sense when distinct request classes genuinely need different models; it is unnecessary when one inexpensive model meets all requirements.

The course recommends stable system-prompt templates, few-shot examples that demonstrate behaviour and format, and additional reasoning when the benefit justifies the latency. Give shared prompt templates an owner and version, and test changes with the evaluation suite. **Clarification:** support and semantics for `temperature`, `effort`, and thinking depend on the model. Do not assume lower `temperature` makes results correct or perfectly repeatable, or that tuning always beats changing models. This guide does not invent model names or defaults absent from the source.

**Effort and escalation.** Where the model supports adaptive thinking, evaluate lower `effort` before switching models if quality has margin. If outputs have a reliable validator, a low-effort first pass can escalate rejected cases to higher effort, a stronger model, or a person. This is worthwhile only when the validator catches consequential failures and the total cost per accepted task—including retries, false accepts, and review—beats a single stronger call. Bound retries and measure tail latency. The transcript’s reported ~40% saving is workload-specific, not a portable expectation.

**Model collaboration.** A smaller model can run the routine loop and consult a stronger “advisor” for hard decisions; alternatively, a stronger orchestrator can plan and synthesise work performed by cheaper independent workers. Both add a coordination step. Keep the pair only if end-to-end evaluations show better quality or cost per successful task within latency limits, and check that the smaller model escalates when it should.

**Version and effort clarification.** A model ID identifies a pinned model version, but it does not promise bit-for-bit invariant serving behaviour; model IDs have distinct deprecation schedules. Log the ID and platform, baseline migrations with the same evaluations, and move traffic deliberately before retirement. The exact model roster, context limits, and defaults in a dated transcript are not durable study facts. [Model IDs and versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [Effort](https://platform.claude.com/docs/en/build-with-claude/effort).

**Format clarification.** At 30:08–31:12, few-shot examples are the best of the offered options, but do not guarantee schema compliance. Where supported, `output_config.format` for JSON and `strict: true` for tool inputs enforce structural constraints. Handle refusals, `stop_reason: "max_tokens"`, JSON Schema limitations, and semantic checks: valid JSON does not imply a correct refund. [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs).

**Original example.** An extractor always returns a valid object containing `currency` and `amount`. The schema does not prove that the currency matches the invoice: compare values with evidence and validate business rules before issuing a payment.

**Connections:** Foundations API 013, 016–021, 025–028, and 051. **Sources:** V1 [26:26](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1586), [28:16](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1696), [30:08](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1808); T2 L4–L5 (no timecodes). D2 and D4.

**Foundations refresher:** [API, context, and structured output](../Foundations/Study%20guide/01-api-context-output.md) · [Prompt engineering and evaluation](../Foundations/Study%20guide/02-prompt-evaluation.md) · [Models, caching, thinking, documents, and cloud](../Foundations/Study%20guide/07-performance-cloud.md).

**Illustrated study card — Select models and enforce output contracts.**

![Professional card 17: Select models and enforce output contracts](../study-diagrams/full-course/images/17-professional-model-routing-output-contracts.png)
## 5 Context engineering and progressive disclosure

Context contains instructions, data, history, and tool results. All compete for space and attention; degradation can begin before the context-window limit. Sessions that worsen with length suggest context overload, but do not by themselves prove a model regression.

**Architectural decision.** Load material relevant to the current step. Summarise useful history, remove bulky tool results that are no longer needed, and retrieve details when necessary. A Skill uses progressive disclosure: metadata for selection, instructions on activation, and heavier resources when required. A large Skill library does not necessarily mean all its instructions enter the initial context.

**Trade-offs.** Summarisation and trimming can remove constraints or evidence. Splitting a document can lose global dependencies; irrelevant few-shot examples consume budget and may introduce unwanted behaviour. Increasing the window is appropriate when useful material genuinely needs joint consideration and evaluations support the choice.

**Additional explanation.** Preserve critical state explicitly: approved constraints, decisions, evidence references, and open work. Prevent an inaccurate summary from becoming the sole source of truth. Distinguish data retained by the application from the subset sent to the model.

**Official check:** [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) supports selecting and maintaining context; behaviour depends on model and task rather than a universal token threshold.

**Sources:** V1 [31:15](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1875), [32:06](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1926), [127:55](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7675); T2 L6 (no timecodes). D2 and D3.

**Foundations refresher:** [API, context, and structured output](../Foundations/Study%20guide/01-api-context-output.md) · [Claude Code: context, enforcement, and automation](../Foundations/Study%20guide/08-claude-code.md).

**Illustrated study card — Engineer context and disclose resources progressively.**

![Professional card 18: Engineer context and disclose resources progressively](../study-diagrams/full-course/images/18-professional-context-engineering.png)
## 6 Prompt caching

**Key idea.** Reuse processing of a stable prefix; this is not response caching. Keep variable blocks after reusable content.

**Official check.** The prefix follows `tools` → `system` → `messages`; `cache_control` marks content for reuse. Changing a prefix can invalidate subsequent cached content. Minimum prompt length by model and platform, TTL, and reuse frequency matter. Writes carry a surcharge; reads cost less, with multipliers that can vary by model. Check hits using `cache_creation_input_tokens` and `cache_read_input_tokens`. [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).

**Architectural decision.** Suitable for repeated, stable policies, instructions, or corpora. A timestamp before shared content or frequently changing tool definitions can reduce reuse. Measure hit rate and total cost before claiming savings.

**Clarification.** Caching does not free context-window space or solve context rot or authorisation. It does not keep policies current: when content changes, send the correct version.

**Connections:** Foundations API 055–057. **Sources:** V1 [29:03](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1743), [82:39](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4959); T2 L6 (no timecodes). D2 and D4.

**Foundations refresher:** [Models, caching, thinking, documents, and cloud](../Foundations/Study%20guide/07-performance-cloud.md).

**Illustrated study card — Make prompt caching economical.**

![Professional card 19: Make prompt caching economical](../study-diagrams/full-course/images/19-professional-prompt-caching-economics.png)
## 7 APIs MCP and delegation to other agents

**Architectural decision.** Call a direct API from application code when a step must happen deterministically after validation (for example, submitting an approved payment). A CLI fits an agent runtime that has a shell and an established command-line interface. Use MCP when a model should choose among reusable tools, resources, or prompts exposed to one or more hosts. Use agent-to-agent delegation when another agent owns a whole outcome or long-running task; A2A is an open protocol with Agent Cards and task-level interactions, not an Anthropic-specific API.

A single lookup does not automatically require an MCP server. Several clients reusing integrations can justify it. These choices operate at different levels: an API can implement an MCP tool, and an agent can use MCP internally. MCP exposes capabilities; A2A delegates a task and its progress.

**Mechanism and failure modes.** A large catalogue adds definition tokens and makes similar tools harder to select. Where the Claude API tool-search feature is supported, set `defer_loading: true` on tools that can be discovered on demand and keep the most common tools immediately available. Deferred tools are still included in the request’s `tools` array; they are withheld from the model’s active context until search returns them. Evaluate discovery misses and cache effects. Deferring a definition does not revoke the capability or protect its backend.

**Official protocol check.** MCP transport and session assumptions depend on the negotiated protocol version and SDK. The `2026-07-28` specification has a stateless protocol core; older versions have different lifecycle assumptions. Pin and test the version used by each client/server pair. [Tool search](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) · [MCP 2026-07-28 transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) · [A2A specification](https://a2a-protocol.org/latest/specification/).

**Additional explanation.** Discovery and authorisation are separate controls: excluding a tool from the prompt does not make its backend inaccessible. Authenticate the principal and authorise the action and resource on every call. Specify tool inputs, outputs, and errors clearly enough for the model to recover appropriately; define timeouts and bounded retries. Adopting MCP alone does not solve access control.

**Connections:** Foundations API 031–039 and 060–070; Introduction to Model Context Protocol course. **Sources:** V1 [35:50](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2150), [38:21](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2301), [39:56](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2396); T2 L7 (no timecodes). D3.

**Foundations refresher:** [Tool use: contract, execution, and errors](../Foundations/Study%20guide/03-tool-use.md) · [MCP: integration, primitives, and responsibilities](../Foundations/Study%20guide/06-mcp.md).

**Illustrated study card — Choose API, MCP, or A2A task delegation.**

![Professional card 20: Choose API, MCP, or A2A task delegation](../study-diagrams/full-course/images/20-professional-api-mcp-a2a-delegation.png)
## 8 Least privilege identity and authorised actions

Read the tool list as a set of powers. If an assistant reads tickets and drafts replies, remove tools for refunds and account deletion. Logging and confirmations do not justify unnecessary privileges. If an action is genuinely required, retain it behind controls proportionate to its risk.

**Mechanism.** Authenticating a service does not authorise every user to see every record. An overprivileged shared account can turn an assistant into an access path to otherwise forbidden data. Requests must respect the requester’s authority; the destination system must reject actions that person cannot perform.

**Additional explanation.** Without native delegation of user identity, a backend can enforce an equivalent policy using restricted service credentials and checks on user, tenant, resource, and action. Do not trust model-invented `user_id` or `tenant_id` values. Enforce access restrictions before transferring data into context.

For remote MCP, the current authorization specification uses OAuth 2.1: validate that the access token targets the MCP server/resource, and do not pass that client token through to a downstream API. Use a separately scoped downstream identity or an explicitly designed delegation flow. Otherwise the server can become a confused deputy. Check the exact spec and SDK version deployed; protocol compatibility does not replace backend authorisation.

For a refund, the LLM’s decision is a proposal. The service verifies amount, currency, authorised account, and approval requirements before executing. **Additional explanation:** retries of side-effecting operations require service-side idempotency; a second call must not create another refund. The course does not develop this reliability detail.

**Trade-offs.** Controls can block legitimate work; distinguish transient errors, authorisation denials, and requests needing human intervention. Do not grant broad privileges merely to eliminate errors.

**Sources:** V1 [36:20](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2180), [37:09](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2229), [41:37](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2497), [133:59](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8039); T2 L8 (no timecodes). D3 and D5. [MCP authorization, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

**Foundations refresher:** [Tool use: contract, execution, and errors](../Foundations/Study%20guide/03-tool-use.md) · [MCP: integration, primitives, and responsibilities](../Foundations/Study%20guide/06-mcp.md).

**Illustrated study card — Enforce identity and least privilege.**

![Professional card 21: Enforce identity and least privilege](../study-diagrams/full-course/images/21-professional-identity-least-privilege.png)
## 9 RAG structured data and full context

RAG retrieves evidence at request time and passes it to the model. Separate ingestion from the query path: generation quality depends both on what was indexed and what was retrieved.

**Chunking.** Respect semantic units such as clauses and sections; separating a rule from its exception produces incomplete answers. Small chunks improve granularity but can lose context, while large chunks add noise. **Additional explanation:** evaluate overlap, parent retrieval, and neighbouring chunks when individual units are not self-contained; no chunk size is universally correct.

**Indexing.** Treat the index as a derived copy that must reflect additions, updates, and deletions. Query and document encoders must use compatible configurations. Changing embeddings without a consistent migration can degrade retrieval while the model remains fluent. **Additional explanation:** version the corpus and configuration, and validate a new index generation before switching traffic.

**Retrieval strategy.** Semantic search suits paraphrases; exact transaction filtering and aggregation belong in the database. Symbols and structure help code search. Lookups favour precision; synthesis requires coverage across evidence. **Clarification:** these are not absolute exclusions: keyword and semantic search can coexist for code and records. Do not replace an exhaustive count with the most similar top-k rows.

**Retrieval pipeline.** Attach metadata such as tenant, product, jurisdiction, and effective date; apply authorisation and relevant metadata filters before ranking. Use BM25 for exact identifiers, embeddings for paraphrase, and hybrid retrieval where both matter. Re-rank a sufficiently broad candidate set when ordering is the problem; a reranker cannot recover evidence missing from that set. Use SQL or another deterministic query for exact counts and aggregates. Bounded agentic search can help when each finding determines the next query, at the cost of more calls and latency.

**Contextual Retrieval.** Adds brief document context to each chunk before semantic and lexical indexing. In Anthropic’s study, top-20 retrieval failure fell from 5.7% to 3.7% with Contextual Embeddings (35% relative reduction), to 2.9% with Contextual BM25 added (49%), and to 1.9% with reranking (67%). This metric is retrieval failure (1 − recall@20) on the study’s benchmark configurations, not answer accuracy; it does not guarantee improvement on a different corpus. Context generation adds ingestion cost and needs versioning. [Original study](https://www.anthropic.com/research/contextual-retrieval).

**Alternative.** For a small, stable, authorised corpus, compare RAG with full-context prompting and caching. Do not use the transcript’s “200,000 tokens / 500 pages” as a universal crossover: measure accuracy, latency, and total cost on representative queries, leaving room for conversation and output. Added chunk context does not independently fix stale versions or incorrect permissions.

**Connections:** Foundations API 044–050. **Sources:** V1 [46:26](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2786), [48:23](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2903), [49:32](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2972), [52:16](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3136), [53:28](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3208); T2 L9 (no timecodes). D3.

**Foundations refresher:** [RAG, hybrid search, and context quality](../Foundations/Study%20guide/04-rag-search.md).

**Illustrated study card — Design retrieval around data and evidence.**

![Professional card 22: Design retrieval around data and evidence](../study-diagrams/full-course/images/22-professional-rag-data-and-evidence.png)
## 10 Evals as release criteria

**Key idea.** Define correctness before optimising. A golden set contains realistic inputs and expected answers or explicit criteria, including incidents, edge cases, adversarial inputs, and cases requiring abstention. The course suggests starting with a small set of real cases; that number does not establish production coverage.

Measure accuracy, latency, cost, safety, and security separately. An accurate answer that exposes prohibited data fails. Use code-based grading for checkable properties, model-based grading for semantic or subjective quality, and human review to calibrate judgments.

**Mechanism.** A SQL evaluator can execute queries against a test database and compare expected results. **Additional explanation:** isolate execution and permissions; explicitly decide whether order, duplicates, and nulls matter. A deterministic validator is repeatable but may test the wrong property. Where possible, insert mandatory disclaimers through a controlled template and test their presence after generation as well.

**Trade-offs.** An LLM judge can be inconsistent; a rubric must translate “good answer” into observable criteria. **Additional explanation:** keep a separate final evaluation set, avoid optimising only for known cases, compare judges with human ratings, and segment results by task and risk. Test both required activations and prohibited activations.

For agents, grade both the user-visible outcome and the trajectory/tool calls: a correct final answer can conceal unnecessary access, unsafe attempts, or a lucky recovery. Keep a capability suite for improvements and a regression suite for behaviour that must remain reliable. For stochastic tasks, `pass@k` asks whether at least one of k trials succeeds; `pass^k` asks whether all k succeed. Use the latter when repeated reliability matters. It estimates the joint success of the chosen workload and trials; independence and representative sampling matter before interpreting it as production reliability. For example, independent 75% per-run success yields only about 42% success across three consecutive runs.

**Architectural decision.** Prompts, models, and context affect behaviour: a candidate configuration must pass predefined thresholds and regression checks before release. **Clarification:** the gate reduces measured risk; it does not prove the absence of errors on unseen inputs. A specific 20–50-case starter set from a course is not a universal minimum; size and composition must cover the task’s risk, variance, and slices.

**Connections:** Foundations API 016–022. **Sources:** V1 [68:12](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4092), [68:56](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4136), [69:52](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4192), [70:45](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4245), [73:26](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4406); T2 L11 (no timecodes). D4 and D5. [Anthropic agent-eval metrics](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).

**Foundations refresher:** [Prompt engineering and evaluation](../Foundations/Study%20guide/02-prompt-evaluation.md).

**Illustrated study card — Turn evaluations into release gates.**

![Professional card 23: Turn evaluations into release gates](../study-diagrams/full-course/images/23-professional-evals-release-gates.png)
## 11 Observability and diagnosis

HTTP 200 can contain a false answer. Infrastructure health does not measure AI quality. Use end-to-end traces with stage timing, retrieval and tool metrics, rubric-based output sampling, and usage measurement.

Watch distributions and segments: a stable average can hide a degraded class; p95 exposes the latency tail users experience. **Clarification:** p95 is the value at or below which 95% of observations fall, not the latency of every slow user. Aggregate drift matters, but a single serious security incident still warrants an alert.

**Additional explanation.** Correlate model, retrieval, and tool spans under one trace ID; record configuration versions, relevant evidence/freshness, token/cache usage, latency, `stop_reason`, and tool outcomes. Distinguish model correctness, citations, refusal, and tool success/denial/timeout. OpenTelemetry can carry telemetry across a multi-step run, but does not require full-prompt logging. Sample outputs for automated and human quality review; minimise or redact personal data.

The course’s diagnostic tree asks: what changed? What does the symptom correlate with? Which layer explains that relationship? Candidates include prompt, context, retrieval, model, and tooling. After a corpus refresh, inspect the index and chunks; when degradation follows session length, inspect context.

**Causal clarification.** Correlation guides investigation rather than proving causation. Missing evaluations are a detection and prevention gap, not the technical cause of degradation. Reproduce the case and isolate prompts, models, data, and tools to find that cause.

**Sources:** V1 [58:19](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3499), [59:44](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3584), [61:07](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3667), [80:02](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4802), [136:46](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8206); T2 L10 and L12 (no timecodes). D3 and D4.

**Foundations refresher:** [Prompt engineering and evaluation](../Foundations/Study%20guide/02-prompt-evaluation.md) · [RAG, hybrid search, and context quality](../Foundations/Study%20guide/04-rag-search.md).

**Illustrated study card — Trace quality and diagnose failures.**

![Professional card 24: Trace quality and diagnose failures](../study-diagrams/full-course/images/24-professional-observability-diagnosis.png)
## 12 Optimisation and experimental comparison

Establish a baseline and objectives, then change one component to understand its effect. The course calls comparing old and new configurations on the same golden set “A/B testing.” **Methodological clarification:** that is a controlled offline comparison; an online A/B test assigns comparable traffic to variants and measures real outcomes. These checks answer different questions and may both be necessary.

**Additional explanation.** Changing one variable at a time aids diagnosis but is not the only valid design: factorial experiments can investigate interactions. For routine optimisation, retain comparable configurations and results; assess improvement uncertainty and behaviour by segment.

For an online A/B test, assign a stable unit such as a user or case so the same case does not cross variants. Set one primary outcome and guardrails for latency, cost, and safety before launch; choose a sample and duration that can resolve the expected difference. A shadow run exercises the candidate on live inputs without showing its output. Ramp traffic gradually and roll back when a guardrail fails. Shadow comparison does not establish user impact or replace a powered live test.

**Caching, routing, batching.** Caching reuses a prefix; routing changes the path and often the model; batching moves requests off the synchronous path. **Correction to 83:22–85:12:** these are not three output-neutral changes. Routing requires quality evaluations; the other changes also need operational checks. Total savings and quality cannot be inferred from token prices alone.

**API check.** Message Batches processes independent requests asynchronously, with a documented 50% discount relative to standard prices. Results may arrive out of order: use `custom_id` and handle per-request errors and expiry. Check retention and HIPAA compatibility: this API is not ZDR eligible and is not covered by the BAA described in the consulted documentation. [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing).

Streaming reduces the wait for initial tokens, not necessarily completion time. **Additional explanation:** do not expose unverified text if final validation is a safety requirement; consider buffering, status streaming, or incremental validation. Reducing `max_tokens` can reduce output but can also truncate it; it is not neutral.

**Rate limits and cost attribution.** Model-class limits include requests, input tokens, and output tokens over time. Queue or smooth bursts. On a 429, honour `retry-after` when present and use bounded backoff; inspect the error body/code because a spend cap or other enforcement limit may also return 429 and may not be retryable. Blind retries amplify load and cannot clear a spend cap. Where supported, workspaces, usage/cost analytics, and separate keys/limits help attribute spend by team or environment. [Rate limits](https://platform.claude.com/docs/en/api/rate-limits) · [API errors](https://platform.claude.com/docs/en/api/errors) · [Workspaces](https://platform.claude.com/docs/en/manage-claude/workspaces).

**Sources:** V1 [61:36](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3696), [76:37](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4597), [77:31](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4651), [82:27](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4947); T2 L10, L12, and L13 (no timecodes). D4.

**Foundations refresher:** [Prompt engineering and evaluation](../Foundations/Study%20guide/02-prompt-evaluation.md) · [Models, caching, thinking, documents, and cloud](../Foundations/Study%20guide/07-performance-cloud.md).

**Illustrated study card — Prove optimization before rollout.**

![Professional card 25: Prove optimization before rollout](../study-diagrams/full-course/images/25-professional-optimization-experiments.png)
## 13 Safety prompt injection and human review

The course distinguishes hallucination, prompt injection, tool misuse, context poisoning, and drift. Mitigations operate at input, action, and output layers: request screening; least-privilege tools with execution controls; and answer validation before use.

**Mechanism.** Indirect prompt injection places instructions in external content the agent must read: emails, pages, or tool results. If the model assigns them authority, they can influence legitimate actions. Separating data from instructions helps but does not make successful attacks impossible. The decisive control limits what such a success can cause.

**Architectural decision.** Enforce checkable invariants outside the model: limits, accessible resources, authorisation, and approvals. Allow abstention and require evidence to reduce hallucinations. Calibrate confidence thresholds on labelled cases, route uncertain cases to review, and sample high-confidence cases to estimate residual error. Allocate review by impact and reversibility; keep a qualified human as final decision-maker for high-stakes adverse outcomes or irreversible actions.

**Clarification.** “Must → code” assigns control ownership; it does not promise that arbitrary code guarantees arbitrary properties. An `address`-field filter does not catch every address in free text; syntactic validation does not establish truth; humans can make mistakes. Where a semantic property cannot be verified with certainty, restrict capabilities and exposed data and design for residual risk.

**Additional explanation.** Approval must bind to the exact action: principal, recipient, currency, and amount. A subsequent change needs revalidation. Self-reported confidence is not a sufficiently calibrated estimate to decide alone when a control can be skipped.

**Sources:** V1 [88:16](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5296), [89:33](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5373), [90:28](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5428), [91:03](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5463), [92:17](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5537); T2 L14 (no timecodes). D5.

**Foundations refresher:** [Tool use: contract, execution, and errors](../Foundations/Study%20guide/03-tool-use.md) · [Claude Code: context, enforcement, and automation](../Foundations/Study%20guide/08-claude-code.md).

**Illustrated study card — Contain injection and review high-impact actions.**

![Professional card 26: Contain injection and review high-impact actions](../study-diagrams/full-course/images/26-professional-safety-human-review.png)
## 14 Compliance and data boundaries

Before choosing products or citing certifications, map data creation, transfer, storage, and access. Include the model, retrieval, external tools, and logs. The course uses GDPR to highlight minimisation, erasure, and processing constraints; HIPAA for PHI and BAAs; and FedRAMP for the service’s authorised boundary.

**Clarifications.** GDPR does not mean “all data must stay in the EU”: specific constraints depend on processing and applicable agreements. FedRAMP is not a property of model weights; verify the authorised service, impact level, and boundary. The course alone cannot establish legal compliance or coverage for a particular deployment.

**Official HIPAA check.** A BAA covers eligible services and configurations, not every organisational feature. The consulted documentation excludes Batch API and treats third-party MCP data flows separately. Signing a BAA does not automatically extend its coverage to integrations. [Commercial customer BAAs](https://privacy.claude.com/en/articles/8114513-business-associate-agreements-baa-for-commercial-customers).

**ZDR correction.** At 101:57, the course describes it in absolute terms. ZDR applies to eligible products and organisations, subject to conditions and exceptions; it does not mean every component retains no data whatsoever. Check model, endpoint, feature, agreements, and application logging. [ZDR scope](https://privacy.claude.com/en/articles/8956058-i-have-a-zero-data-retention-agreement-with-anthropic-what-products-does-it-apply-to).

**Operational addition.** Design retention and deletion for chunks, metadata, and log copies as well as the primary database. Record control and approval evidence while minimising sensitive data. Logging is a detective control and can be necessary; it is insufficient when offered as a substitute for required prevention.

Bias and fairness require disaggregated results for relevant groups; a good average is insufficient. Compare matched cases by relevant slices such as language or region and inspect the error type, not just the mean score. This can reveal a gap; it does not by itself establish the cause. Transparency includes making AI use and service limitations understandable.

**Sources:** V1 [99:35](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5975), [100:13](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6013), [101:57](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6117), [102:35](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6155); T2 L15 (no timecodes). D5.

**Foundations refresher:** [Models, caching, thinking, documents, and cloud](../Foundations/Study%20guide/07-performance-cloud.md).

**Illustrated study card — Trace data boundaries and compliance scope.**

![Professional card 27: Trace data boundaries and compliance scope](../study-diagrams/full-course/images/27-professional-compliance-data-boundaries.png)
## 15 SLAs decisions and handoff

Present a decision with its benefit, cost, and objective. “This model reduces cost and latency, with a measured accuracy loss and fallback for critical cases” enables comparison; “it is technically correct” leaves the trade-off implicit.

An SLA must not promise that the model will never be wrong. The course proposes measured quality, latency targets, and escalation paths. Define availability and its measurement boundary, including provider dependencies; specify a latency percentile and a quality measure such as reviewer acceptance on sampled production cases. **Additional explanation:** distinguish an SLI, an observed measure; an SLO, an operational target; and an SLA, a contractual commitment. Define population, window, exclusions, and remedy. An evaluation-set result is not automatically a promise about future traffic. For transient provider failures, use bounded retries, queues, and a tested fallback where compatible; idempotency is required before retrying side effects.

**Original example.** “We meet the agreed threshold on the labelled reference set; we monitor sampled quality by class and end-to-end p95 latency; high-impact outcomes go to review. If incidents exceed the threshold, we suspend automation.” Project-specific thresholds and windows must be defined rather than inferred from a generic course number.

Record each consequential choice in an ADR: context, decision, alternatives, measured cost/latency/quality/risk trade-offs, and consequences. Tailor communication to the audience—business value and residual risk for executives; data flows and controls for security/legal; interfaces and versions for engineers; alerts and recovery for operators.

Handoff transfers the architecture and rationale, evaluations and thresholds, failure modes, and warning signals. It spans discovery, design, handoff, monitoring, and iteration. A receiving team needs a named owner, current model and prompt versions, tool inventory and permissions, tested runbooks and rollback, an evaluation gate on changes, trained on-call coverage, spending controls, and documentation that matches deployment. Plan model migrations before retirement and re-baseline against the evaluation suite. Stakeholder feedback should become an evaluation case or an explicit change request.

**Sources:** V1 [109:46](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6586), [111:15](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6675), [114:04](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6844), [115:31](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6931); T2 L16–L17 (no timecodes). D6.

**Illustrated study card — Communicate SLAs, risks, and handoff evidence.**

![Professional card 28: Communicate SLAs, risks, and handoff evidence](../study-diagrams/full-course/images/28-professional-slas-handoff.png)
## 16 Claude Code for teams

**Key idea.** Instructions and controls serve different purposes. `CLAUDE.md` communicates project conventions and commands; settings, permissions, and hooks control runtime execution. “Do not touch production” is not a substitute for access control.

**Official check.** Scopes include user, shared project, project local, and managed. Settings have precedence: managed, session configuration through `--settings`, project local, project, then user; some keys have specific rules. Permission lists combine; not every configuration value merges. [Settings](https://code.claude.com/docs/en/settings). Permission rules distinguish `deny`, `ask`, and `allow`; an applicable deny takes precedence over approvals. [Permissions](https://code.claude.com/docs/en/permissions).

**Architectural decision.** Version shared context and settings; keep personal preferences and private references separate. Keep `CLAUDE.md` concise for always-needed conventions, Skills for detailed workflows loaded when relevant, and hooks for deterministic checks. Put organisation-wide policy in managed settings and validate its effective scope; project MCP configuration should expose only approved servers. During incident response, an assistant can read logs and propose fixes while production changes follow the established approval and deployment path.

For repeatable team work, invoke Claude Code in CI/non-interactive workflows or use supported review integration, then retain human ownership of merges and releases. Track usage and cost with the provider’s available analytics. When a setting, hook, or MCP server appears ignored, inspect the effective configuration and loaded state; use `/doctor` for installation/configuration diagnostics. Availability and controls depend on provider, plan, and runtime.

**Clarification.** A command-text deny rule is not a complete boundary against every route to the same effect. **Additional explanation:** combine configuration, sandboxing, absence of write credentials, and database permissions. Verify that the actual tool and runtime load the intended controls: a local rule does not automatically protect other executors.

**Connections:** Foundations Claude Code in Action lessons on CLAUDE.md, Permission Modes, and Hooks. **Sources:** V1 [119:48](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7188), [120:41](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7241), [121:53](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7313), [154:22](https://www.youtube.com/watch?v=YjjeATv2Edc&t=9262); T2 L18 (no timecodes). D7 and D5. [Claude Code troubleshooting](https://code.claude.com/docs/en/troubleshooting).

**Foundations refresher:** [Claude Code: context, enforcement, and automation](../Foundations/Study%20guide/08-claude-code.md).

**Illustrated study card — Configure Claude Code for teams.**

![Professional card 29: Configure Claude Code for teams](../study-diagrams/full-course/images/29-professional-claude-code-teams.png)
