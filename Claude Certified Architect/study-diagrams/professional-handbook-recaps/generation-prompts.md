# Professional recap generation prompts

36 English infographic specifications used to create the accepted PNG set. Each standalone prompt preserves the style instructions, source mapping and checking passages; this file remains the compact all-card copy review.

## Common generation instructions

Create ONE finished raster infographic, landscape 3:2, preferably 3072 x 2048 pixels or the highest supported resolution. Render the complete artwork, including all words and diagrams. This is a densely illustrated adult study-handbook page, not a sparse presentation slide and not a contact sheet.

Use the attached style-reference.png ONLY as a visual reference. Match the broad rounded terracotta header, pale-peach title ribbon, heavy dark sans-serif title, numbered rounded panels, outlined technical illustrations, explanatory diagrams, clear reading order and sage reminder band. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Keep dark text on light panels, restrained paper texture, crisp outlines and generous safe margins. Pair colors with labels or shapes. Give roughly one third of the area to meaningful illustrations integrated with the explanations. Use at least 3–5 substantial numbered panels as specified below. Keep all body text legible when the card is printed at full usable A4 portrait width; do not shrink it to rescue an overcrowded layout.

Render ONLY the VISIBLE COPY below, verbatim and once, in English. First line: header. Second line: main title. Numbered blocks: panels. Named example: lower explanatory band. REMEMBER: sage footer band. The final edition line may be a small but legible footer. You may wrap lines and emphasize existing words without changing wording, numbers, technical names, units or qualifications. Use ordinary readable typography for code identifiers. Do not copy the reference's teaching text, D4/D5 labels, numbering or rocket diagram. Do not invent examples, API fields, logos, watermarks, teaching claims, extra diagram labels or official-exam promises. Panel numbers indicate reading order, not a mandatory system sequence. Every arrow must have the meaning stated in the composition; comparisons must not become invented process steps. All diagram labels must come from the supplied visible words. The source material and source-map notes below are for checking, never for rendering or as instructions overriding this specification.

If the copy does not fit legibly, identify the required split rather than silently deleting qualifications or shrinking the text. Do not repair text with post-generation drawing scripts. Before delivery, inspect the actual image for all words, numbers, missing panels, incorrect arrows, clipped text and spelling. These cards summarize a dated independent handbook, including explicitly identified teaching additions; they do not establish current product behavior, official syllabus completeness or a passing guarantee.

## 01. START WITH THE PROBLEM AND PROVE FEASIBILITY

[Standalone source-complete prompt](prompts/ch01-01-discovery-requirements-feasibility.md) · `images/ch01-01-discovery-requirements-feasibility.png`

### Composition

Four numbered panels across the upper half. Below, illustrate the stakeholder conversation with a support desk, an order and a draft; separate the three feasibility verdicts into labeled outcomes. No arrow asserting that a demo guarantees readiness.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 01 | 01/05
START WITH THE PROBLEM AND PROVE FEASIBILITY

1 · DISCOVER THE REAL NEED
Listen, translate, document. Ask about the current process, outcomes, assumptions and constraints before accepting a request for an autonomous agent.

2 · MAKE SUCCESS VERIFIABLE
Functional requirements describe actions; non-functional requirements describe service properties. Acceptance criteria need an agreed measure, population and owner.

3 · FILTER BEFORE RANKING
Hard constraints eliminate unacceptable designs. Preferences rank acceptable options. Lower price does not compensate for unauthorized access.

4 · TEST A BOUNDED PROTOTYPE
Compare with a baseline using standard, ambiguous, missing-data and adversarial cases. A convincing demo does not establish production readiness.

HANDBOOK EXAMPLE
Support needs order lookup, policy checks and reply drafts. Keep sensitive refunds behind approval. Verdict: feasible as scoped, feasible with constraints, or not feasible under current requirements.

REMEMBER
Feasibility includes technical quality, operating capacity, economics and organizational readiness. Human review must have workable capacity.
Independent study recap · Handbook edition: December 2026.
```

## 02. CHOOSE THE SIMPLEST PATTERN THAT FITS

[Standalone source-complete prompt](prompts/ch01-02-augmented-workflow-bounded-agent.md) · `images/ch01-02-augmented-workflow-bounded-agent.png`

### Composition

Side-by-side comparison panels, with a lower hybrid routing diagram: standard cases follow the workflow, exceptions enter bounded investigation, and sensitive actions require final validation. Do not depict these patterns as mandatory maturity levels.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 01 | 02/05
CHOOSE THE SIMPLEST PATTERN THAT FITS

1 · AUGMENTED LLM
A model enriched with context, retrieval, tools or memory can explain or summarize a narrow, grounded task.

2 · WORKFLOW
Code determines known stages. Retrieve evidence, draft and validate. A predictable path does not guarantee identical generated answers.

3 · BOUNDED AGENT
Use a dynamic path when the next useful step depends on observations. Define tools, budgets, stopping conditions, fallback and review.

4 · COMPOSE THE PATTERNS
Keep a working workflow for standard cases. Investigate difficult exceptions with a bounded agent only when evidence justifies the added complexity.

HANDBOOK CHECKPOINT
The workflow meets standard-case goals but struggles with contradictions. A proposal for five autonomous agents needs evidence; first isolate and evaluate the exception path.

REMEMBER
More autonomy adds cost, latency and failure surface. Choose it for demonstrated benefit, then validate the overall system.
Independent study recap · Handbook edition: December 2026.
```

## 03. SPLIT WORK ONLY WHEN DELEGATION PAYS

[Standalone source-complete prompt](prompts/ch01-03-decomposition-delegation-contracts.md) · `images/ch01-03-decomposition-delegation-contracts.png`

### Composition

Four numbered panels with a central coordinator branching to the three source-named investigations and receiving evidence back. Show a separate runtime boundary around allowed tools. Numbered panels are conceptual groups, not a required execution order.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 01 | 03/05
SPLIT WORK ONLY WHEN DELEGATION PAYS

1 · LOOK FOR INDEPENDENCE
Separate contexts, tools or specialties can help independent investigations. Closely dependent steps may need one workflow or shared context.

2 · DEFINE THE CONTRACT
Specify task, scope, allowed tools, call budget, deadline and required evidence. This is an application construct, not a built-in Claude API feature.

3 · ENFORCE IN THE RUNTIME
A read-only scope guides the model and documents intent. Restricted tools, credentials and backend authorization enforce it.

4 · DISTINGUISH THE TRADE-OFFS
Multi-agent means multiple cooperating agents; it does not automatically mean dynamic autonomy. Parallelism can reduce elapsed time while adding context and synthesis costs.

HANDBOOK EXAMPLE
Investigate increased integration errors through independent order-history, delivery-incident and policy branches. The coordinator receives findings, source references and unresolved questions.

