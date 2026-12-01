# Thematic study guide

[← Architect guide](../README.md) · [Professional index](README.md) · [Decision matrix](../DECISIONS.md) · [Sources](../SOURCES.md)

Preparation for Claude Certified Architect – Professional on 6 December 2026. English edition dated 1 December 2026, based on the supplied transcript of Vivek Amilkanthawar’s full course. The reference syllabus is Exam Guide v1.1 effective November 2026; the 7 December revision is excluded from the mapping.

**Attribution.** Unlabelled paragraphs summarise the course. **Clarification** corrects or qualifies a course claim; **Additional explanation** identifies reasoning or design choices added here. V1 references use timestamps from the attachment and links to the video: they were checked against the text, not audiovisual playback. D1–D7 identify official domains, not invented objective numbers.

## 1 Requirements and business value before patterns

**Key idea.** Turn a feature request into a problem with acceptance criteria: inputs, useful outcomes, constraints, and consequences of failure. “We want an agent” assumes a solution; “reduce report preparation time within a budget” allows alternatives to be compared.

The course connects decisions to efficiency, transformation, productivity, cost, and performance SLAs. State the value of a design together with its cost on other dimensions. Greater autonomy can improve coverage of exploratory work while worsening cost, latency, and predictability.

**Additional explanation.** Do not assume there is always one dominant constraint: list all hard constraints, eliminate designs that violate any of them, then compare the remaining options against preferences. A budget does not justify violating access requirements; good aggregate accuracy can hide unacceptable errors in a rare class.

Complete the architecture with four stages: input → processing → output → feedback. Feedback captures corrections and outcomes and feeds them into datasets, prompts, and revisions. **Clarification:** a feedback loop does not imply automatic model learning or safe autonomous updates; changes still need selection and validation.

