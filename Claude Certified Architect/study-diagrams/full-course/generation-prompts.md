# Generation prompts — Claude Certified Architect study cards

## How to use this prompt set

For each page, combine the reusable generation request below with the page's composition and `VISIBLE COPY`. Use [STYLE-GUIDE.md](STYLE-GUIDE.md) as the complete visual specification. Attach this style-only reference image for each generation:

`Claude Certified Associate - Foundations/study-diagrams/Associate-Foundations-Preparatory-Course/full-course/01-m01-choose-entry-points.png`

Do not use the reference image as a source of teaching content. The page source maps below identify where to check claims; they are production notes, not additional image copy. All visible card text is English.

### Reusable generation request

Create ONE finished raster study card in landscape 3:2, preferably 1536 × 1024, using the supplied Architect card copy exactly. Follow every typography, palette, composition, and quality rule in `STYLE-GUIDE.md`. Attach the Associate Foundations reference as style-only input. Draw the relationship specified in the page layout with simple, clear outlined educational illustrations; never add labels or claims that do not appear in the visible copy. Render every line under `VISIBLE COPY` once and verbatim. Keep exact technical names, syntax, figures, qualifiers, and punctuation. Do not render source links, filenames, production notes, or this instruction. If the copy cannot fit clearly, report that the page needs revision or a split; do not omit qualifications or reduce legibility.

---

## 01/29 — Architecture decisions through a system lifecycle

**Layer:** Overview · **Domains:** D1–D7. **Output:** `01-architect-study-map.png`.

**Composition:** Show the course’s four-stage lifecycle as a broad loop: input → processing → output → feedback. Place the decision questions inside the relevant stage; feedback returns to deliberate evaluation and iteration. Add one cross-cutting hard-constraints band. The arrow must not imply automatic model training.