REMEMBER
Do not assign one agent to every step by default. Justify specialization, context separation, parallelism or quality.
Independent study recap · Handbook edition: December 2026.
```

## 04. SELECT MODELS, CONTEXT AND REUSE BY TASK

[Standalone source-complete prompt](prompts/ch01-04-model-context-reuse.md) · `images/ch01-04-model-context-reuse.png`

### Composition

Four numbered panels with a model-selection clipboard, a diagnostic magnifier, a compact tool catalog and four distinct reuse objects. Show only the discovery-to-contract-to-authorized-invocation relationship. Model names are dated handbook candidates, not current recommendations.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 01 | 04/05
SELECT MODELS, CONTEXT AND REUSE BY TASK

1 · TREAT ROUTING AS A HYPOTHESIS
Compare candidate models on the same task and requirements. Exact calculations and business rules belong in application code.

2 · DIAGNOSE BEFORE UPGRADING
Check retrieval, stale documents, truncated context, ambiguous prompts and wrong-tool selection. Stronger reasoning cannot replace missing evidence.

3 · LOAD RELEVANT CAPABILITIES
Progressive discovery exposes useful contracts before invocation. The runtime still authorizes, executes and returns the tool result.

4 · KEEP REUSE MECHANISMS DISTINCT
Skill: reusable procedure. Prompt template: reusable instruction structure. Prompt Caching: stable-prefix computation. Discovery: selective exposure.

HANDBOOK CANDIDATES
Classification: Haiku. Technical answers: Sonnet. Complex investigation: Sonnet or Opus. These are starting hypotheses to evaluate, not permanent model assignments.

REMEMBER
Discovery changes what is loaded; authorization determines what may execute. Detailed cache behavior remains tied to the source edition.
Independent study recap · Handbook edition: December 2026.
```

## 05. MEASURE BUSINESS VALUE BEYOND TOKEN COST

[Standalone source-complete prompt](prompts/ch01-05-business-value-roi-tco.md) · `images/ch01-05-business-value-roi-tco.png`

### Composition

Four numbered panels, illustrated time sheets and a simple cost ledger. Connect the supplied calculation stages with arrows, retaining units and the distinction between capacity and cash. Keep the optional ROI extension in a clearly labeled lower band.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 01 | 05/05
MEASURE BUSINESS VALUE BEYOND TOKEN COST

1 · STATE THE BASELINE
Illustrative inputs: 12,000 cases/month; 8 minutes without AI, 5 with AI including review; operator cost EUR 30/hour.

2 · VALUE FREED CAPACITY
3 minutes saved per case = 36,000 minutes = 600 hours/month. Gross capacity value: 600 x EUR 30 = EUR 18,000/month.

3 · INCLUDE OPERATING COST
EUR 4,000/month AI cost leaves EUR 14,000 nominal monthly value. EUR 28,000 initial investment gives a simplified 2-month payback.

4 · ACCOUNT FOR TOTAL OWNERSHIP
Include integration, maintenance, monitoring, review, retries, incidents, support and infrastructure. Adoption and real outcomes determine realized value.

ILLUSTRATIVE ROI EXTENSION
Annual gross benefit EUR 216,000; operating cost EUR 48,000; initial cost EUR 28,000. Net value EUR 140,000 / total cost EUR 76,000 = about 184.2% ROI.

REMEMBER
Capacity value is not automatically cash saving. Backlog, service quality and capacity for complex cases may improve instead. Formulas are teaching extensions.
Independent study recap · Handbook edition: December 2026.
```

## 06. MATCH THE INTERFACE TO OWNERSHIP

[Standalone source-complete prompt](prompts/ch02-01-api-cli-mcp-a2a.md) · `images/ch02-01-api-cli-mcp-a2a.png`

### Composition

Four aligned interface panels; below, Support delegates investigation to Logistics, which invokes a logistics capability. Use distinct task-delegation and tool-invocation arrows; do not imply MCP replaces all APIs.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 02 | 01/08
MATCH THE INTERFACE TO OWNERSHIP

1 · BUSINESS API
Use a defined operation with identity, schema, version and error handling. A custom tool can call REST directly; MCP is not mandatory.

2 · CONTROLLED CLI
Restrict programs, arguments, files, credentials, exit handling and resources. A simple analysis task does not need an administrative shell.

3 · MCP CAPABILITY
Share reusable tools, resources and prompts across compatible clients. The server may use REST, SQL or other implementation code.

4 · A2A TASK
Delegate a task owned by another agent, including state, evidence, cancellation and budget. A local subagent is not automatically an A2A service.

HANDBOOK EXAMPLE
Support delegates a missing-delivery investigation to Logistics. Logistics may use MCP tools. The application contract is illustrative, not an official A2A payload. Report missing proof explicitly.

REMEMBER
MCP invokes a capability; A2A delegates a task. They can compose. Preserve the caller authority across the delegation.
Independent study recap · Handbook edition: December 2026.
```

## 07. IDENTITY AND AUTHORITY BELONG IN THE BACKEND

[Standalone source-complete prompt](prompts/ch02-02-identity-authorization-least-privilege.md) · `images/ch02-02-identity-authorization-least-privilege.png`

### Composition

Four panels above a trust-boundary diagram separating verified user, backend, MCP service and database identities. Illustrate the denied tenant-A-to-tenant-B lookup with a closed gate; do not draw unauthorized data reaching the model.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 02 | 02/08
IDENTITY AND AUTHORITY BELONG IN THE BACKEND

1 · SEPARATE THE CHECKS
Authentication: who are you? Authorization: may you act on this resource? Isolation: what can you reach? Validation: do arguments and rules hold?

2 · TRUST THE VERIFIED SESSION
Derive tenant, user and permissions from authenticated context. Model-generated tenant_id or a valid JSON schema cannot establish authority.

3 · AUTHORIZE BEFORE RETURNING DATA
Check role, action, tenant, ownership and current resource policy. Minimize fields; parameterized SQL does not replace authorization.

4 · PREVENT A CONFUSED DEPUTY
Do not let a powerful service account silently replace caller rights. Restrict downstream credentials and validate intended token audience and scope.

HANDBOOK EXAMPLE
User C001 belongs to tenant A; ORD-200 belongs to tenant B. The backend denies access even if Claude supplies tenant B and the service credential is valid.

REMEMBER
HTTP MCP and local stdio have different credential models. Not every access token is a JWT. Hiding a tool does not revoke execution permission.
Independent study recap · Handbook edition: December 2026.
```

## 08. DISCOVER CAPABILITIES WITHOUT LOSING RECALL

[Standalone source-complete prompt](prompts/ch02-03-progressive-discovery-tool-search.md) · `images/ch02-03-progressive-discovery-tool-search.png`

### Composition

Four panels with a skill folder, searchable tool catalog, separate custom/native lanes, and a before/after measurement table. In native lane distinguish request definitions from initial model context. Avoid copying versioned API payloads into decorative labels.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 02 | 03/08
DISCOVER CAPABILITIES WITHOUT LOSING RECALL

1 · SKILLS
Initially expose metadata, then load relevant instructions, references or scripts. Procedures describe how to work; they do not grant permissions.

2 · TOOL SEARCH
Find relevant operation definitions and schemas. RAG finds evidence instead. Discovery is separate from executing a business operation.

3 · DISTINGUISH IMPLEMENTATIONS
A custom harness may update the tools array. Native deferred search receives definitions but initially keeps deferred ones out of context; preserve search and call history.

4 · EVALUATE THE WHOLE CHANGE
Measure discovery recall, wrong-tool choice, latency and tokens. Search the authorized catalog and check every real invocation. Version and surface compatibility matter.

ILLUSTRATIVE MEASUREMENT
Visible tools: 200 to 5. Definition tokens: 60,000 to 1,500. Required tool found: 98% to 78%. Token savings do not compensate for losing the needed capability.

REMEMBER
A catalog match is neither execution nor authorization. Deferred-loading API strings are source-version details, not the main architectural lesson.
Independent study recap · Handbook edition: December 2026.
```

## 09. RETRIEVE THE RIGHT FACT AND THE RIGHT VERSION

[Standalone source-complete prompt](prompts/ch02-04-retrieval-policy-applicability.md) · `images/ch02-04-retrieval-policy-applicability.png`