**Sources:** V1 [12:41](https://www.youtube.com/watch?v=YjjeATv2Edc&t=761), [20:54](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1254), [108:44](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6524), [148:20](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8900). Domains D1 and D6.

**Foundations refresher:** [Workflows and agents: how much autonomy is useful?](../Foundations/Study%20guide/05-workflows-agents.md).

## 2 Augmented LLMs workflows and agents

An **augmented LLM** is a model with retrieval, tools, or memory. A **workflow** defines execution paths in code; an **agent** lets the model dynamically choose its process and tools based on intermediate results. These patterns compose: a workflow can contain a bounded agentic step.

**Architectural decision.** Use a workflow when steps and checks are known. An augmented LLM may suffice for a response grounded in context or a lookup. An agent is justified when the useful sequence cannot be predetermined and requires adaptation, such as an investigation that changes direction as evidence emerges. This distinction matches [Building effective agents](https://www.anthropic.com/research/building-effective-agents), although that 2024 article is not an up-to-date product availability matrix.

Decomposition makes subtasks independently verifiable through clear contracts. For a commercial proposal: extract requirements → build a compliance matrix → draft the response, with checks between stages. Each transformation does not need its own agent.

**Trade-offs and failure modes.** More stages mean more calls and opportunities for error propagation; a faulty extraction can contaminate the entire chain. An agent adds variability in execution paths, call counts, and duration. **Additional explanation:** define turn and cost budgets, timeouts, stopping conditions, and fallbacks; check intermediate results before proceeding.

**Important clarification.** At 14:23–15:04, the course brings fixed workflows, reproducibility, and determinism close together. A more predictable code path does not guarantee identical LLM output. An agent can also produce auditable traces. For an audit, record inputs, outputs, prompt and model versions, tool calls, and results; distinguish reconstructing an execution from replaying it exactly. These audit details are additional design guidance.

**Connections:** Foundations API lessons 076–082 on agents and workflows. **Sources:** V1 [09:22](https://www.youtube.com/watch?v=YjjeATv2Edc&t=562), [12:06](https://www.youtube.com/watch?v=YjjeATv2Edc&t=726), [14:23](https://www.youtube.com/watch?v=YjjeATv2Edc&t=863). D1.

**Foundations refresher:** [Workflows and agents: how much autonomy is useful?](../Foundations/Study%20guide/05-workflows-agents.md).

## 3 When to split work across agents

**Mechanism.** A subagent works with its own context window, assignment, and tools, then returns a result to the coordinator. Isolation reduces interference between investigations; parallel execution explores independent directions. The benefit must outweigh delegation and synthesis costs.

Split work when sufficiently valuable, independent subproblems exist. Avoid splitting when each step depends closely on the previous one or needs almost all the shared context: you would duplicate context and reconstruct dependencies during merging. Reviewing contracts with shared definitions requires more care than researching independent markets.

**Additional explanation.** Each delegation should specify scope, required evidence, return format, and budget. Check coverage, duplication, and conflicts during synthesis. Context isolation separates what models see; it becomes a security boundary only when the runtime also separates credentials, network access, and permissions.

**Quantitative clarification.** The approximately 15× token figure compares Anthropic’s observed multi-agent research system with ordinary chats, not with every equivalent single agent. It describes that system and workload, not a universal capacity-planning constant. [Original Anthropic report](https://www.anthropic.com/research/multi-agent-research-system).

**Connections:** depends on decomposition and context management; requires evaluations of the overall outcome. **Sources:** V1 [18:28](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1108), [19:24](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1164), [21:43](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1303). D1.

**Foundations refresher:** [API, context, and structured output](../Foundations/Study%20guide/01-api-context-output.md) · [Workflows and agents: how much autonomy is useful?](../Foundations/Study%20guide/05-workflows-agents.md).

## 4 Model selection prompting and output format

Model selection balances capability, latency, and cost on your workload. Start with an inexpensive model and move up until it meets requirements, or establish a reference with a capable model and optimise downward. Let the evaluation set decide. A router makes sense when distinct request classes genuinely need different models; it is unnecessary when one inexpensive model meets all requirements.

The course recommends stable system-prompt templates, few-shot examples that demonstrate behaviour and format, and additional reasoning when the benefit justifies the latency. **Clarification:** support and semantics for `temperature`, `effort`, and thinking depend on the model. Do not assume lower `temperature` makes results correct or perfectly repeatable, or that tuning always beats changing models. This guide does not invent model names or defaults absent from the source.

**Format clarification.** At 30:08–31:12, few-shot examples are the best of the offered options, but do not guarantee schema compliance. Where supported, `output_config.format` for JSON and `strict: true` for tool inputs enforce structural constraints. Handle refusals, `stop_reason: "max_tokens"`, JSON Schema limitations, and semantic checks: valid JSON does not imply a correct refund. [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs).

**Original example.** An extractor always returns a valid object containing `currency` and `amount`. The schema does not prove that the currency matches the invoice: compare values with evidence and validate business rules before issuing a payment.

**Connections:** Foundations API 013, 016–021, 025–028, and 051. **Sources:** V1 [26:26](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1586), [28:16](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1696), [30:08](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1808). D2 and D4.

**Foundations refresher:** [API, context, and structured output](../Foundations/Study%20guide/01-api-context-output.md) · [Prompt engineering and evaluation](../Foundations/Study%20guide/02-prompt-evaluation.md) · [Models, caching, thinking, documents, and cloud](../Foundations/Study%20guide/07-performance-cloud.md).

## 5 Context engineering and progressive disclosure

Context contains instructions, data, history, and tool results. All compete for space and attention; degradation can begin before the context-window limit. Sessions that worsen with length suggest context overload, but do not by themselves prove a model regression.

**Architectural decision.** Load material relevant to the current step. Summarise useful history, remove bulky tool results that are no longer needed, and retrieve details when necessary. A Skill uses progressive disclosure: metadata for selection, instructions on activation, and heavier resources when required. A large Skill library does not necessarily mean all its instructions enter the initial context.

**Trade-offs.** Summarisation and trimming can remove constraints or evidence. Splitting a document can lose global dependencies; irrelevant few-shot examples consume budget and may introduce unwanted behaviour. Increasing the window is appropriate when useful material genuinely needs joint consideration and evaluations support the choice.

**Additional explanation.** Preserve critical state explicitly: approved constraints, decisions, evidence references, and open work. Prevent an inaccurate summary from becoming the sole source of truth. Distinguish data retained by the application from the subset sent to the model.

**Official check:** [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) supports selecting and maintaining context; behaviour depends on model and task rather than a universal token threshold.

**Sources:** V1 [31:15](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1875), [32:06](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1926), [127:55](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7675). D2 and D3.

**Foundations refresher:** [API, context, and structured output](../Foundations/Study%20guide/01-api-context-output.md) · [Claude Code: context, enforcement, and automation](../Foundations/Study%20guide/08-claude-code.md).

## 6 Prompt caching

**Key idea.** Reuse processing of a stable prefix; this is not response caching. Keep variable blocks after reusable content.

**Official check.** The prefix follows `tools` → `system` → `messages`; `cache_control` marks content for reuse. Changing a prefix can invalidate subsequent cached content. Minimum prompt length by model and platform, TTL, and reuse frequency matter. Writes carry a surcharge; reads cost less, with multipliers that can vary by model. Check hits using `cache_creation_input_tokens` and `cache_read_input_tokens`. [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).

**Architectural decision.** Suitable for repeated, stable policies, instructions, or corpora. A timestamp before shared content or frequently changing tool definitions can reduce reuse. Measure hit rate and total cost before claiming savings.

**Clarification.** Caching does not free context-window space or solve context rot or authorisation. It does not keep policies current: when content changes, send the correct version.

**Connections:** Foundations API 055–057. **Sources:** V1 [29:03](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1743), [82:39](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4959). D2 and D4.

**Foundations refresher:** [Models, caching, thinking, documents, and cloud](../Foundations/Study%20guide/07-performance-cloud.md).

## 7 APIs MCP and delegation to other agents

**Architectural decision.** Direct API/CLI calls suit specific integrations already known to your code. MCP standardises exposure and discovery of tools and data between applications and servers. Agent-to-agent delegation assigns a task to an executor with its own context and behaviour, rather than invoking only a function.

A single lookup does not automatically require an MCP server. Several clients reusing many integrations can justify that cost. Another agent is justified by a sufficiently autonomous specialist task. **Clarification:** these are not mutually exclusive alternatives at the same layer: an API can implement an MCP tool, and a subagent can use MCP. The course does not specify a particular agent-to-agent protocol here.

**Mechanism and failure modes.** Every definition sent to the model consumes context and expands the choices it can get wrong. Progressive discovery reduces the active catalogue, but useful tools must remain discoverable.

**Additional explanation.** Discovery and authorisation are separate controls: excluding a tool from the prompt does not make its backend inaccessible. Authenticate the principal and authorise the action and resource on every call. Specify tool inputs, outputs, and errors clearly enough for the model to recover appropriately; define timeouts and bounded retries. Adopting MCP alone does not solve access control.

**Connections:** Foundations API 031–039 and 060–070; Introduction to Model Context Protocol course. **Sources:** V1 [35:50](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2150), [38:21](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2301), [39:56](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2396). D3.

**Foundations refresher:** [Tool use: contract, execution, and errors](../Foundations/Study%20guide/03-tool-use.md) · [MCP: integration, primitives, and responsibilities](../Foundations/Study%20guide/06-mcp.md).

## 8 Least privilege identity and authorised actions

Read the tool list as a set of powers. If an assistant reads tickets and drafts replies, remove tools for refunds and account deletion. Logging and confirmations do not justify unnecessary privileges. If an action is genuinely required, retain it behind controls proportionate to its risk.

**Mechanism.** Authenticating a service does not authorise every user to see every record. An overprivileged shared account can turn an assistant into an access path to otherwise forbidden data. Requests must respect the requester’s authority; the destination system must reject actions that person cannot perform.

**Additional explanation.** Without native delegation of user identity, a backend can enforce an equivalent policy using restricted service credentials and checks on user, tenant, resource, and action. Do not trust model-invented `user_id` or `tenant_id` values. Enforce access restrictions before transferring data into context.

For a refund, the LLM’s decision is a proposal. The service verifies amount, currency, authorised account, and approval requirements before executing. **Additional explanation:** retries of side-effecting operations require service-side idempotency; a second call must not create another refund. The course does not develop this reliability detail.

**Trade-offs.** Controls can block legitimate work; distinguish transient errors, authorisation denials, and requests needing human intervention. Do not grant broad privileges merely to eliminate errors.

**Sources:** V1 [36:20](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2180), [37:09](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2229), [41:37](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2497), [133:59](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8039). D3 and D5.

**Foundations refresher:** [Tool use: contract, execution, and errors](../Foundations/Study%20guide/03-tool-use.md) · [MCP: integration, primitives, and responsibilities](../Foundations/Study%20guide/06-mcp.md).

## 9 RAG structured data and full context

RAG retrieves evidence at request time and passes it to the model. Separate ingestion from the query path: generation quality depends both on what was indexed and what was retrieved.

**Chunking.** Respect semantic units such as clauses and sections; separating a rule from its exception produces incomplete answers. Small chunks improve granularity but can lose context, while large chunks add noise. **Additional explanation:** evaluate overlap, parent retrieval, and neighbouring chunks when individual units are not self-contained; no chunk size is universally correct.

**Indexing.** Treat the index as a derived copy that must reflect additions, updates, and deletions. Query and document encoders must use compatible configurations. Changing embeddings without a consistent migration can degrade retrieval while the model remains fluent. **Additional explanation:** version the corpus and configuration, and validate a new index generation before switching traffic.

**Retrieval strategy.** Semantic search suits paraphrases; exact transaction filtering and aggregation belong in the database. Symbols and structure help code search. Lookups favour precision; synthesis requires coverage across evidence. **Clarification:** these are not absolute exclusions: keyword and semantic search can coexist for code and records. Do not replace an exhaustive count with the most similar top-k rows.

**Contextual Retrieval.** Adds brief context to each chunk before semantic and lexical indexing. Anthropic’s study reports a 49% relative reduction in top-20 retrieval failure rate, from 5.7% to 2.9%, combining Contextual Embeddings and Contextual BM25. This is not a 49-percentage-point improvement in answer accuracy or a guarantee for your corpus. [Original study](https://www.anthropic.com/research/contextual-retrieval).

**Alternative.** For a small, stable, authorised corpus, compare RAG with full-context prompting and caching. Fitting the window is necessary but insufficient: measure accuracy, latency, and cost, leaving room for conversation and output. A page count is not an API limit. Added chunk context does not independently fix stale versions or incorrect permissions.

**Connections:** Foundations API 044–050. **Sources:** V1 [46:26](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2786), [48:23](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2903), [49:32](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2972), [52:16](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3136), [53:28](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3208). D3.

**Foundations refresher:** [RAG, hybrid search, and context quality](../Foundations/Study%20guide/04-rag-search.md).

## 10 Evals as release criteria

**Key idea.** Define correctness before optimising. A golden set contains realistic inputs and expected answers or explicit criteria, including incidents, edge cases, adversarial inputs, and cases requiring abstention. The course suggests starting with a small set of real cases; that number does not establish production coverage.

Measure accuracy, latency, cost, safety, and security separately. An accurate answer that exposes prohibited data fails. Use code-based grading for checkable properties, model-based grading for semantic or subjective quality, and human review to calibrate judgments.

**Mechanism.** A SQL evaluator can execute queries against a test database and compare expected results. **Additional explanation:** isolate execution and permissions; explicitly decide whether order, duplicates, and nulls matter. A deterministic validator is repeatable but may test the wrong property. Where possible, insert mandatory disclaimers through a controlled template and test their presence after generation as well.

**Trade-offs.** An LLM judge can be inconsistent; a rubric must translate “good answer” into observable criteria. **Additional explanation:** keep a separate final evaluation set, avoid optimising only for known cases, compare judges with human ratings, and segment results by task and risk. Test both required activations and prohibited activations.

**Architectural decision.** Prompts, models, and context affect behaviour: a candidate configuration must pass predefined thresholds and regression checks before release. **Clarification:** the gate reduces measured risk; it does not prove the absence of errors on unseen inputs.

**Connections:** Foundations API 016–022. **Sources:** V1 [68:12](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4092), [68:56](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4136), [69:52](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4192), [70:45](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4245), [73:26](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4406). D4 and D5.

**Foundations refresher:** [Prompt engineering and evaluation](../Foundations/Study%20guide/02-prompt-evaluation.md).

## 11 Observability and diagnosis

HTTP 200 can contain a false answer. Infrastructure health does not measure AI quality. Use end-to-end traces with stage timing, retrieval and tool metrics, rubric-based output sampling, and usage measurement.

Watch distributions and segments: a stable average can hide a degraded class; p95 exposes the latency tail users experience. **Clarification:** p95 is the value at or below which 95% of observations fall, not the latency of every slow user. Aggregate drift matters, but a single serious security incident still warrants an alert.

**Additional explanation.** Associate each trace with the configuration and versions needed for comparison while protecting logged data. For retrieval, measure relevant evidence and freshness; for the model, distinguish correctness, citations, and refusal; for tools, record success, denial, and timeout. One quality score hides the cause.

The course’s diagnostic tree asks: what changed? What does the symptom correlate with? Which layer explains that relationship? Candidates include prompt, context, retrieval, model, and tooling. After a corpus refresh, inspect the index and chunks; when degradation follows session length, inspect context.

**Causal clarification.** Correlation guides investigation rather than proving causation. Missing evaluations are a detection and prevention gap, not the technical cause of degradation. Reproduce the case and isolate prompts, models, data, and tools to find that cause.

**Sources:** V1 [58:19](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3499), [59:44](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3584), [61:07](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3667), [80:02](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4802), [136:46](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8206). D3 and D4.

**Foundations refresher:** [Prompt engineering and evaluation](../Foundations/Study%20guide/02-prompt-evaluation.md) · [RAG, hybrid search, and context quality](../Foundations/Study%20guide/04-rag-search.md).

## 12 Optimisation and experimental comparison

Establish a baseline and objectives, then change one component to understand its effect. The course calls comparing old and new configurations on the same golden set “A/B testing.” **Methodological clarification:** that is a controlled offline comparison; an online A/B test assigns comparable traffic to variants and measures real outcomes. These checks answer different questions and may both be necessary.

**Additional explanation.** Changing one variable at a time aids diagnosis but is not the only valid design: factorial experiments can investigate interactions. For routine optimisation, retain comparable configurations and results; assess improvement uncertainty and behaviour by segment.

**Caching, routing, batching.** Caching reuses a prefix; routing changes the path and often the model; batching moves requests off the synchronous path. **Correction to 83:22–85:12:** these are not three output-neutral changes. Routing requires quality evaluations; the other changes also need operational checks. Total savings and quality cannot be inferred from token prices alone.

**API check.** Message Batches processes independent requests asynchronously, with a documented 50% discount relative to standard prices. Results may arrive out of order: use `custom_id` and handle per-request errors and expiry. Check retention and HIPAA compatibility: this API is not ZDR eligible and is not covered by the BAA described in the consulted documentation. [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing).

Streaming reduces the wait for initial tokens, not necessarily completion time. **Additional explanation:** do not expose unverified text if final validation is a safety requirement; consider buffering, status streaming, or incremental validation. Reducing `max_tokens` can reduce output but can also truncate it; it is not neutral.

**Sources:** V1 [61:36](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3696), [76:37](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4597), [77:31](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4651), [82:27](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4947). D4.

**Foundations refresher:** [Prompt engineering and evaluation](../Foundations/Study%20guide/02-prompt-evaluation.md) · [Models, caching, thinking, documents, and cloud](../Foundations/Study%20guide/07-performance-cloud.md).

## 13 Safety prompt injection and human review

The course distinguishes hallucination, prompt injection, tool misuse, context poisoning, and drift. Mitigations operate at input, action, and output layers: request screening; least-privilege tools with execution controls; and answer validation before use.

**Mechanism.** Indirect prompt injection places instructions in external content the agent must read: emails, pages, or tool results. If the model assigns them authority, they can influence legitimate actions. Separating data from instructions helps but does not make successful attacks impossible. The decisive control limits what such a success can cause.

**Architectural decision.** Enforce checkable invariants outside the model: limits, accessible resources, authorisation, and approvals. Allow abstention and require evidence to reduce hallucinations. Allocate human review by impact and reversibility: an internal draft may proceed automatically, while a high-risk financial action may need approval before execution.

**Clarification.** “Must → code” assigns control ownership; it does not promise that arbitrary code guarantees arbitrary properties. An `address`-field filter does not catch every address in free text; syntactic validation does not establish truth; humans can make mistakes. Where a semantic property cannot be verified with certainty, restrict capabilities and exposed data and design for residual risk.

**Additional explanation.** Approval must bind to the exact action: principal, recipient, currency, and amount. A subsequent change needs revalidation. Self-reported confidence is not a sufficiently calibrated estimate to decide alone when a control can be skipped.

**Sources:** V1 [88:16](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5296), [89:33](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5373), [90:28](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5428), [91:03](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5463), [92:17](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5537). D5.

**Foundations refresher:** [Tool use: contract, execution, and errors](../Foundations/Study%20guide/03-tool-use.md) · [Claude Code: context, enforcement, and automation](../Foundations/Study%20guide/08-claude-code.md).

## 14 Compliance and data boundaries

Before choosing products or citing certifications, map data creation, transfer, storage, and access. Include the model, retrieval, external tools, and logs. The course uses GDPR to highlight minimisation, erasure, and processing constraints; HIPAA for PHI and BAAs; and FedRAMP for the service’s authorised boundary.

**Clarifications.** GDPR does not mean “all data must stay in the EU”: specific constraints depend on processing and applicable agreements. FedRAMP is not a property of model weights; verify the authorised service, impact level, and boundary. The course alone cannot establish legal compliance or coverage for a particular deployment.

**Official HIPAA check.** A BAA covers eligible services and configurations, not every organisational feature. The consulted documentation excludes Batch API and treats third-party MCP data flows separately. Signing a BAA does not automatically extend its coverage to integrations. [Commercial customer BAAs](https://privacy.claude.com/en/articles/8114513-business-associate-agreements-baa-for-commercial-customers).

**ZDR correction.** At 101:57, the course describes it in absolute terms. ZDR applies to eligible products and organisations, subject to conditions and exceptions; it does not mean every component retains no data whatsoever. Check model, endpoint, feature, agreements, and application logging. [ZDR scope](https://privacy.claude.com/en/articles/8956058-i-have-a-zero-data-retention-agreement-with-anthropic-what-products-does-it-apply-to).

**Operational addition.** Design retention and deletion for chunks, metadata, and log copies as well as the primary database. Record control and approval evidence while minimising sensitive data. Logging is a detective control and can be necessary; it is insufficient when offered as a substitute for required prevention.

Bias and fairness require disaggregated results for relevant groups; a good average is insufficient. Transparency includes making AI use and service limitations understandable.

**Sources:** V1 [99:35](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5975), [100:13](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6013), [101:57](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6117), [102:35](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6155). D5.

**Foundations refresher:** [Models, caching, thinking, documents, and cloud](../Foundations/Study%20guide/07-performance-cloud.md).

## 15 SLAs decisions and handoff

Present a decision with its benefit, cost, and objective. “This model reduces cost and latency, with a measured accuracy loss and fallback for critical cases” enables comparison; “it is technically correct” leaves the trade-off implicit.

An SLA must not promise that the model will never be wrong. The course proposes measured quality, latency targets, and escalation paths. **Additional explanation:** distinguish an SLI, an observed measure; an SLO, an operational target; and an SLA, a contractual commitment. Define population, window, measurement, exclusions, and remedy. An evaluation-set result is not automatically a promise about future traffic.

**Original example.** “We meet the agreed threshold on the labelled reference set; we monitor sampled quality by class and end-to-end p95 latency; high-impact outcomes go to review. If incidents exceed the threshold, we suspend automation.” Project-specific thresholds and windows must be defined rather than inferred from a generic course number.

Handoff transfers architecture and rationale, evaluations and golden sets, failure modes, and warning signals. It spans discovery, design, handoff, monitoring, and iteration. **Additional explanation:** include owners, runbooks, rollback, and conditions for changing configurations. Stakeholder feedback can expose missing requirements; do not assume every rejection is merely a presentation problem.

**Sources:** V1 [109:46](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6586), [111:15](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6675), [114:04](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6844), [115:31](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6931). D6.

## 16 Claude Code for teams

**Key idea.** Instructions and controls serve different purposes. `CLAUDE.md` communicates project conventions and commands; settings, permissions, and hooks control runtime execution. “Do not touch production” is not a substitute for access control.

**Official check.** Scopes include user, shared project, project local, and managed. Settings have precedence: managed, session configuration through `--settings`, project local, project, then user; some keys have specific rules. Permission lists combine; not every configuration value merges. [Settings](https://code.claude.com/docs/en/settings). Permission rules distinguish `deny`, `ask`, and `allow`; an applicable deny takes precedence over approvals. [Permissions](https://code.claude.com/docs/en/permissions).

**Architectural decision.** Version shared context and settings; keep personal preferences and private references separate. Place organisational constraints at the appropriate managed level. During incident response, an assistant can read logs and propose fixes while production changes follow the established approval and deployment path.

**Clarification.** A command-text deny rule is not a complete boundary against every route to the same effect. **Additional explanation:** combine configuration, sandboxing, absence of write credentials, and database permissions. Verify that the actual tool and runtime load the intended controls: a local rule does not automatically protect other executors.

**Connections:** Foundations Claude Code in Action lessons on CLAUDE.md, Permission Modes, and Hooks. **Sources:** V1 [119:48](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7188), [120:41](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7241), [121:53](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7313), [154:22](https://www.youtube.com/watch?v=YjjeATv2Edc&t=9262). D7 and D5.

**Foundations refresher:** [Claude Code: context, enforcement, and automation](../Foundations/Study%20guide/08-claude-code.md).