**Source map:** [Professional guide §1](../../Professional/01-guide.md#1-requirements-and-business-value-before-patterns), [§15](../../Professional/01-guide.md#15-slas-decisions-and-handoff), and official [Exam Guide v1.1, §6](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946331/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf).

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | SYSTEM MAP | 01/29
ARCHITECTURE DECISIONS THROUGH A SYSTEM LIFECYCLE

1 · INPUT — DEFINE THE PROBLEM
Name the user, task, evidence, useful outcome, and failure cost.
Write hard constraints before selecting a model or agent.

2 · PROCESSING — DESIGN THE PATH
Choose context, retrieval, model, tools, orchestration, identity, and controls to meet the outcome.
Use the simplest path that satisfies the requirements.

3 · OUTPUT — VERIFY BEFORE USE
Check structure, evidence, policy, and acceptance criteria.
A successful API response is not proof of a correct answer.

4 · FEEDBACK — IMPROVE DELIBERATELY
Measure quality, latency, cost, and incidents. Use findings to revise data, prompts, tools, or rollout; evaluate the change.

CROSS-CUTTING CHECK
Reject designs that violate a hard constraint. Compare the remaining choices on quality, risk, time, and total cost.

IMPORTANT DISTINCTION
Feedback can change the system. It does not mean the model retrains itself.

DECISION EVIDENCE
Use workload evaluations to show whether the design meets criteria; monitor behavior after release.

Professional blueprint: Exam Guide v1.1 · effective Nov 2026.
```

**Constraint:** The four stages come from the course. Do not add a new “architecture maturity” framework or imply every system needs an agent, retrieval, or all listed components.

---

## 02/29 — API state, message blocks, and budgets

**Layer:** Foundations prerequisite · **Output:** `02-foundations-api-state-and-budgets.png`.

**Composition:** Use a request/response flow with a backend-owned history store, then a separate content-block strip and budget/stop-reason panel. Draw streaming as partial deltas flowing into a final assembled message; do not portray a partial fragment as a validated result.

**Source map:** [Foundations chapter 1](../../Foundations/Study%20guide/01-api-context-output.md), especially “State: store, select, and send again,” “Budgets and stop reasons,” and “Streaming.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 02/29
API STATE, MESSAGE BLOCKS, AND BUDGETS

REQUEST
Send a model, `messages`, `system`, and `max_tokens`.
The Messages API does not store conversation state for your app.

APPLICATION STATE
Store history, then choose what context to send on each turn.
Keep the assistant tool call and its matching result together.
Caching reduces repeated input processing; it is not memory.

CONTENT IS BLOCKS
Inspect each block type: `text`, `tool_use`, `thinking`, or tool results.
Do not assume `content[0].text` is the complete response.

STOP REASONS
`end_turn` · turn ended; validate the content.
`tool_use` · runtime action requested; validate and execute it.
`max_tokens` · output may be incomplete.
`stop_sequence` · configured sequence encountered.

STREAMING
Deltas can be partial or non-text. Use the completed message for history and downstream decisions.

BUDGET CHECK
The context window and `max_tokens` are different limits.

CREDENTIALS
Keep provider keys in the backend; authenticate users and enforce budgets there.

Foundations prerequisite · check model and provider behavior before implementation.
```

**Constraint:** Keep the stop-reason meanings separate; do not imply that `end_turn` validates an answer or that a partial stream is safe to execute.

---

## 03/29 — Specify prompts and evaluate behavior

**Layer:** Foundations prerequisite · **Output:** `03-foundations-prompting-and-evaluation.png`.

**Composition:** Place the prompt specification beside an evaluation loop. In a separate grader comparison, show code, model, and human roles and their limits. Highlight the distinction between valid syntax and semantically correct content.

**Source map:** [Foundations chapter 2](../../Foundations/Study%20guide/02-prompt-evaluation.md), “A prompt is a measurable specification,” “The evaluation loop,” and “Choosing the grader.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 03/29
SPECIFY PROMPTS AND EVALUATE BEHAVIOR

1 · MAKE THE TASK TESTABLE
State the task, input, constraints, output, and edge-case behavior.
Use XML tags to separate instructions and data; tags are not a security boundary.

2 · USE EXAMPLES SELECTIVELY
One-shot or multi-shot examples can clarify format and ambiguity.
Examples must be correct, representative, and consistent with the rules.

3 · RUN AN EVALUATION LOOP
Baseline → dataset → execution → grading → error analysis → change → comparison.
Include realistic edge cases and inputs with no valid answer.

4 · MATCH THE GRADER TO THE CLAIM
CODE checks parseability, schema, numeric constraints, and executable tests.
MODEL grades semantic criteria; its rubric and judgments need calibration.
HUMAN review handles ambiguity, domain quality, and high-impact errors.

KEY DISTINCTION
Parseable JSON can still contain a fabricated value.
An average can hide a blocking format failure or a degraded subgroup.

DATA HYGIENE
Keep final comparison cases separate; synthetic examples do not establish workload distribution.
Change one ambiguity at a time and check other categories for regressions.

Foundations prerequisite · evaluation examples are not production success rates.
```

**Constraint:** Do not imply that one grader establishes ground truth, that synthetic data is representative, or that a higher average automatically passes a release gate.

---

## 04/29 — Execute the complete tool loop

**Layer:** Foundations prerequisite · **Output:** `04-foundations-tool-loop.png`.

**Composition:** Draw the full sequence from model proposal to application validation, execution, ID-linked result, and another model turn. Put schema/authorization checks before execution. Use a side-by-side branch for parallel independent reads versus dependent actions.

**Source map:** [Foundations chapter 3](../../Foundations/Study%20guide/03-tool-use.md), “The complete loop,” “Useful errors and authority,” and “Parallelism starts with dependencies.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 04/29
EXECUTE THE COMPLETE TOOL LOOP

1 · MODEL PROPOSES
Claude returns an assistant message with one or more `tool_use` blocks: `id`, `name`, and `input`.
Declaring a tool does not execute it.

2 · RUNTIME VALIDATES
Preserve the complete message. Check the tool allowlist, schema, business rules, user identity, and resource authorization.

3 · APPLICATION EXECUTES
Run only the authorized operation. Independent reads may run in parallel; dependent actions must wait for their inputs.

4 · RUNTIME RETURNS
Send a `tool_result` in a `user` message with the matching `tool_use_id`.
Return a result for each call; mark execution errors with `is_error: true`.

5 · MODEL CONTINUES
Send the updated history back to Claude until it stops requesting tools or an application limit is reached.

FAILURE CHECK
A timeout after a side effect leaves execution uncertain. Inspect state and use idempotency before retrying.

SCHEMA CONTRACT
Tool description, required fields, units, defaults, and implementation must agree.

Foundations prerequisite · tool choice is a proposal, not authorization.
```

**Constraint:** Do not execute arbitrary model-generated function names or treat a schema as authorization or proof that values are true.

---

## 05/29 — Build a retrieval pipeline

**Layer:** Foundations prerequisite · **Output:** `05-foundations-rag-pipeline-and-chunking.png`.

**Composition:** Separate offline ingestion from online query-time flow. Show source text and stable IDs preserved alongside vector and lexical indexes; put authorization/filtering before context reaches the model. Add a compact full-context-versus-RAG comparison and chunk-boundary drawing.

**Source map:** [Foundations chapter 4](../../Foundations/Study%20guide/04-rag-search.md), “The first choice,” “Offline and online pipelines,” and “Chunking.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 05/29
BUILD A RETRIEVAL PIPELINE

FIRST CHOICE
For a small authorized corpus, test full context as a simple baseline.
Use RAG when the collection is large, exceeds the window, or per-request context must shrink.
RAG adds selection errors and index maintenance.

OFFLINE · PREPARE THE CORPUS
Parse documents → choose meaningful chunks → create compatible embeddings and lexical indexes.
Keep original text, source, position, version, and permissions with each chunk.

ONLINE · ANSWER A QUERY
Authenticate and filter → retrieve candidates → select context → generate an answer with references.
The generator cannot cite evidence that retrieval omitted.

CHUNKING TRADE-OFF
Fixed-size chunks control volume but can break a condition or table.
Structure-based chunks preserve sections but depend on reliable parsing.
Overlap restores boundary context but adds duplicate tokens.

INDEX LIFECYCLE
Updates and deletions must reach every derived index.
Query and document encoders must use compatible configurations.

Foundations prerequisite · evaluate quality, latency, cost, and complexity together.
```

**Constraint:** A document present in the index is not automatically authorized. Do not portray RAG as inherently more accurate than full context.

---

## 06/29 — Retrieve and rank the right evidence

**Layer:** Foundations prerequisite · **Output:** `06-foundations-hybrid-retrieval-and-diagnosis.png`.

**Composition:** Compare semantic and lexical search, then show two ranked lists joining through RRF. Follow with a pipeline that distinguishes reranking after retrieval from contextual enrichment before indexing. Keep the formula readable.

**Source map:** [Foundations chapter 4](../../Foundations/Study%20guide/04-rag-search.md), “Semantics, lexical search, and fusion,” “Reranking and contextual retrieval,” and “Diagnose before optimizing.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 06/29
RETRIEVE AND RANK THE RIGHT EVIDENCE

SEMANTIC SEARCH
Finds related meaning and paraphrases.
It can miss an exact identifier such as `INC-2023-Q4-011`.

LEXICAL SEARCH · BM25
Uses matching terms, frequency, and document-length normalization.
It can recover identifiers that embeddings represent poorly.

HYBRID SEARCH
Merge ranked lists with Reciprocal Rank Fusion:
RRF(d) = Σ 1 / (k_rrf + rank(d))
Fuse ranks; do not add raw cosine and BM25 scores with different scales.

RERANKING · AFTER RETRIEVAL
Reorders candidates by their fit to the query.
It cannot recover a document absent from the candidate set.
Ranks start at 1; `k_rrf` dampens leading ranks, not the number of results returned.

CONTEXTUAL RETRIEVAL · BEFORE INDEXING
Adds brief source context to a chunk so it remains understandable alone.
It adds ingestion cost and can add incorrect context.

DIAGNOSE FIRST
Missing evidence → inspect retrieval. Correct evidence, wrong answer → inspect generation.
Check that retrieved passages actually support each cited claim.

Foundations prerequisite · rank similarity is not answer correctness.
```

**Constraint:** Preserve the formula and stage distinction exactly. Do not portray contextual retrieval as a reranker or as an access-control fix.

---

## 07/29 — Choose a workflow or agent pattern

**Layer:** Foundations prerequisite · **Output:** `07-foundations-workflows-and-agents.png`.

**Composition:** Put workflow and agent control side by side, with a second strip showing the five patterns as shapes: chain, fan-out/fan-in, router, evaluator loop, and observe-decide-act. Add a bounded hybrid example using only the source description.

**Source map:** [Foundations chapter 5](../../Foundations/Study%20guide/05-workflows-agents.md), “The distinction is control over the path” and “Course patterns.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 07/29
CHOOSE A WORKFLOW OR AGENT PATTERN

WHO CHOOSES THE NEXT STEP?
WORKFLOW — application code determines the path; it may still branch or loop.
AGENT — the model adapts its next action to goals and observations.
Call count alone does not determine the architecture.

CHAINING
A → B → C when steps depend on prior results.
Add checks between steps to limit error propagation.

PARALLELIZATION
Fan out independent work, then aggregate.
Latency follows the slowest branch plus overhead; cost includes all branches.

ROUTING
Classify once, then run one specialized path.
Evaluate ambiguous and out-of-domain requests.

EVALUATOR–OPTIMIZER
Produce → assess against criteria → revise within a limit.
Feedback must tell the producer what to change.

AGENT LOOP
Observe → decide → act → observe when the path is uncertain.

PATTERN CHECK
Chaining adds latency and error propagation; routing can choose the wrong branch; bound evaluator iterations.

HYBRID
Keep known stages in a workflow; bound the exploratory agent phase.

Foundations prerequisite · define observable evidence of success.
```

**Constraint:** Do not equate parallel execution with lower cost or portray every workflow as linear.

---

## 08/29 — Understand MCP components and primitives

**Layer:** Foundations prerequisite · **Output:** `08-foundations-mcp-primitives.png`.

**Composition:** Draw host → MCP client → MCP server → external service, and the model tool-use/result round trip through the host. Beside it, compare tools, resources, and prompts by who typically selects them.

**Source map:** [Foundations chapter 6](../../Foundations/Study%20guide/06-mcp.md), “Components and request flow,” “Three primitives,” and “Transport and security.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 08/29
UNDERSTAND MCP COMPONENTS AND PRIMITIVES

ROLES
HOST — integrates the model, clients, and application policy.
MCP CLIENT — maintains a protocol session with a server.
MCP SERVER — exposes capabilities and connects to a service.

REQUEST FLOW
Host lists tools → sends definitions to Claude → receives `tool_use` → routes through client/server → gets a result → sends `tool_result` to Claude.
The model does not autonomously open the MCP connection in this flow.

TOOLS · MODEL-SELECTED
Use when Claude must choose an operation during the task.

RESOURCES · APPLICATION-SELECTED
Use when the application supplies context, such as a selected document.

PROMPTS · USER-SELECTED
Use when a user invokes a reusable message template.

KEY DISTINCTION
These primitives differ by how capability or context is selected, not simply by read versus write.
A fixed URI is a resource; a parameterized URI is a resource template.
Fetching a prompt returns messages; it does not run the task.

MCP STANDARDIZES INTEGRATION; AUTHORIZATION AND POLICY REMAIN APPLICATION RESPONSIBILITIES.
Verify deployed transport and version; session, authentication, content conversion, and policy remain integration responsibilities.

Foundations prerequisite · inspect and restrict every server.
```

**Constraint:** Do not describe MCP as a model, vector database, automatic executor, or security boundary.

---

## 09/29 — Choose models and extended thinking

**Layer:** Foundations prerequisite · **Output:** `09-foundations-models-and-thinking.png`.

**Composition:** Use a three-axis model-selection graphic for quality/capability, latency, and cost, with evaluation results at the center. Add a thinking budget panel that shows potential benefit beside token, latency, and response-handling costs.

**Source map:** [Foundations chapter 7](../../Foundations/Study%20guide/07-performance-cloud.md), “Choose the model for the task” and “Extended thinking: quality against budget.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 09/29
CHOOSE MODELS AND EXTENDED THINKING

MODEL CHOICE
Compare capability, latency, and cost on the actual task.
Start with the least expensive model that meets the quality requirement.
Route only when request classes need different capabilities.

COURSE ORIENTATION
Opus — capability for complex tasks.
Sonnet — balance and coding.
Haiku — speed and cost.
These are family-level descriptions, not permanent model specifications.

EXTENDED THINKING
More processing can help difficult tasks.
It also adds latency, token use, and response-handling complexity.

MEASURE THE DELTA
Establish a baseline. Add thinking only when evaluation shows enough improvement for its cost.

DO NOT EXPECT THINKING TO
Recover missing evidence · make arithmetic exact · validate an output schema.

COST MEASURE
Include retries and human corrections; token price alone can misstate cost per successful task.

VERSION CHECK
Model IDs, thinking modes, budgets, and feature compatibility vary.

Foundations prerequisite · compare cost per successful task, not price per token alone.
```

**Constraint:** Label the family descriptions as course orientation. Do not invent current model limits or imply thinking guarantees correctness.

---

## 10/29 — Reuse stable prompt prefixes

**Layer:** Foundations prerequisite · **Output:** `10-foundations-prompt-caching.png`.

**Composition:** Show the ordered prompt prefix `tools → system → messages`, with stable blocks before changing user content and a cache breakpoint on a stable prefix. Use a second panel for reads, writes, and cache counters.

**Source map:** [Foundations chapter 7](../../Foundations/Study%20guide/07-performance-cloud.md), “Prompt caching: reuse the prefix.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 10/29
REUSE STABLE PROMPT PREFIXES

WHAT IS REUSED?
Processing of a previously seen input prefix.
The application still sends the context needed for this request.

ORDER MATTERS
tools → system → messages
Stable content first; variable content later.
Changing early content can invalidate the following cached prefix.

GOOD CANDIDATES
Stable tool schemas · long-lived instructions · repeatedly queried documents.

MEASURE A HIT
`cache_creation_input_tokens` shows cache writes.
`cache_read_input_tokens` shows cached reads.
Setting `cache_control` does not prove that a hit occurred.

ECONOMICS
Writes can cost more; reads can cost less.
Reuse before expiry must offset creation cost.
Check model-specific minimums, TTL, and pricing.

NOT THE SAME AS
Answer caching · conversation memory · a larger context window · authorization.

INVALIDATION
A prefix change can invalidate downstream cached content; stable prompt templates preserve reuse.
`cache_control` marks a candidate prefix, not a guaranteed hit.

CACHE BOUNDARY
It reduces repeated prefill processing; it does not free context-window space.

Foundations prerequisite · version limits differ by model and provider.
```

**Constraint:** Do not present historical tutorial values for TTL, token minimums, or breakpoint count as universal current limits.

---

## 11/29 — Handle multimodal files and code execution

**Layer:** Foundations prerequisite · **Output:** `11-foundations-multimodal-files-and-code.png`.

**Composition:** Compare text-only evidence with a visual document containing a table/chart. Show a separate file-ID reuse path and sandboxed code path. Keep citations connected to claims, not floating as proof.

**Source map:** [Foundations chapter 7](../../Foundations/Study%20guide/07-performance-cloud.md), “Images, PDFs, and citations,” and “Files API and code execution.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 11/29
HANDLE MULTIMODAL FILES AND CODE EXECUTION

CHOOSE THE EVIDENCE FORMAT
Use extracted text for text-only questions.
Use an image or PDF when layout, tables, or charts carry meaning.
Converting everything to text can discard relevant visual structure.

CITATIONS
Keep each structured source reference beside the claim it supports.
A citation enables checking; it does not prove the conclusion is correct.

FILES API
Reuse a file ID to avoid retransmitting the same payload.
A file ID does not mean reading consumes no context or tokens.
This is different from prompt caching.

CODE EXECUTION
Claude writes code → a sandbox runs it → output and artifacts return.
Verify the input, code, and interpretation.
Retain only files needed for the run; inspect generated artifacts before using them.

CHECK BEFORE DEPLOYMENT
Image/PDF limits, file retention, citations, sandbox network access, and tool availability depend on the model, provider, and version.
Page count, dimensions, image quality, and provider support affect cost and fidelity.

Foundations prerequisite · inspect the actual source and generated artifact.
```

**Constraint:** Do not depict file reuse as computation-free, citations as proof, or a tutorial sandbox property as universal.

---

## 12/29 — Adapt to cloud provider boundaries

**Layer:** Foundations prerequisite · **Output:** `12-foundations-provider-boundaries.png`.

**Composition:** Align Anthropic API, Vertex AI, and Bedrock as separate adapter columns. Compare demonstrated client, identity, request, model identifier, and tool-result shape; add a boundary band reading “verify features and data destinations.”

**Source map:** [Foundations chapter 7](../../Foundations/Study%20guide/07-performance-cloud.md), “Direct API, Vertex AI, and Bedrock.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 12/29
ADAPT TO CLOUD PROVIDER BOUNDARIES

ANTHROPIC API
Client: `Anthropic` · Identity: backend API key · Request: Messages API.

VERTEX AI
Client: `AnthropicVertex` · Identity: Google credentials, project, and location.
CLI login is not automatically Application Default Credentials.

AMAZON BEDROCK
Client: `boto3` Bedrock Runtime · Identity: AWS credentials and IAM permissions.
Use Converse structures such as `toolUse` and `toolResult`.

ADAPTER BOUNDARY
Model IDs, regions, access, request blocks, streaming, tools, documents, thinking, and caching may differ.
Do not assume feature parity.

DATA LOCATION
Check actual inference destinations and policies.
A cloud provider name alone does not prove residency or compliance.

PRODUCTION CHECK
Use the identity mechanism and capabilities documented for the deployed provider, model, and region.
Vertex needs a project and location; Bedrock routing depends on region and a supported inference profile.
Availability is not implied by the region name.

Foundations prerequisite · tutorial setup is not a production identity design.
```

**Constraint:** Keep the three provider columns distinct; do not imply that model IDs, permissions, regions, or payloads are interchangeable.

---

## 13/29 — Separate Claude Code guidance and enforcement

**Layer:** Foundations prerequisite · **Output:** `13-foundations-claude-code-controls.png`.

**Composition:** Compare four distinct components—`CLAUDE.md`, Skill, hook, plugin—with a second before/after timeline for `PreToolUse`, `PostToolUse`, and `Stop`. Show permission modes and verification as separate controls.

**Source map:** [Foundations chapter 8](../../Foundations/Study%20guide/08-claude-code.md), “Four components,” “Hooks,” “Permissions,” and “Verify an unattended run.”

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS | 13/29
SEPARATE CLAUDE CODE GUIDANCE AND ENFORCEMENT

`CLAUDE.md` · recurring conventions and instructions.
Useful guidance; not enforcement.

SKILL · procedure and supporting resources loaded when relevant.
The model must select and follow it.

HOOK · code at a lifecycle event.
`PreToolUse` can prevent a call. `PostToolUse` runs after success.
`Stop` can check whether the turn may end.

PLUGIN · distributes components such as Skills, hooks, and MCP servers.
Review its code and privileges before enabling it.

PERMISSIONS AND ISOLATION
Plan investigates · accept edits speeds reviewed edits · auto uses a classifier.
Don’t ask denies actions needing a prompt · bypass skips permission checks.
Allow/ask/deny rules, sandboxing, and effective credentials control different risks.
Bypass is not a sandbox.
An `@path` import expands into context; it is not lazy loading.

UNATTENDED RUN
Inspect the diff, compare it with scope, run checks, and retain evidence.
An agent’s success claim is not a test result.

CONFIGURATION
Shared instructions do not necessarily override managed policy; settings can have different merge behavior.
The runtime must actually load intended instructions, permissions, hooks, and tools.

Foundations prerequisite · verify the actual runtime and loaded controls.
```

**Constraint:** Do not imply that a prompt rule or command-text filter blocks every route to a protected action.

---

## 14/29 — Define value and hard constraints first

**Layer:** Professional · **Domain:** D1. **Output:** `14-professional-requirements-and-value.png`.

**Composition:** Show a request being translated into an outcome, acceptance criteria, hard constraints, and preferences before architecture choices enter a comparison grid. Use the course’s input → processing → output → feedback flow as a small footer diagram.

**Sources:** [Professional guide §1](../../Professional/01-guide.md#1-requirements-and-business-value-before-patterns); V1 [12:41](https://www.youtube.com/watch?v=YjjeATv2Edc&t=761), [20:54](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1254), [108:44](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6524), [148:20](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8900). Timestamp positions are checked against the supplied transcript text, not the audio.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D1 | 14/29
DEFINE VALUE AND HARD CONSTRAINTS FIRST

START WITH THE OUTCOME
“We need an agent” assumes a solution.
“Reduce report preparation time within budget” states a result to test.

WRITE ACCEPTANCE CRITERIA
Name the inputs, useful output, quality threshold, latency target, budget, and consequences of failure.

SEPARATE REQUIREMENTS
HARD CONSTRAINT — must be met; reject designs that violate it.
PREFERENCE — compare only among designs that meet every hard constraint.

COMPARE VALUE AND COST
Efficiency, transformation, productivity, and performance can trade against cost, latency, and predictability.
Do not assume one metric captures value.

SYSTEM LOOP
Input → processing → output → feedback.
Feedback informs a deliberate change to data, prompts, or design; it does not imply automatic model learning.

ARCHITECTURE REVIEW
State the benefit, the cost, and the evidence that would change the decision.

MEASURE
Define the population and time window; an evaluation score is not a service-level guarantee.
Use observed failures to prioritize a candidate change, then evaluate it against the baseline.

Professional blueprint: D1 · requirements before patterns.
```

**Constraint:** Do not turn the report example into a measured result or attach made-up thresholds to it.

---

## 15/29 — Bound workflow and agent autonomy

**Layer:** Professional · **Domain:** D1. **Output:** `15-professional-workflow-agent-choice.png`.

**Composition:** Use a two-column decision comparison: code-selected path versus model-selected path. Beneath, show a bounded hybrid with explicit budget, stop condition, validation, and handoff. Make “long-running run” a compact operational strip for state, trace, resume, and staged rollout.

**Sources:** [Professional guide §2](../../Professional/01-guide.md#2-augmented-llms-workflows-and-agents); V1 [09:22](https://www.youtube.com/watch?v=YjjeATv2Edc&t=562), [12:06](https://www.youtube.com/watch?v=YjjeATv2Edc&t=726), [14:23](https://www.youtube.com/watch?v=YjjeATv2Edc&t=863); [official D1 guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946331/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf). Timestamps are transcript-text positions, not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D1 | 15/29
BOUND WORKFLOW AND AGENT AUTONOMY

WORKFLOW
Application code selects the execution path.
Use it when steps, checks, and branches are known.

AGENT
The model chooses tools and next actions from intermediate results.
Use it when the useful path cannot be specified in advance.

BOUND THE AGENTIC STEP
Set authorized tools, turn and cost budgets, timeouts, stop conditions, and a fallback.
Validate intermediate results before they can affect the next stage.

LONG-RUNNING WORK
Persist traceable state and checkpoints. Define how a run resumes, what must be revalidated, and how rollout is staged.

SUCCESS EVIDENCE
“The agent says it is done” is not a completion condition.
Require observable results against acceptance criteria.

BOUNDED AUTONOMY
Keep deterministic validation and authorization in code, even when exploration is delegated.
Before retrying a side effect, inspect whether it already occurred.

KEY DISTINCTION
A fixed path improves control; it does not guarantee identical model output.

Professional blueprint: D1 · autonomy must have a concrete justification.
```

**Constraint:** Do not equate an auditable trace with deterministic replay or imply that more autonomy automatically improves outcomes.

---

## 16/29 — Split multi-agent work only when it pays

**Layer:** Professional · **Domain:** D1. **Output:** `16-professional-multiagent-decomposition.png`.

**Composition:** Compare independent branches that return results to an aggregator with a dependent chain that stays together. Draw separate context windows as information boundaries, not security walls. Add a small delegation contract and a qualified cost callout.

**Sources:** [Professional guide §3](../../Professional/01-guide.md#3-when-to-split-work-across-agents); V1 [18:28](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1108), [19:24](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1164), [21:43](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1303); [Anthropic multi-agent research report](https://www.anthropic.com/research/multi-agent-research-system). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D1 | 16/29
SPLIT MULTI-AGENT WORK ONLY WHEN IT PAYS

SPLIT WHEN
Subtasks are meaningfully independent, can usefully run in parallel, and have results worth synthesizing.

KEEP WORK TOGETHER WHEN
Each step depends closely on the previous one or needs nearly all shared context.
Delegation would duplicate context and rebuild dependencies.

DELEGATION CONTRACT
Specify scope, evidence required, return format, tools, and budget.
At synthesis, check coverage, duplication, and conflicts.

PARALLEL TRADE-OFF
Wall-clock time follows the slowest branch plus aggregation and overhead.
Cost includes every branch and the synthesis call.

ISOLATION LIMIT
Separate context reduces interference; it is not a security boundary unless runtime permissions are also isolated.
Each branch should return evidence and provenance; synthesis must check gaps before presenting a combined result.
If tasks need shared intermediate state, coordinate or restructure the split.

MEASURED EXAMPLE
One Anthropic research system used about 15× the tokens of ordinary chat. This is workload-specific, not a universal planning multiplier.

Professional blueprint: D1 · compare delegation value with its overhead.
```

**Constraint:** Preserve the scope of the reported 15× observation. Do not use it as a general capacity estimate or infer that parallel agents are always faster.

---

## 17/29 — Select models and enforce output contracts

**Layer:** Professional · **Domains:** D2, D4. **Output:** `17-professional-model-routing-output-contracts.png`.

**Composition:** Show an evaluation set choosing among model options, then a three-layer output contract: presentation, schema, semantics. Put schema enforcement before a source/business validator. Use the invoice example as the worked strip.

**Sources:** [Professional guide §4](../../Professional/01-guide.md#4-model-selection-prompting-and-output-format); V1 [26:26](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1586), [28:16](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1696), [30:08](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1808); [official Structured Outputs documentation](https://platform.claude.com/docs/en/build-with-claude/structured-outputs). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D2 · D4 | 17/29
SELECT MODELS AND ENFORCE OUTPUT CONTRACTS

MODEL CHOICE
Measure capability, latency, and cost on the workload.
Route only when request classes have genuinely different requirements.

OUTPUT HAS THREE LEVELS
PRESENTATION — required shape, no preamble or code fence.
SCHEMA — parseable JSON with required fields and types.
SEMANTICS — values supported by source evidence and business rules.

USE THE RIGHT CONTROL
Examples steer behavior.
Where supported, `output_config.format` and `strict: true` constrain structure.
Validators check meanings the schema cannot establish.

WORKED EXAMPLE · INVOICE EXTRACTION
Valid `amount` and `currency` fields can still contain the wrong invoice values.
Compare them with the source before payment.

FAILURE CHECK
Handle refusal and `stop_reason: "max_tokens"`.
Valid JSON is not a correct decision.

PROMPT CHECK
Use examples for ambiguous cases, not as evidence of correctness.
Validate business rules after parsing; lower `temperature` cannot supply missing evidence.
Schema and thinking support vary by model.

Professional blueprint: D2 · D4 · verify current model support.
```

**Constraint:** Do not imply that examples guarantee schema compliance or that structural enforcement proves truth.

---

## 18/29 — Engineer context and disclose resources progressively

**Layer:** Professional · **Domains:** D2, D3. **Output:** `18-professional-context-engineering.png`.

**Composition:** Depict a context window as a limited workspace and an on-demand resource drawer. Show stable state kept outside the prompt, selected evidence loaded for a step, and stale tool output removed. Add a callout for summary loss.

**Sources:** [Professional guide §5](../../Professional/01-guide.md#5-context-engineering-and-progressive-disclosure); V1 [31:15](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1875), [32:06](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1926), [127:55](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7675); [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D2 · D3 | 18/29
ENGINEER CONTEXT AND DISCLOSE RESOURCES PROGRESSIVELY

CONTEXT IS MORE THAN CAPACITY
Instructions, data, history, and tool results compete for space and attention.
Quality can degrade before the window is full.

SELECT FOR THIS STEP
Send relevant history and evidence. Remove bulky results that no longer help.
Keep critical constraints, decisions, verified identifiers, and tool-call/result pairs intact.

PROGRESSIVE DISCLOSURE
Skill metadata → selection.
Instructions → when activated.
Heavy resources → when needed.
An available library does not mean every instruction enters the first prompt.

SUMMARY RISK
Compression can lose a condition or source.
Keep authoritative state outside the summary and retrieve it when precision matters.

STATE RECORD
Preserve approved constraints, evidence references, decisions, and open work outside lossy summaries.
Load detail when needed instead of carrying every old tool result forward.

WHEN TO EXPAND THE WINDOW
Only when the task needs the material together and evaluation supports the cost.

Professional blueprint: D2 · D3 · no universal token threshold.
```

**Constraint:** Do not equate application-retained data with model-sent context or portray summarization as lossless.

---

## 19/29 — Make prompt caching economical

**Layer:** Professional · **Domains:** D2, D4. **Output:** `19-professional-prompt-caching-economics.png`.

**Composition:** Use a stable-to-variable prefix timeline, with an early edit invalidating later cached material. Add a small cost equation comparing creation, reads, and uncached input; show cache counters as evidence.

**Sources:** [Professional guide §6](../../Professional/01-guide.md#6-prompt-caching); V1 [29:03](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1743), [82:39](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4959); [official Prompt Caching documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D2 · D4 | 19/29
MAKE PROMPT CACHING ECONOMICAL

CACHE A STABLE PREFIX
tools → system → messages
Put reusable schemas, policies, and documents before variable content.
An early change can invalidate the cached suffix.

SET AND MEASURE
Mark a supported breakpoint with `cache_control`.
Check `cache_creation_input_tokens` and `cache_read_input_tokens` for writes and reads.

COMPARE TOTAL COST
Cache creation + cached reads + new input
versus
reprocessing the full prompt each request.
Reuse must offset write cost before expiry.

GOOD FIT
Repeated requests share a sufficiently large, stable prefix.

POOR FIT
The prefix changes often, falls below model-specific thresholds, or is rarely reused.

LAYOUT
Place request-specific values after the breakpoint; a volatile header near the start can erase reuse.

NOT A FIX FOR
Context overflow · stale policy · authorization · incorrect answers.
Caching also leaves context limits and newly generated output cost unchanged.
Measure hit rate and net savings on the actual workload.
The cache serves only the prefix version included in the request.

Professional blueprint: D2 · D4 · verify TTL, thresholds, and pricing by model.
```

**Constraint:** Do not state a universal TTL, minimum token count, or guaranteed saving.

---

## 20/29 — Choose API, MCP, or A2A task delegation

**Layer:** Professional · **Domain:** D3. **Output:** `20-professional-api-mcp-a2a-delegation.png`.

**Composition:** Use three aligned lanes—direct API/CLI, MCP integration, A2A task delegation—with “can compose” at the bottom. Show a tool catalogue consuming context and place a separate authorization gate outside discovery.

**Sources:** [Professional guide §7](../../Professional/01-guide.md#7-apis-mcp-and-delegation-to-other-agents), [revision priorities](../../Professional/03-revision-priorities.md); V1 [35:50](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2150), [38:21](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2301), [39:56](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2396). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D3 | 20/29
CHOOSE API, MCP, OR A2A TASK DELEGATION

DIRECT API OR CLI
Call a known integration when your application already owns the contract.

MCP
Reuse a standardized discovery and integration boundary across clients.
An MCP tool may call an API; MCP does not replace orchestration.

A2A TASK DELEGATION
Assign a bounded task to another agent with its own context and behavior.
Define the task and result contract; this guide does not specify one protocol.

THESE CAN COMPOSE
An agent can use MCP. An MCP server can wrap an API.
Choose at the layer that solves the integration problem.

CONTEXT COST
Every exposed tool definition consumes context and expands the model’s choices.
Load tools progressively, but keep needed tools discoverable.

WHEN NOT TO
A single known lookup often needs no shared MCP server.
Name tools clearly, return actionable errors, and set timeouts; protocol reuse does not remove service quotas.

SECURITY BOUNDARY
Discovery controls what the model sees.
Backend authorization controls what the caller may do.

Professional blueprint: D3 · verify the selected protocol and deployment version.
```

**Constraint:** Do not claim that MCP or agent delegation automatically handles identity, permission, or secure execution.

---

## 21/29 — Enforce identity and least privilege

**Layer:** Professional · **Domains:** D3, D5. **Output:** `21-professional-identity-least-privilege.png`.

**Composition:** Show an authenticated user request passing through a policy check before a narrowly scoped tool, then a second resource/action authorization at the backend. Put “model-supplied IDs are untrusted” beside the boundary. Bind a human approval to exact action fields.

**Sources:** [Professional guide §8](../../Professional/01-guide.md#8-least-privilege-identity-and-authorised-actions), [revision priorities](../../Professional/03-revision-priorities.md); V1 [36:20](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2180), [37:09](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2229), [41:37](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2497), [133:59](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8039). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D3 · D5 | 21/29
ENFORCE IDENTITY AND LEAST PRIVILEGE

AUTHENTICATION
Who is making the request?

AUTHORIZATION
May this principal perform this action on this resource now?
Check at the backend on every call.

REMOTE MCP
Verify protocol version, resource audience, token handling, and downstream authorization.

LEAST PRIVILEGE
Expose only the tools and permissions required for the task.
A shared service account must not bypass the requester’s access.

UNTRUSTED INPUT
The model can propose a plausible `user_id`, `tenant_id`, or record ID.
Do not treat that value as proof of entitlement.
Use the authenticated principal and backend-owned tenant context.

SIDE EFFECTS
Validate amount, currency, account, and policy before execution.
Use service-side idempotency when retrying writes.

HUMAN APPROVAL
Bind approval to the exact principal, action, recipient, and amount.
Revalidate if any field changes.
Logs help investigate; they do not prevent an unauthorized read or write.
Hiding a tool from the model does not revoke backend access.

Professional blueprint: D3 · D5 · logs and confirmations do not replace prevention.
```

**Constraint:** Do not imply that tool visibility, a model instruction, or an approval prompt alone enforces backend access.

---

## 22/29 — Design retrieval around data and evidence

**Layer:** Professional · **Domain:** D3. **Output:** `22-professional-rag-data-and-evidence.png`.

**Composition:** Use three decision branches—small authorized corpus, large unstructured collection, exact structured query. Beside RAG, draw index updates/deletes and a filtered retrieval path. Add a qualified benchmark callout that clearly identifies retrieval failure, not answer accuracy.

**Sources:** [Professional guide §9](../../Professional/01-guide.md#9-rag-structured-data-and-full-context); V1 [46:26](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2786), [48:23](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2903), [49:32](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2972), [52:16](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3136), [53:28](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3208); [Contextual Retrieval study](https://www.anthropic.com/research/contextual-retrieval). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D3 | 22/29
DESIGN RETRIEVAL AROUND DATA AND EVIDENCE

SMALL, STABLE, AUTHORIZED CORPUS
Compare full-context prompting with RAG on quality, latency, and cost.
Fitting in the window alone does not decide the trade-off.

UNSTRUCTURED COLLECTION
Chunk by meaning; preserve conditions, source versions, and access metadata.
Keep document text and indexes consistent through updates and deletion.

EXACT LOOKUP OR AGGREGATION
Use database filters and queries for exhaustive counts.
Top-k similarity is not a substitute for counting every matching record.

RETRIEVAL CHECKS
Measure evidence presence, ranking, freshness, and access filtering separately from answer correctness.
Small chunks can lose dependencies; large chunks can add noise.
Version corpus and embedding configuration; validate a new index before switching traffic.

BENCHMARK SCOPE
Anthropic reported 49% relative reduction in top-20 retrieval failure, from 5.7% to 2.9%, for a tested contextual hybrid setup.
This is not a 49-point gain in answer accuracy or a guarantee for your corpus.

Professional blueprint: D3 · diagnose the retrieval stage before changing generation.
```

**Constraint:** Keep the benchmark denominator and scope explicit. Do not present top-k metrics as answer quality or use semantic similarity for exhaustive structured counts.

---

## 23/29 — Turn evaluations into release gates

**Layer:** Professional · **Domains:** D4, D5. **Output:** `23-professional-evals-release-gates.png`.

**Composition:** Show a representative evaluation set branching to code, model, and human graders. Feed separate quality, latency, cost, safety, and security gates into a release decision. A side panel contrasts an average score with a hard failure.

**Sources:** [Professional guide §10](../../Professional/01-guide.md#10-evals-as-release-criteria); V1 [68:12](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4092), [68:56](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4136), [69:52](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4192), [70:45](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4245), [73:26](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4406). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D4 · D5 | 23/29
TURN EVALUATIONS INTO RELEASE GATES

BUILD A REPRESENTATIVE SET
Use real task shapes, edge cases, incidents, adversarial inputs, and cases that require abstention.
Keep a separate set for final comparison.

MATCH THE GRADER
CODE — schema, arithmetic, required fields, and executable properties.
MODEL — rubric-based relevance, completeness, and semantic quality.
HUMAN — ambiguity, calibration, and high-impact review.

MEASURE SEPARATELY
Quality · latency · cost · safety · security.
Segment results by task and risk; inspect failures, not only averages.

GATE ON REQUIREMENTS
If valid JSON is mandatory, invalid JSON is a blocking failure.
A semantic score cannot compensate for it.

AGENT EVALUATION
Grade the final outcome and the trajectory when tool choice or action order matters.
Select pass@k or pass^k for the product’s reliability requirement.
Compare model graders with human-reviewed samples; segment results by task and risk.

Professional blueprint: D4 · D5 · passing an eval reduces measured risk; it proves no universal guarantee.
```

**Constraint:** Do not imply that a finite test set proves unseen behavior or that a model grader is ground truth.

---

## 24/29 — Trace quality and diagnose failures

**Layer:** Professional · **Domains:** D3, D4. **Output:** `24-professional-observability-diagnosis.png`.

**Composition:** Draw an end-to-end trace with retrieval, model, tools, validation, and user-visible output as separate stages. Pair stage metrics with segmented quality and p95 latency. Use a “correlation → reproduce → isolate” diagnostic ladder.

**Sources:** [Professional guide §11](../../Professional/01-guide.md#11-observability-and-diagnosis); V1 [58:19](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3499), [59:44](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3584), [61:07](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3667), [80:02](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4802), [136:46](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8206). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D3 · D4 | 24/29
TRACE QUALITY AND DIAGNOSE FAILURES

HTTP 200 ≠ CORRECT ANSWER
Infrastructure health does not measure AI quality.

TRACE EACH STAGE
Retrieval — relevant evidence, filters, freshness.
Tools — success, denial, timeout, and result.
Model — correctness, citations, refusal, and configuration.
End to end — latency, cost, and user-visible outcome.

WATCH DISTRIBUTIONS
Segment by task, model, and risk.
p95 is the latency at or below which 95% of observations fall.
A stable average can hide a degraded class.

DIAGNOSE
What changed? What symptom correlates? Which layer could explain it?
Reproduce the case, then isolate prompt, context, retrieval, model, and tools.

CAUSALITY CHECK
Correlation guides investigation; it does not prove cause.
Missing evaluations explain a detection gap, not the technical defect.
Track model, prompt, and index versions to compare changes.
Monitor aggregate drift and rare high-severity security events; protect trace data.

Professional blueprint: D3 · D4 · protect sensitive data in logs.
```

**Constraint:** Do not define p95 as the slowest 5% or use correlation as causal proof.

---

## 25/29 — Prove optimization before rollout

**Layer:** Professional · **Domain:** D4. **Output:** `25-professional-optimization-experiments.png`.

**Composition:** Compare an offline same-set evaluation with an online traffic experiment; show a candidate passing quality and operational gates before staged rollout. Use separate small panels for routing, batching, and streaming, with their consequences.

**Sources:** [Professional guide §12](../../Professional/01-guide.md#12-optimisation-and-experimental-comparison), [revision priorities](../../Professional/03-revision-priorities.md); V1 [61:36](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3696), [76:37](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4597), [77:31](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4651), [82:27](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4947); [official Batch Processing documentation](https://platform.claude.com/docs/en/build-with-claude/batch-processing). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D4 | 25/29
PROVE OPTIMIZATION BEFORE ROLLOUT

START WITH A BASELINE
Define quality, latency, and cost targets before changing the system.

COMPARE THE RIGHT WAY
OFFLINE — run candidate and baseline on the same evaluation set.
ONLINE A/B — assign comparable traffic to variants and measure real outcomes.
These answer different questions.

CHECK SIDE EFFECTS
ROUTING changes model quality and path.
BATCHING is asynchronous; match out-of-order results with `custom_id` and handle per-request errors.
The study guide’s checked docs report a 50% discount versus standard pricing; verify current eligibility.
STREAMING lowers time to first token, not necessarily total completion time.
Change one component at a time to locate effects; test interactions when evidence suggests them.

RATE LIMIT
A `429` is not a blanket retry signal. Inspect its error code and `Retry-After`; retry within budget.

DO NOT HIDE
`max_tokens` can truncate output. Partial streamed text may not have passed final validation.
Buffer user-facing text when it must pass a final validation gate.

ROLLOUT
Keep the change only if quality, safety, and operational gates still pass.

Professional blueprint: D4 · measure total cost per accepted task.
```

**Constraint:** Do not describe offline comparison as online A/B testing or treat routing and token limits as quality-neutral.

---

## 26/29 — Contain injection and review high-impact actions

**Layer:** Professional · **Domain:** D5. **Output:** `26-professional-safety-human-review.png`.

**Composition:** Draw an indirect prompt-injection path from an external email/document into model context, then several independent controls: data/authority separation, least-privilege tools, backend invariant checks, output validation, and a human gate before a consequential action.

**Sources:** [Professional guide §13](../../Professional/01-guide.md#13-safety-prompt-injection-and-human-review); V1 [88:16](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5296), [89:33](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5373), [90:28](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5428), [91:03](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5463), [92:17](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5537). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D5 | 26/29
CONTAIN INJECTION AND REVIEW HIGH-IMPACT ACTIONS

THREAT PATH
An email, page, or tool result contains instructions.
If the model treats them as authority, they can influence a valid task.

LIMIT THE CONSEQUENCE
Separate trusted instructions from external data.
Restrict tools, credentials, resources, and allowed action values.
Enforce access and business invariants outside the model.
Screen inputs where useful, but detection cannot catch every injection.

VALIDATE OUTPUT
Check evidence and required fields before using a result.
Allow abstention when the source is insufficient.

PLACE THE HUMAN GATE
Review according to impact and reversibility.
Bind approval to the exact action, recipient, and amount.
Recheck if the action changes.

DO NOT RELY ON
Delimiters alone · model confidence · logs after the event.
Humans and code checks can also miss errors.
Self-reported confidence is not a calibrated reason to skip a required gate.

Professional blueprint: D5 · reduce exposure and capability when certainty is unavailable.
```

**Constraint:** Do not depict any one mitigation as making prompt injection impossible or code as proof of arbitrary semantic truth.

---

## 27/29 — Trace data boundaries and compliance scope

**Layer:** Professional · **Domain:** D5. **Output:** `27-professional-compliance-data-boundaries.png`.

**Composition:** Map data flow across application, model, retrieval index, MCP/third-party tool, and logs. Place a labeled scope check at every boundary, then a lower strip for GDPR, HIPAA/BAA, FedRAMP, and ZDR with careful conditional wording.

**Sources:** [Professional guide §14](../../Professional/01-guide.md#14-compliance-and-data-boundaries); V1 [99:35](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5975), [100:13](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6013), [101:57](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6117), [102:35](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6155); [BAA scope](https://privacy.claude.com/en/articles/8114513-business-associate-agreements-baa-for-commercial-customers); [ZDR scope](https://privacy.claude.com/en/articles/8956058-i-have-a-zero-data-retention-agreement-with-anthropic-what-products-does-it-apply-to). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D5 | 27/29
TRACE DATA BOUNDARIES AND COMPLIANCE SCOPE

MAP THE FLOW
Collection → application → model → retrieval → external tool → logs.
At each step, identify data, purpose, access, retention, and deletion.

GDPR
Check applicable processing and transfer requirements.
It does not mean all data must always remain in the EU.

HIPAA / BAA
A BAA covers eligible services and configurations.
Third-party MCP flows are separate boundaries; a BAA does not automatically cover them.

FEDRAMP
Verify the authorized service, impact level, and boundary.
It is not a property of model weights.

ZERO DATA RETENTION
ZDR applies only to eligible products and organizations, with conditions and exceptions.
Check endpoint, feature, agreement, and application logs.

OPERATIONAL CHECK
Deletion must reach derived chunks, metadata, indexes, and retained logs.
Minimize fields sent to the model and enforce access before content enters context.
Inspect outcomes by relevant groups; a strong overall average can hide disparate errors.

Professional blueprint: D5 · verify current product eligibility before deployment.
```

**Constraint:** Do not present any acronym as proof of deployment compliance or imply ZDR removes every retention path.

---

## 28/29 — Communicate SLAs, risks, and handoff evidence

**Layer:** Professional · **Domain:** D6. **Output:** `28-professional-slas-handoff.png`.

**Composition:** Show a benefit/cost/limit decision summary flowing through discovery, design, handoff, monitoring, and iteration. Add a compact SLI → SLO → SLA distinction and an escalation/rollback gate. Do not invent numerical thresholds.

**Sources:** [Professional guide §15](../../Professional/01-guide.md#15-slas-decisions-and-handoff); V1 [109:46](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6586), [111:15](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6675), [114:04](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6844), [115:31](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6931). Transcript positions are not audio-verified.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D6 | 28/29
COMMUNICATE SLAS, RISKS, AND HANDOFF EVIDENCE

STATE THE DECISION
Benefit · cost · quality limit · fallback · evidence.
“Technically correct” is not a stakeholder outcome.

MEASURE PRECISELY
SLI — observed measure.
SLO — operational target.
SLA — contractual commitment and remedy.
Define the population, time window, measurement, and exclusions.

DO NOT PROMISE
An evaluation-set score is not a guarantee of future traffic.
Do not promise that a model will never be wrong.

HAND OFF
Architecture and rationale · evaluation set and results · versions · failure modes · warning signals · owners · runbook · rollback.

LIFECYCLE
Discovery → design → handoff → monitoring → iteration.
Escalate or pause automation when observed risk exceeds the agreed boundary.
Track quality by class and end-to-end p95 latency; review high-impact outcomes.
Assign owners for monitoring, approval, rollback, and configuration changes.
A failed output can require escalation even when service latency meets its target.

Professional blueprint: D6 · set project-specific thresholds; do not invent them.
```

**Constraint:** Do not invent contractual numbers, evaluation thresholds, or escalation windows.

---

## 29/29 — Configure Claude Code for teams

**Layer:** Professional · **Domains:** D7, D5. **Output:** `29-professional-claude-code-teams.png`.

**Composition:** Show shared instructions, project/user/managed settings, permission rules, and runtime hooks as separate layers. Add an execution boundary around protected resources and an evidence-based verification loop. Avoid suggesting a local setting applies to every executor.

**Sources:** [Professional guide §16](../../Professional/01-guide.md#16-claude-code-for-teams); official [Settings](https://code.claude.com/docs/en/settings) and [Permissions](https://code.claude.com/docs/en/permissions) documentation.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL D7 · D5 | 29/29
CONFIGURE CLAUDE CODE FOR TEAMS

GUIDANCE
`CLAUDE.md` communicates shared project conventions.
Version shared instructions; keep personal preferences separate.

ENFORCEMENT
Settings, permission rules, hooks, sandboxing, and credentials control execution.
Instructions do not enforce a security boundary.

PRECEDENCE
Managed policy has higher priority than project and user settings.
Applicable deny rules take precedence over approval.
Check the actual key’s merge behavior.

HOOK SCOPE
A command-text rule or local hook covers only the actions it intercepts.
Use effective permissions and server-side controls for protected resources.
Rules check only properties they encode; a passing hook does not prove code is safe.

CONFIGURATION ORDER
Managed → session settings → project-local → project → user.
Verify each setting’s precedence and merge behavior; a local rule protects only its loaded runtime.

VERIFY THE RUN
Inspect the diff, run checks, confirm results, and retain evidence.
The configured runtime must actually load the intended controls.

Professional blueprint: D7 · operational enablement includes secure, verifiable defaults.
```

**Constraint:** Do not imply that settings, hooks, or `CLAUDE.md` guarantee arbitrary code properties or that one local rule protects every executor.