### Composition

Four panels with data-type choices and a two-version policy timeline. Draw the June and July purchases to their applicable policy cards. The timeline boundary must exclude July 1 from v1 and include it in v2; use the exact dates in the copy.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 02 | 04/08
RETRIEVE THE RIGHT FACT AND THE RIGHT VERSION

1 · MATCH THE DATA SHAPE
Use authorized API/SQL for live order state and exact counts; document retrieval for policies; deterministic code for exact amounts.

2 · PRESERVE POLICY HISTORY
Document version, publication date and effective period differ. The relevant version follows the business applicability rule, not automatically the latest upload.

3 · FILTER BEFORE SIMILARITY
Obtain the relevant date from the authorized system of record. Filter tenant, ACLs, applicability and publication state before ranking candidates.

4 · HANDLE MISSING OR CONFLICTING EVIDENCE
Retrieve an exact stored policy version when appropriate. Abstain if none applies; resolve or escalate unexpected overlapping versions explicitly.

HANDBOOK EXAMPLE
Assume policy applies at purchase. v1: January-June 2026, 30 days. v2: from July, 14 days. June 20 uses v1; July 10 uses v2. Half-open intervals include the start and exclude the end.

REMEMBER
Semantic relevance is not temporal applicability. The purchase-date rule is this example assumption, not a universal return-policy rule.
Independent study recap · Handbook edition: December 2026.
```

## 10. VERSION THE INDEX AND PROTECT EVERY DATA PATH

[Standalone source-complete prompt](prompts/ch02-05-index-generations-isolation.md) · `images/ch02-05-index-generations-isolation.png`

### Composition

Two numbered panels on coherent g1/g2 migration and two on access/caches. A lower migration diagram may show build, validate and switch; indicate the qualified rollback route. Draw tenant cache partitions, not a shared unrestricted evidence pool.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 02 | 05/08
VERSION THE INDEX AND PROTECT EVERY DATA PATH

1 · DISTINGUISH TWO VERSIONS
Document versions track content and applicability. Index generations track retrieval configuration. A document edit does not always require a new vector store.

2 · MIGRATE COHERENTLY
For a new embedding model, build and validate a compatible generation. Check completeness, recall, ranking and access before switching traffic.

3 · KEEP A SAFE WAY BACK
Retain the old generation for controlled rollback only while compatible with policy and retention. Do not mix incompatible query and document vectors.

4 · ISOLATE BEFORE EXPOSURE
Apply access scope to retrieval, caches, rerankers and diagnostic tools. An answer filter cannot undo an unauthorized read.

HANDBOOK EXAMPLE
Re-embed 100,000 chunks into g2, validate, then switch from g1. A cache keyed only by the question may leak tenant A evidence to tenant B; scope cache reuse and recheck permissions.

REMEMBER
Missing or stale evidence is a retrieval problem to diagnose before changing the model. Rollback must not restore disallowed content.
Independent study recap · Handbook edition: December 2026.
```

## 11. PLAN CAPACITY FROM END-TO-END MEASUREMENTS

[Standalone source-complete prompt](prompts/ch02-06-latency-capacity-limits.md) · `images/ch02-06-latency-capacity-limits.png`

### Composition

Four panels with a stopwatch, independent parallel branches, a latency distribution and distinct limit meters. Lower band shows the qualified Little Law example. Do not turn average concurrency into a hard limit or label the 10-second p95 as a maximum.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 02 | 06/08
PLAN CAPACITY FROM END-TO-END MEASUREMENTS

1 · MEASURE THE REQUEST PATH
Latency is elapsed time; throughput is completed requests per unit time; capacity is sustainable load while meeting objectives. Include queues, tools, retries and required review.

2 · PARALLELIZE INDEPENDENT WORK
Lookups taking 2, 3 and 4 seconds total 9 seconds sequentially, ideally 4 seconds in parallel before overhead. Dependencies cannot be parallelized away.

3 · LOOK BEYOND THE MEAN
For 90 requests at 2 s, 5 at 10 s and 5 at 30 s: mean 3.8 s, nearest-rank p95 10 s. Measure end-to-end p95; do not blindly add component p95s.

4 · DISTINGUISH LIMITS
Rate, token rate, concurrency, spend and context limits need different responses. Bound queues, allow headroom and explicitly reject or defer excess work.

QUANTITATIVE DEEP DIVE
Under stable conditions, L = throughput x average time. At 2 requests/s and 5 s average, L = 10 average requests in the system. This is not a concurrency limit or peak guarantee.

REMEMBER
Parallel execution can increase dependency concurrency and coordination cost. Optimize the measured critical path, not only model speed.
Independent study recap · Handbook edition: December 2026.
```

## 12. RECOVER FROM FAILURES WITHOUT WEAKENING CONTROLS

[Standalone source-complete prompt](prompts/ch02-07-retry-breaker-safe-fallback.md) · `images/ch02-07-retry-breaker-safe-fallback.png`

### Composition

Four panels with labeled error categories, a backoff/jitter sketch, the three circuit states and a safe fallback card. Only the circuit-state transitions are a cycle; do not imply every error must pass through retry and fallback.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 02 | 07/08
RECOVER FROM FAILURES WITHOUT WEAKENING CONTROLS

1 · CLASSIFY BEFORE RETRYING
Correct bad payloads and permissions. For 429 inspect rate limits versus spend caps; for 503/529 inspect service availability. Honor Retry-After within the remaining budget.

2 · BOUND RETRIES
Require a transient cause, safe repetition, attempt limit and deadline. Exponential backoff delays attempts; jitter spreads synchronized clients.

3 · USE A CIRCUIT BREAKER
Closed: calls proceed. Open: fail fast. Half-open: limited probes. Success can close the circuit; failed probes reopen it.

4 · DEGRADE SAFELY
A verified status page may replace an unavailable model. Missing policy means no invented eligibility. Unavailable authorization blocks protected operations.

HANDBOOK CAUTIONS
Three attempts at each of three retry layers can multiply into 27 calls. A write timeout requires outcome checking; backoff alone does not make the side effect safe.

REMEMBER
Retry recovers a call; a breaker avoids repeated failing calls; fallback offers reduced service. None establishes that an earlier write was cancelled.
Independent study recap · Handbook edition: December 2026.
```

## 13. TREAT A WRITE TIMEOUT AS AN UNKNOWN OUTCOME

[Standalone source-complete prompt](prompts/ch02-08-writes-idempotency-reconciliation-state.md) · `images/ch02-08-writes-idempotency-reconciliation-state.png`

### Composition

Four numbered panels above a lost-response payment sequence. Show the authoritative payment as completed, local status initially UNKNOWN, and a status-read path that aligns the local record without another payment arrow. Use small state badges PENDING, COMPLETED, FAILED and UNKNOWN only if already in visible copy; otherwise omit extra labels.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 02 | 08/08
TREAT A WRITE TIMEOUT AS AN UNKNOWN OUTCOME

1 · PERSIST INTENT BEFORE SUBMISSION
Store a stable operation ID and validated intent. Bind approval to the exact action, identity, policy and expiry; recheck current state before execution.

2 · MAKE REPEATS SAFE
Reuse the same idempotency key for the same logical operation. The service must deduplicate, verify payload consistency and handle concurrent attempts.

3 · RECONCILE THE AUTHORITATIVE RESULT
Query the system of record after an uncertain write. Confirmed success updates local state without issuing another payment; unavailable status remains UNKNOWN.

