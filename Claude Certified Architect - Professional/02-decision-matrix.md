# Decision matrix

Operational summary of the guide. Conditions and qualifications in the referenced sections are part of each decision; these rows are not universal rules. Scenarios are original reformulations.

| Scenario | Choice | Rationale | Trade-off or condition | Guide |
| --- | --- | --- | --- | --- |
| Repetitive extraction with known checks | Workflow with an LLM step and validation | Separates interpretation from checkable rules | LLM output remains variable; bounded retries | 2 |
| One lookup against an existing endpoint | Backend API call | No current need for discovery or delegation | Retain authentication, error handling, and ownership | 7 |
| Open investigation whose path changes with evidence | Bounded agent | The useful sequence cannot be predetermined | Budgets, stopping conditions, outcome quality | 2 |
| Independent investigations across domains | Parallel subagents if value justifies them | Broader coverage and separate contexts | Tokens, synthesis cost, conflicts, duplication | 3 |
| Clauses with many shared dependencies | Shared context or dependency-aware workflow | Avoids handoffs that lose definitions | Latency and shared-context limits | 3 and 5 |
| Shared tool catalogue across applications | MCP when reuse justifies its cost | Standard interface and discovery | Server operations, compatibility, and auth remain | 7 |
| Too many tools cause selection errors | Smaller active catalogue and progressive discovery | Less noise and fewer initial definitions | Incomplete discovery; no replacement for authorisation | 5 and 7 |
| Shared HR account sees more than the user | Principal- and resource-level access controls | Service authentication is insufficient | Delegation or equivalent backend policy | 8 |
| Useful facts but unstable output schema | Supported structured outputs plus validation | Stronger structural constraints than prompting alone | Semantics, refusals, and truncation remain | 4 |
| Repeated long stable instructions | Prompt caching | Reuses the prefix without dropping policy | Hit rate, TTL, minimum length, and write cost | 6 |
| Answers worsen as a session grows | Investigate context, then compact or select relevant content | The symptom follows context volume | Summaries can lose constraints | 5 and 11 |
| Small stable corpus | Compare full context with RAG | Potentially removes ingestion and retrieval infrastructure | Measure quality and budget, not only fit | 9 |
| Rules split between chunks | Structural chunking and recovery of missing context | Keeps rules and exceptions understandable | Larger chunks add noise | 9 |
| Exact transaction counts | Authorised database query | Aggregates all relevant rows | Verify query, filters, and permissions | 9 |
| Stale answers after a refresh | Check index, deletions, and embedding compatibility | Inspects the layer receiving the change | Diagnostic hypothesis, not proof | 9 and 11 |
| Cheaper model proposed for simple traffic | Segment-level evaluations before routing | Saves money only if requirements hold | Misrouting, fallback, router complexity | 4 and 12 |
| Non-urgent volume with eligible data | Message Batches API | Asynchronous processing with documented discount | Retention, feature eligibility, and expiry | 12 and 14 |
| Long wait before initial UI text | Streaming if immediate exposure is allowed | Improves perceived latency | Must not bypass pre-publication validation | 12 |
| Prompt change looks better in a demo | Offline baseline comparison and release gate | Detects regressions before rollout | Coverage and grader quality | 10 and 12 |
| Green dashboards but rising complaints | Sampled quality metrics by segment | Detects semantic errors invisible to uptime checks | Annotation cost and judge noise | 11 |
| Irreversible actions influenced by external input | Least privilege, authorisation, and approval gate | Limits harm even if the model follows an injection | Human review and preservation of approved state | 8 and 13 |
| Data subject to contractual obligations | Data-flow map and boundary, feature, and agreement checks | Coverage depends on the entire path | Logs, third parties, and derived copies | 14 |
| Shared Claude Code rules | Separate versioned context from managed controls | Distinguishes conventions from enforcement | Actual precedence and runtime boundaries | 16 |
| Sponsor requests zero errors | Explicit measures, limitations, and escalation | Assessable and sustainable commitment | Offline evidence differs from a production SLO | 15 |