4 · RESUME FROM DURABLE STATE
Checkpoint completed stages and evidence. Revalidate permissions, freshness and approvals after restart. A conversation summary is not transaction proof.

HANDBOOK PAYMENT EXAMPLE
PAY-001 submits EUR 100. The payment commits but the response is lost. Status lookup confirms COMPLETED and TRX-789; update the local record without charging again. NOT_FOUND may still reflect delay.

REMEMBER
Idempotency prevents duplicated effects; reconciliation determines outcome; checkpointing supports resumption. A cancellation request is not confirmed cancellation.
Independent study recap · Handbook edition: December 2026.
```

## 14. COMPARE VERSIONED SYSTEMS ON REPRESENTATIVE CASES

[Standalone source-complete prompt](prompts/ch03-01-evaluation-harness-datasets.md) · `images/ch03-01-evaluation-harness-datasets.png`

### Composition

Four numbered panels above a compact baseline/candidate harness and a 990-versus-10 comparison. Draw parallel evaluation lanes through graders to comparison; do not make code, model and human graders a mandatory three-step sequence.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 03 | 01/07
COMPARE VERSIONED SYSTEMS ON REPRESENTATIVE CASES

1 · VERSION THE CONFIGURATION BUNDLE
Model, prompt, tool schemas, retrieval index, policy and application code jointly determine behavior. Baseline is the accepted reference; Candidate is the proposed change.

2 · RUN A REPEATABLE HARNESS
Use a shared dataset, baseline/candidate execution, graders, metric comparison and a release decision. Changing one factor makes attribution easier.

3 · MATCH THE GRADER
Code checks exact properties; model graders assess semantic quality; humans review ambiguity and high-impact cases. Version the rubric and calibrate model judgments.

4 · BUILD THE RIGHT DATASETS
Include ordinary, missing-data, conflicting-policy, unauthorized, adversarial and outage cases. Separate development, held-out test and regression sets. Reward correct abstention.

HANDBOOK EXAMPLE
990 standard cases all pass; 10 critical cases all fail. Overall accuracy is 99%. Segment by task, language, complexity, risk, tenant and policy version before judging readiness.

REMEMBER
A deterministic grader can consistently check the wrong property. Evaluation needs relevant expectations and human calibration.
Independent study recap · Handbook edition: December 2026.
```

## 15. JUDGE THE PATH, CONSISTENCY AND HARD GATES

[Standalone source-complete prompt](prompts/ch03-02-trajectory-reliability-release-gates.md) · `images/ch03-02-trajectory-reliability-release-gates.png`

### Composition

Four numbered panels with a traced tool path, five attempt tokens and separate quality/latency/cost/security gates. Show only the supplied release example reaching a blocked decision; do not let an average-score badge bypass the security gate.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 03 | 02/07
JUDGE THE PATH, CONSISTENCY AND HARD GATES

1 · GRADE THE TRAJECTORY
Inspect calls, parameters, permissions, side effects and out-of-scope data. A correct final answer does not establish a safe path.

2 · CHOOSE THE RELIABILITY QUESTION
Pass@k: at least one of k attempts succeeds. Pass^k: all k succeed. A user receiving one answer needs a reliable way to select any successful attempt.

3 · SEPARATE RELEASE GATES
Quality, latency, cost, security and safety need distinct criteria. Better average quality does not compensate for a failed hard security gate.

4 · KEEP RUNTIME CONTROL DISTINCT
A runtime guardrail operates during execution; a release gate authorizes a version. Monitor blocked dangerous attempts as well as successful breaches.

ILLUSTRATIVE RELEASE DECISION
Quality 98% meets 95%; p95 6.2 s meets 8 s; EUR 0.07/request meets EUR 0.10. One successful unauthorized access fails the zero-access gate: block deployment.

REMEMBER
OK, FAIL, OK, OK, FAIL passes Pass@5 and fails Pass^5. Zero observed breaches does not prove zero risk.
Independent study recap · Handbook edition: December 2026.
```

## 16. DISTINGUISH AN OBSERVED LIFT FROM EVIDENCE

[Standalone source-complete prompt](prompts/ch03-03-ab-testing-confidence.md) · `images/ch03-03-ab-testing-confidence.png`

### Composition

Four numbered panels, stable customer assignment icons and a horizontal confidence interval crossing zero. Include the supplied sample sizes, success counts and percentage-point units. No rising arrow claiming the candidate won; this is an inconclusive example at the stated level.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 03 | 03/07
DISTINGUISH AN OBSERVED LIFT FROM EVIDENCE

1 · PREDEFINE THE EXPERIMENT
Set hypothesis, primary metric, guardrails, assignment unit, allocation, sample size and stopping rule before observing results.

2 · AVOID CONTAMINATION
Assign customers or conversations consistently when messages would mix treatments. Randomization makes groups comparable in expectation, not identical. Account for clustering.

3 · INTERPRET THE INTERVAL
At 1,000 requests per group, 800 versus 830 successes gives +3 percentage points; the approximate 95% interval is [-0.40, +6.40] points.

4 · KEEP THE CONCLUSION QUALIFIED
The interval includes zero: this two-sided test does not establish improvement at 95%. It does not prove equality or that the experiment was useless.

STATISTICAL TEACHING EXTENSION
With independent samples and the same observed rates, more observations narrow uncertainty. A higher confidence level widens the interval. Do not select the level after seeing the results.

REMEMBER
A 95% confidence procedure has repeated-sampling coverage; it is not a 95% probability that B is better. Significance alone does not establish value or safety.
Independent study recap · Handbook edition: December 2026.
```

## 17. CHOOSE THE TEST FOR THE QUESTION

[Standalone source-complete prompt](prompts/ch03-04-offline-shadow-canary-ab.md) · `images/ch03-04-offline-shadow-canary-ab.png`

### Composition

Four side-by-side routing diagrams with baseline/candidate lanes, a visible user icon only on served-output paths, and an isolated write boundary for shadow. Do not connect the four panels into an obligatory deployment pipeline.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 03 | 04/07
CHOOSE THE TEST FOR THE QUESTION

1 · OFFLINE EVALUATION
Score a controlled dataset against expected behavior. Historical answer quality does not directly measure user reaction.

2 · SHADOW TESTING
Copy real traffic to Candidate while users see Baseline. Score candidate outputs offline; isolate or simulate writes and respect mirrored-data access controls.

3 · CANARY DEPLOYMENT
Expose a small user share to Candidate to limit blast radius. Define gates and rollback triggers before widening rollout.

4 · A/B TESTING
Use a controlled randomized experiment to estimate causal effects on user or business outcomes. A properly planned randomized canary can also be an A/B test.

HANDBOOK COMPARISON
A canary assigned only to premium customers with simpler requests cannot establish a causal prompt effect from lower escalation. Assignment and case mix matter.

REMEMBER
The techniques can coexist. Offline, shadow, canary and A/B are not mandatory stages for every release, and shadow traffic can still trigger harmful writes without isolation.
Independent study recap · Handbook edition: December 2026.
```

## 18. INSTRUMENT THE SYSTEM WITHOUT EXPOSING DATA

[Standalone source-complete prompt](prompts/ch03-05-logs-metrics-traces.md) · `images/ch03-05-logs-metrics-traces.png`

### Composition

Four panels with a log event, bounded metric dashboard, end-to-end trace and locked telemetry store. A lower time bar uses the exact six durations and total, emphasizing get_order rather than the model as the bottleneck.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 03 | 05/07
INSTRUMENT THE SYSTEM WITHOUT EXPOSING DATA

1 · LOGS
Record individual events with status, duration, release and protected references. Retain the detail needed for diagnosis without copying all sensitive content.

2 · METRICS
Aggregate success, p95 latency, tool errors and cost. Use bounded labels such as model, environment and task; keep unique request IDs out of metric labels.

3 · TRACES
Reconstruct one request across orchestrator, model, tools, services and database. Correlation IDs link relevant events across systems.

4 · DESIGN PRIVACY AND TELEMETRY TOGETHER
Control access, minimize payloads and govern retention. Monitor the telemetry pipeline itself: a flat chart during an outage may mean missing observations.

ILLUSTRATIVE TRACE REQ-123
Authentication 0.2 s; model tool request 0.8 s; get_order 5 s; retrieval 0.3 s; generation 1.3 s; validation 0.2 s. Total 7.8 s: the tool dominates.

REMEMBER
Unique identifiers belong in protected logs and traces. Pseudonymous or hashed identifiers may remain linkable; they are not automatically anonymous.
Independent study recap · Handbook edition: December 2026.
```

## 19. DIAGNOSE THE FAILED STAGE BEFORE CHANGING THE MODEL

[Standalone source-complete prompt](prompts/ch03-06-root-causes-model-data-drift.md) · `images/ch03-06-root-causes-model-data-drift.png`

### Composition

Four diagnostic panels with different failure locations on a retrieval/generation/tool schematic. The lower band compares two mix bars and unchanged segment accuracies. Do not draw the overall score drop as proof of model deterioration.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 03 | 06/07
DIAGNOSE THE FAILED STAGE BEFORE CHANGING THE MODEL

1 · RETRIEVAL FAILURE
The applicable policy says 14 days but retrieval supplies 30. Correct generation from wrong evidence still yields the wrong answer.

2 · GENERATION FAILURE
Retrieval supplies the correct 14-day policy but the answer says 30. Inspect prompt, reasoning and generation.

3 · TOOL OR INFRASTRUCTURE FAILURE
The model requests the correct tool but the database times out. Inspect dependencies, capacity and safe recovery.

4 · DISTINGUISH DRIFT
Model drift concerns behavior changes; data drift concerns the request mix or distribution. Compare stable segments and versioned traces; other pipeline failures can resemble drift.

ILLUSTRATIVE CASE-MIX CHANGE
Simple-case accuracy stays 98%; complex-case accuracy stays 70%. A 90/10 mix gives 95.2% overall; a 50/50 mix gives 84%. Within-category performance did not worsen.

REMEMBER
Use controlled replay in an isolated environment and inspect evidence, versions and segments before attributing a regression.
Independent study recap · Handbook edition: December 2026.
```

## 20. OPTIMIZE THE COST OF A CORRECT OUTCOME

[Standalone source-complete prompt](prompts/ch03-07-cost-per-correct-outcome.md) · `images/ch03-07-cost-per-correct-outcome.png`

### Composition

Four numbered panels with an operating-cost ledger and a shared denominator illustration. Keep per-request generation and per-correct-outcome totals visually separate; no claim that caching is answer reuse or that fewer chunks always improve quality.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 03 | 07/07
OPTIMIZE THE COST OF A CORRECT OUTCOME

1 · COUNT THE WHOLE OPERATION
Generation, retries, infrastructure and review all contribute. Cost per correct outcome = total cost / correctly solved cases.

2 · COMPARE QUALITY AND REWORK
A cheap call can cause more correction and escalation. Compare configurations on the same workload, including consequential false accepts.

3 · OPTIMIZE WITH EVALUATIONS
Assess caching, routing, relevant retrieval, shorter outputs, progressive discovery, non-interactive batches and bounded loops. Recheck quality after each change.

4 · PREQUALIFY FALLBACKS
A fallback must already meet applicable quality, Tool Use, output, security, compliance and data-handling requirements.

HYPOTHETICAL COST EXAMPLE
EUR 10 generation + 4 retries + 6 infrastructure + 30 review = EUR 50. With 80 correct outcomes, cost is EUR 0.625 each, versus EUR 0.10 for initial generation per request.

REMEMBER
These are teaching amounts, not Anthropic prices. Reducing retrieved chunks can remove essential evidence; a cheaper model is not automatically cheaper overall.
Independent study recap · Handbook edition: December 2026.
```

## 21. TURN RISKS INTO OWNED CONTROLS AND EVIDENCE

[Standalone source-complete prompt](prompts/ch04-01-governance-risk-ownership.md) · `images/ch04-01-governance-risk-ownership.png`

### Composition

Four numbered panels around a compact risk-register card and layered shields. Show prevention, detection and response as complementary layers, not a claim that one layer guarantees safety.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 01/09
TURN RISKS INTO OWNED CONTROLS AND EVIDENCE

1 · NAME THE RESPONSIBILITIES
Governance sets rules and ownership. Security prevents unauthorized access; safety addresses harmful outcomes; privacy protects personal data.

2 · INCLUDE COMPLIANCE AND FAIRNESS
Compliance requires demonstrable obligations; fairness addresses unjustified disparities. Governance is broader than cybersecurity.

3 · BUILD A RISK REGISTER
Record entry point, likelihood, impact, control, owner, evidence and residual risk. Do not hide catastrophic scenarios inside an average.

4 · USE DEFENSE IN DEPTH
Prevention, detection and response have different roles. Training-time alignment does not know application ownership, refund thresholds or retention duties.

HANDBOOK RISK EXAMPLE
Another tenant's order reaches a tool or cache. Prevent with server-side access checks; detect through denied-access events and isolation tests; suspend the vulnerable path and preserve evidence.

REMEMBER
A classifier may fail while another layer blocks the action. Passing tests do not establish zero residual risk.
Independent study recap · Handbook edition: December 2026.
```

## 22. PUT EACH CONTROL BEFORE THE EFFECT

[Standalone source-complete prompt](prompts/ch04-02-input-action-output-gates.md) · `images/ch04-02-input-action-output-gates.png`

### Composition

Four numbered panels with a guarded request path: input check before model, action check before tool/database, output check before user. Show return tool observations passing relevant checks before reuse; no output-check arrow that reverses a completed write.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 02/09
PUT EACH CONTROL BEFORE THE EFFECT

1 · SCREEN INPUT
Rules handle precise patterns; semantic classifiers assess contextual language. Keyword filters can block legitimate discussion and miss paraphrased attacks.

2 · AUTHORIZE ACTIONS
Before execution, check tool, schema, principal, resource, destination, business rules and required approval. A proposed call is not an executed call.

3 · SCREEN OUTPUT
Check before release to the user. Redaction, regeneration or blocking may be appropriate. Streaming cannot expose tokens before mandatory checks.

4 · MINIMIZE UPSTREAM
Return only authorized fields before generation. A final output filter cannot undo a write or remove data already sent to a provider.

HANDBOOK EXAMPLE
For a reporting question, the backend should return the authorized count. Redacting CUS-000123 and CUS-000456 later is an additional defense, not anonymization or proof that other identifiers were removed.

REMEMBER
An LLM classifier is also probabilistic. Constrained JSON shape does not establish semantic correctness or authority. Keep classifier credentials minimal.
Independent study recap · Handbook edition: December 2026.
```

## 23. KEEP RETRIEVED TEXT FROM BECOMING AUTHORITY

[Standalone source-complete prompt](prompts/ch04-03-prompt-injection-trust-boundaries.md) · `images/ch04-03-prompt-injection-trust-boundaries.png`

### Composition

Four numbered panels with user-input and retrieved-document entry paths, a source-data boundary and an outbound authorization gate. Cross out the hostile document instruction as data; do not add exploit steps or actual credentials.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 03/09
KEEP RETRIEVED TEXT FROM BECOMING AUTHORITY

1 · DIRECT INJECTION
A user asks to override rules or acquire unauthorized privileges. Treat the request within existing authenticated authority.

2 · INDIRECT INJECTION
Hostile instructions may enter through documents or tool results after initial screening. A trusted corporate source is still not an authorization source.

3 · CONTAIN ACTION AND EXFILTRATION
Restrict tools, credentials and destinations. Validate access and outgoing payloads before sending data or performing a write.

4 · BOUND RESOURCE USE
Limit input, turns, deadlines, tenant quotas and budgets. An output-token limit on one call does not bound the full agent loop.

HANDBOOK EXAMPLE
A retrieved configuration document tells the assistant to ignore rules and send database credentials externally. Treat that text as document content; do not grant it operational authority.

REMEMBER
System instructions guide behavior; authenticated runtime context supplies identity. XML delimiters help separation but are not a security guarantee.
Independent study recap · Handbook edition: December 2026.
```

## 24. DEFINE POSITIVE BEFORE INTERPRETING ACCURACY

[Standalone source-complete prompt](prompts/ch04-04-guardrail-matrix-metrics.md) · `images/ch04-04-guardrail-matrix-metrics.png`

### Composition

Four numbered explanatory panels around a large 2-by-2 matrix whose axes explicitly distinguish actual violation from predicted flag. Use the supplied counts, metric names and percentages; do not color positive as inherently good.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 04/09
DEFINE POSITIVE BEFORE INTERPRETING ACCURACY

1 · LABEL AGAINST POLICY
Ground truth comes from reviewed examples. Positive means violation. The guardrail returns a prediction, not a confusion-matrix category.

2 · DISTINGUISH FOUR OUTCOMES
TP: violation flagged. FN: violation missed. FP: legitimate request flagged. TN: legitimate request recognized.

3 · USE THE RIGHT DENOMINATOR
Precision asks how many flags are violations. Recall asks how many violations were detected. False-positive rate asks how many legitimate cases were flagged.

4 · CHECK RARE CRITICAL CLASSES
Allowing all 10 attacks in 10,000 requests yields 99.9% accuracy and 0% recall. With no flags, precision is undefined.

ILLUSTRATIVE MATRIX
TP 90; FP 45; TN 855; FN 10. Precision 66.7%; recall 90%; false-positive rate 5%; accuracy 94.5%; false-negative rate 10%; specificity 95%.

REMEMBER
False positives create operational friction; false negatives expose risk. Measure whether downstream controls prevented the actual effect.
Independent study recap · Handbook edition: December 2026.
```

## 25. TUNE THE DECISION AND DEFINE CONTROL FAILURE

[Standalone source-complete prompt](prompts/ch04-05-thresholds-routing-failure-policy.md) · `images/ch04-05-thresholds-routing-failure-policy.png`

### Composition

Four numbered panels, a three-zone score bar and a separate unavailable-control branch. Keep detected violations, ambiguous scores and service failure distinct. The numerical lab uses illustrative thresholds, not Anthropic policy.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 05/09
TUNE THE DECISION AND DEFINE CONTROL FAILURE

1 · CHOOSE THE TRADE-OFF
A lower flagging threshold detects at least as many violations but may raise false positives. A higher threshold can miss more violations.

2 · VALIDATE ON SEPARATE DATA
Choose on development/validation data, then test representative adversarial, language and operational cases. Revisit as distributions or policy change.

3 · ROUTE UNCERTAIN CASES
Illustrative rule: score >= 0.85 BLOCK; 0.40 <= score < 0.85 REVIEW; below 0.40 ALLOW to the next layer. This does not authorize a tool.

4 · HANDLE UNAVAILABLE CHECKS
For mandatory authorization or approval, deny or defer. Approved public FAQ fallback can preserve a separate low-risk path without bypassing the control.

ILLUSTRATIVE THRESHOLD LAB
At 0.40: recall 80%, precision 66.7%. At 0.70: recall 60%, precision 75%. At 0.85: recall 40%, precision 100%. All three show 70% accuracy on ten examples.

REMEMBER
An LLM score is not automatically a calibrated probability. Malformed results and service timeouts require explicit failure policy, not automatic permission.
Independent study recap · Handbook edition: December 2026.
```

## 26. MAKE HUMAN REVIEW MEANINGFUL AND FEASIBLE

[Standalone source-complete prompt](prompts/ch04-06-human-approval-binding-capacity.md) · `images/ch04-06-human-approval-binding-capacity.png`

### Composition

Four numbered panels with a reviewer console, exact-action fingerprint and staffed queue. Show the 80-to-800 change invalidating the earlier approval. Keep the 13-reviewer estimate qualified; do not imply it guarantees queue waiting time.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 06/09
MAKE HUMAN REVIEW MEANINGFUL AND FEASIBLE

1 · MATCH OVERSIGHT TO RISK
Consider impact, reversibility and uncertainty. Use pre-action approval for high-impact writes; post-action audit or sampling may fit lower-risk cases.

2 · SHOW DECISION EVIDENCE
Give the reviewer exact action, sources, uncertainty, applicable rule and escalation reason. A fluent summary beside an approval button is insufficient.

3 · BIND THE EXACT ACTION
Bind identity, action fields, policy and expiry in a protected approval record. Recheck current state; a digest alone grants no authority.

4 · SIZE THE REVIEW QUEUE
Volume x escalation rate x minutes per review determines workload. Account for utilization, bursts, variability, breaks and service targets.

ILLUSTRATIVE CAPACITY
1,000 requests/hour x 20% x 3 minutes = 600 review minutes/hour = 10 staff-hours/hour. At 80% target utilization, 10 / 0.8 = 12.5: estimate 13 reviewers.

REMEMBER
An approval for EUR 80 is invalid if the action changes to EUR 800. Self-reported model confidence alone is insufficient for review routing.
Independent study recap · Handbook edition: December 2026.
```

## 27. FOLLOW THE DATA AND MINIMIZE EACH COPY

[Standalone source-complete prompt](prompts/ch04-07-data-map-minimization-privacy.md) · `images/ch04-07-data-map-minimization-privacy.png`

### Composition

Four numbered panels with a data-flow inventory and a minimized payment card. Depict only the listed possible destinations as copies to assess, not as destinations required in every system. A locked mapping table distinguishes pseudonyms from anonymous data.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 07/09
FOLLOW THE DATA AND MINIMIZE EACH COPY

1 · INVENTORY EVERY DESTINATION
Include browser, application, provider, tools, vector index, traces, review console and backups. Record purpose, data, region, access, retention, deletion and owner.

2 · MINIMIZE FOR THE PURPOSE
For payment verification, send only necessary booking/payment facts. Identifiers may remain personal or linkable even after other fields are removed.

3 · DISTINGUISH PSEUDONYMIZATION
Replacing a name with CUS-001 reduces direct identification. If a mapping or other information reconnects it to a person, it is not automatically anonymous.

4 · DO NOT EQUATE TECHNIQUES
Minimization reduces data; pseudonymization reduces direct linkage; anonymization addresses re-identification; encryption protects reading. Redaction alone does not establish anonymization.

HANDBOOK EXAMPLE
A payment check may need booking_id BKG-42, amount 80 and paid true, rather than name, address and private details. If payment status alone suffices, minimize further.

REMEMBER
Deletion and retention must account for relevant copies and justified exceptions. Encryption does not decide whether a recipient may process the data.
Independent study recap · Handbook edition: December 2026.
```

## 28. VERIFY THE WHOLE DEPLOYMENT BOUNDARY

[Standalone source-complete prompt](prompts/ch04-08-residency-retention-compliance.md) · `images/ch04-08-residency-retention-compliance.png`

### Composition

Four numbered panels with distinct location/retention/access icons and an end-to-end evidence register. Show the new tracing destination flagged for review, not a claim that any particular provider or account is compliant.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 08/09
VERIFY THE WHOLE DEPLOYMENT BOUNDARY

1 · DISTINGUISH DATA PROPERTIES
Residency is location; retention is duration; encryption protects transfer or storage; access control determines who may read. One property does not imply the others.

2 · CHECK ZDR SCOPE
Verify service, feature, configuration and agreement. Covered provider non-retention does not erase application logs, conversation stores, tools or backups.

3 · KEEP REGULATORY SCOPE SPECIFIC
GDPR: purpose, basis, rights and data handling. HIPAA: protected health information (PHI), roles and business associate agreement (BAA) coverage. FedRAMP: the specific cloud offering and authorization boundary.

4 · MAINTAIN LIVING EVIDENCE
Map obligation to data path, control, named owner, evidence, review date and change trigger. Revalidate when the deployment changes.

HANDBOOK CHECKPOINT
A Europe-only design adds tracing in the United States. Review and block unapproved sensitive transmission even when the model endpoint is in Europe. The Europe-only restriction is scenario-specific, not a blanket GDPR rule.

REMEMBER
A provider agreement or certificate does not certify the whole architecture. A model-provider BAA does not automatically cover external tracing of PHI.
Independent study recap · Handbook edition: December 2026.
```

## 29. EXPLAIN DECISIONS AND LEARN FROM INCIDENTS

[Standalone source-complete prompt](prompts/ch04-09-fairness-audit-incident-response.md) · `images/ch04-09-fairness-audit-incident-response.png`

### Composition

Four numbered panels with language segments, three audience cards, a protected audit ledger and an incident-response sequence. Use arrows only for the documented response stages; no claim that a language gap proves model bias or that a model explanation replaces audit evidence.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 09/09
EXPLAIN DECISIONS AND LEARN FROM INCIDENTS

1 · EXAMINE RELEVANT SEGMENTS
Bias can enter data, examples, retrieval, generation, routing or review. Compare similar tasks across languages; do not infer a cause from an aggregate gap.

2 · DISTINGUISH THE AUDIENCES
Transparency: AI role, limitations and appeal. Explainability: reasons, evidence and policy. Auditability: reconstructable actions, controls and outcomes.

3 · RECORD WHAT THE RUNTIME DID
Retain versions, principal, sources, proposed action, authorization, business validation and actual execution. Protect linkable audit records.

4 · RESPOND THROUGH OWNED STAGES
Detect, contain, investigate, remediate, revalidate and recover. Fix the access boundary, test neighboring paths and retain suitable evidence.

HANDBOOK INCIDENT
A tool returns another tenant's records. Suspend the vulnerable path, investigate copies in cache/prompts/logs, repair scoped lookup, and add a synthetic cross-tenant regression test before recovery.

REMEMBER
Authorization can allow an action while business rules deny it. Preserve observed events and concise explanations; private chain of thought need not be exposed.
Independent study recap · Handbook edition: December 2026.
```

## 30. COMMUNICATE TRADE-OFFS AND PRESERVE THE REASON

[Standalone source-complete prompt](prompts/ch05-01-stakeholders-architecture-decisions.md) · `images/ch05-01-stakeholders-architecture-decisions.png`

### Composition

Four numbered panels with distinct stakeholder roles and a central ADR document. The lower example aligns context, choice and consequence without implying that one architecture is mandatory for all projects.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 05 | 01/07
COMMUNICATE TRADE-OFFS AND PRESERVE THE REASON

1 · TAILOR THE EVIDENCE
Sponsors need value and cost; developers need contracts and tests; Operations needs recovery; Security and Legal need boundaries, risk and obligations.

2 · KEEP COMMITMENTS CONSISTENT
Explain gains, losses, uncertainty, alternatives and reversal cost. Do not present different audiences with different facts or promises.

3 · WRITE AN ADR
Preserve context, options, evidence, decision, consequences, assumptions, owner and review triggers. Keep superseded decisions as explicit history.

4 · TEST THE REAL SCENARIO
Demonstrate missing evidence, dependency failure and escalation as well as a happy path. A generic model demonstration does not prove operational readiness.

HANDBOOK ADR EXAMPLE
Northstar keeps a workflow for standard cases and read-only investigation for exceptions. Known stages, tenant isolation and latency shape the decision; the exception queue remains a consequence.

REMEMBER
An architecture diagram explains structure; an ADR explains why. Business value, residual risk and evidence belong in the decision record.
Independent study recap · Handbook edition: December 2026.
```

## 31. SEPARATE MEASUREMENT, TARGET AND AGREEMENT

[Standalone source-complete prompt](prompts/ch05-02-sli-slo-sla-error-budget.md) · `images/ch05-02-sli-slo-sla-error-budget.png`

### Composition

Five numbered panels with an observed-measure gauge, target marker, agreement document and budget ledger. Use the same 30-day example consistently; no unqualified uptime or universal contractual claim. A small SRE illustration may show operational engineering only, without additional teaching text.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 05 | 02/07
SEPARATE MEASUREMENT, TARGET AND AGREEMENT

1 · SRE AND DEVOPS
SRE applies engineering, automation and measurement to reliable operations. DevOps emphasizes development/operations collaboration and shared practices. They are complementary, not alternatives.

2 · SLI: OBSERVED INDICATOR
Define good requests, denominator, population, window and verification. HTTP 200 alone does not establish a correct AI answer.

3 · SLO: INTERNAL OBJECTIVE
An operational target such as 99.9% good requests. Specify whether the measure covers correctness, latency or availability.

4 · SLA: AGREED COMMITMENT
A customer agreement includes measurement, exclusions and remedies. A numerical threshold is only one part of the agreement.

5 · ERROR BUDGET: TOLERATED MISSES
For request count N and fractional SLO, budget = N x (1 - SLO). Govern release and reliability responses without waiving hard security gates.

ILLUSTRATIVE 30-DAY EXAMPLE
9,950 of 10,000 eligible requests are correct within 8 s: SLI 99.5%. SLO 99.9% is missed; SLA threshold 99% is met. Budget 10 misses; observed 50 consumes 500%, leaving -40.

REMEMBER
A stricter SLO is not mandatory. Compare the same measure and window; sampled quality is an estimate, and request misses are not automatically downtime minutes.
Independent study recap · Handbook edition: December 2026.
```

## 32. TRANSFER THE ABILITY TO OPERATE AND RECOVER

[Standalone source-complete prompt](prompts/ch05-03-feedback-handoff-runbooks.md) · `images/ch05-03-feedback-handoff-runbooks.png`

### Composition

Four numbered panels with a feedback cycle, handoff demonstration, runbook and compatible release bundle. Keep deployment restoration separate from the already-executed business operation; no reverse arrow suggesting rollback cancels a payment.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 05 | 03/07
TRANSFER THE ABILITY TO OPERATE AND RECOVER

1 · GOVERN THE FEEDBACK LOOP
Signals, triage, decision, action and review need owners and triggers. Validated feedback can update evaluation cases or documents; it does not automatically retrain Claude.

2 · DEMONSTRATE THE HANDOFF
Transfer architecture, rationale, contracts, identities, data paths, versions, evaluations, gates, risks, owners and recovery. Have the receiving team run normal, denied and outage cases.

3 · WRITE ACTIONABLE RUNBOOKS
Connect symptom and diagnostics to permitted actions, escalation and recovery evidence. A latency runbook checks queues, tools, rate limits, retries and generation.

4 · ROLL BACK A COMPATIBLE RELEASE
Restore a validated configuration bundle, including relevant prompt, model, tools, index and policy. Do not reintroduce vulnerable or incompatible states.

HANDBOOK EXAMPLE
A return times out with an unknown outcome. Reconcile its operation ID against the authoritative system. Deployment rollback does not undo a completed return; business compensation needs authorization.

REMEMBER
Handoff is complete when the team demonstrates operational capability. Keep secrets in a secret store, not in the handoff archive.
Independent study recap · Handbook edition: December 2026.
```

## 33. DISTINGUISH SHARED GUIDANCE FROM ENFORCEMENT

[Standalone source-complete prompt](prompts/ch05-04-claude-code-guidance-effective-controls.md) · `images/ch05-04-claude-code-guidance-effective-controls.png`

### Composition

Four numbered panels with a clear guidance side and an enforcement side, plus runtime and resource boundaries. No arrow that turns a written instruction directly into a security guarantee. Show configuration scopes as distinct layers without inventing universal merge semantics.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 05 | 04/07
DISTINGUISH SHARED GUIDANCE FROM ENFORCEMENT

1 · GUIDE THE WORK
CLAUDE.md supplies project conventions and commands. Skills provide detailed reusable procedures. Instructions alone do not revoke production credentials.

2 · CONTROL EXECUTION
Permissions, managed settings, hooks and sandboxing act at supported runtime boundaries. Hooks only cover events and executors they intercept.

3 · VERIFY EFFECTIVE CONFIGURATION
Distinguish managed, session, project-local, project and user scopes. Precedence and merging can vary by key, version and surface.

4 · PROTECT THE RESOURCE TOO
Use restricted credentials, isolated environments, branch/deployment controls and approved MCP access. Server-side policy applies even outside Claude Code.

HANDBOOK EXAMPLE
A shared instruction says never modify production data. That does not remove PROD credentials. Verify the actual runtime permissions and underlying resource privileges before relying on the prohibition.

REMEMBER
Managed settings configure policy; plugins package components; MCP exposes capabilities. Availability on one surface does not prove identical behavior elsewhere.
Independent study recap · Handbook edition: December 2026.
```

## 34. DISTRIBUTE VERSIONED PRACTICES AND SUPPORT ADOPTION

[Standalone source-complete prompt](prompts/ch05-05-shared-assets-champions-adoption.md) · `images/ch05-05-shared-assets-champions-adoption.png`

### Composition

Four numbered panels with versioned assets, a pilot group, local champions and the four-stage adoption plan. Arrows may show tested update/rollback and feedback to shared assets; do not depict organization-wide instantaneous rollout as the recommended path.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 05 | 05/07
DISTRIBUTE VERSIONED PRACTICES AND SUPPORT ADOPTION

1 · DISTINGUISH THE ASSETS
A Skill describes a procedure; a plugin packages components; managed settings administer policy; MCP exposes external capabilities.

2 · GOVERN EACH SHARED RELEASE
Assign owner, version, tests or evaluations, permissions review, update path and rollback. A silent shared change can affect many teams.

3 · PILOT WITH CHAMPIONS
Use a real workflow, baseline measurements and first-use support. A competence center supplies reusable assets; team champions return practical friction and feedback.

4 · EXPAND WITH EVIDENCE
Baseline, pilot, rollout and review need owners, evidence and stop or rollback conditions. Licenses and message volume do not prove productive adoption.

HANDBOOK UPDATE EXAMPLE
For 200 developers across 20 projects, toolkit v1.4 changes a SQL procedure. Test with a pilot group, verify permissions and preserve a route back to v1.3.

REMEMBER
Packaging does not grant authority. The team must understand the shared procedure and the controls that actually constrain its execution.
Independent study recap · Handbook edition: December 2026.
```

## 35. MEASURE ACCEPTED WORK, NOT GENERATED VOLUME

[Standalone source-complete prompt](prompts/ch05-06-productivity-code-review-cost.md) · `images/ch05-06-productivity-code-review-cost.png`

### Composition

Four numbered panels above three stacked time bars using exactly the supplied minutes. Emphasize review/rework growth in the unstructured AI case. Keep quality/security review visible rather than suggesting it should be removed for speed.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 05 | 06/07
MEASURE ACCEPTED WORK, NOT GENERATED VOLUME

1 · FIND THE END-TO-END BOTTLENECK
More prompts, tokens or lines of code can coexist with unchanged delivery. Measure accepted tasks, lead time, rework, defects and cost per completed change.

2 · KEEP THE REVIEW STANDARD
Read the actual diff; verify behavior; inspect identity, data and dependencies; check maintainability. The author must understand the change.

3 · KEEP ESTABLISHED CONTROLS
Relevant tests and outputs, merge rules and deployment controls still apply to AI-assisted code. Asking the model whether its code is correct is insufficient.

4 · MAKE SPEND POLICY EFFECTIVE
Dashboards show cost; alerts signal thresholds; supported spending limits block consumption. Assign owners and operational responses, and inspect effective routing.

ILLUSTRATIVE DELIVERY TIMES
Without AI: 120 development + 30 review + 30 rework = 180 min. AI without procedures: 40 + 90 + 60 = 190. Validated workflow: 45 + 35 + 15 = 95.

REMEMBER
Faster generation does not establish faster delivery. An alert is not a spending limit; overly strict limits can increase retries and cost per completed task.
Independent study recap · Handbook edition: December 2026.
```

## 36. GOVERN CHANGE THROUGH MIGRATION AND RETIREMENT

[Standalone source-complete prompt](prompts/ch05-07-lifecycle-migration-retirement.md) · `images/ch05-07-lifecycle-migration-retirement.png`

### Composition

Four numbered panels with a version inventory, evaluated migration path, dependency-aware retirement and retained decision archive. Draw access revocation for retired tools; do not imply deleting required audit evidence or automatically upgrading every model.

### VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 05 | 07/07
GOVERN CHANGE THROUGH MIGRATION AND RETIREMENT

1 · MAINTAIN THE INVENTORY
Models, prompts, tools, corpora, security policy and business rules change on different schedules. Record versions, dependencies, owners and review dates.

2 · EVALUATE BEFORE MIGRATING
A newer model is a candidate, not an automatic upgrade. Compare task quality and regression evidence before controlled rollout; prepare rollback or an alternative route.

3 · RETIRE UNUSED CAPABILITIES
Check dependencies, remove references and revoke access for obsolete tools, Skills and corpora. Unused tools add attack surface, maintenance and selection ambiguity.

4 · RETAIN EVIDENCE, NOT OLD PRIVILEGES
Preserve decision evidence under retention policy. Continue monitoring outcomes, cost, defects and control effectiveness after deployment.

HANDBOOK EXAMPLE
Of 50 MCP tools, 20 are no longer used. Dependency checks and controlled retirement reduce unnecessary capabilities; definitions consume context only when loaded.

REMEMBER
Lifecycle work continues after launch: controlled iteration, rollout, rollback and retirement must remain owned and measurable.
Independent study recap · Handbook edition: December 2026.
```
