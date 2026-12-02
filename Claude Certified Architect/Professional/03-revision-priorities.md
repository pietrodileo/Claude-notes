# Prioritised revision

[← Architect guide](../README.md) · [Professional index](README.md) · [Decision matrix](../DECISIONS.md) · [Sources](../SOURCES.md)

For 6 December, the official reference weights are: D1 Solution Design & Architecture 17%; D2 Claude Models, Prompting & Context Engineering 13%; D3 Integration 19%; D4 Evaluation, Testing & Optimization 16%; D5 Governance, Safety & Risk Management 14%; D6 Stakeholder Communication & Lifecycle Management 14%; D7 Developer Productivity & Operational Enablement 7%. These are domain weights, not probabilities for individual topics. Source: [November 2026 Exam Guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946331/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf), section 6.

This page is a prioritisation aid, not the reading sequence. Follow the [canonical study path](../STUDY-PATH.md) for order; use **Essential** to rank review and **Further study** to target remaining dependencies.

## Essential

1. **Patterns, decomposition, and durable orchestration — guide 1–3.** D1 requires pattern selection and orchestration; these choices shape the system. Justify an agent versus a workflow, split only independent work, and plan traceability, resume, budgets, and rollout for long-running runs.

2. **Integration and identity boundaries — guide 7–8 and 13.** Central to D3/D5. Distinguish direct API, MCP tool discovery, and A2A task delegation; separate authentication, authorization, discovery, and backend enforcement. For remote MCP, verify protocol version, resource audience, and token handling.

3. **Retrieval and index diagnosis — guide 9 and 11.** D3 requires chunking, indexing, and retrieval matched to data. Distinguish missing evidence, stale chunks, metadata/access filters, broken boundaries, reranking limits, and invalid aggregation over top-k results. Treat study metrics as benchmark evidence, not answer-quality guarantees.

4. **Evaluation and controlled rollout — guide 10 and 12.** D4 requires representative datasets, mixed graders, and iterative improvement. Grade agent outcomes and trajectories; choose pass@k or pass^k according to the product reliability requirement; distinguish offline evals, shadow runs, and online A/B tests.

5. **Context, effort, and progressive discovery — guide 4–7.** D2 and D3. Distinguish window capacity, context quality, caching, `effort`, validator-driven escalation, and on-demand tool loading. Use exact model names and limits only after checking current documentation.

6. **Production observability and operational cost — guide 11–12.** Required by D3/D4 and necessary for diagnosis. Trace each stage, segment quality, track cost per success, and distinguish retryable rate limits from spend caps; protect logged data.

7. **Compliance and human review — guide 13–14.** D5 includes failure modes, controls, regulations, and ethics. Trace data flows and check feature eligibility; knowing acronyms is insufficient.

8. **Communicating decisions and handoff — guide 15.** D6 has the same weight as D5 in the applicable blueprint. State benefits, costs, limits, and escalation, and transfer evidence to the operating team.

## Further study

1. **Evaluate retrieval separately from generation.** A technical dependency for diagnosis; the course gives a pipeline but no runnable eval. Cover evidence recall, metadata filters, reranking, citations, and a failure after successful retrieval. Do not treat Contextual Retrieval's benchmark deltas as guaranteed answer gains.

2. **Index and context lifecycle.** Extends D2/D3: updates, deletions, embedding migrations, and tensions between shared context and isolation. The course does not provide a complete implementation.

3. **Cost per accepted task and rate-limit recovery.** D4: include validator false accepts, escalation, review, and retries. Compare low-effort cascades with a single stronger model; treat a 429 according to its header and error code, not as a blanket retry signal.

4. **Effective Claude Code configuration — guide 16.** D7 and an application of D5: managed controls, permission rules, and command-filter limitations. Prioritise according to your knowledge gap, not the 7% alone.

5. **Protocol, authentication, and platform compatibility.** Verify the selected MCP/A2A versions, OAuth resource audience, provider-specific feature support, and downstream authorization. Documentation claims do not replace a tested integration.

## Foundations refresher

These links point to verified repository indexes. Numbers identify lessons; they do not imply that you need to repeat the entire course.

| Missing prerequisite | Revisit | Why |
| --- | --- | --- |
| Messages API, history, and streaming | API 005–013 | Distinguish application state, model input, and partial output |
| Prompting and grading | API 016–028 | Define criteria before comparing systems |
| Tool-use loop and schemas | API 031–039 | Separate model proposals from service execution |
| RAG and search | API 044–050 | Chunking, embeddings, BM25, and multi-index retrieval are already covered |
| Prompt caching | API 055–057 | Understand the mechanism before evaluating its economics |
| MCP | API 060–070 and MCP course | Understand host/client/server, tools, resources, and prompts |
| Patterns | API 076–082 | Avoid confusing call count with autonomy |
| Claude Code | CLAUDE.md, Permission Modes, Hooks | Distinguish guidance, configuration, and runtime |

[Building with the Claude API index](../Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/README.md) · [MCP index](../Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/README.md) · [Claude Code in Action index](../Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/README.md).

## Exercise method

Identify the requested outcome and hard constraints first; then assess every alternative against all requirements. Do not automatically eliminate a larger model, verifier, or additional agent: ask what problem it solves and what evidence justifies it. For multiple-response items, select the stated number.

The November guide specifies 63 items in 120 minutes: approximately 1 minute 54 seconds per item as an arithmetic average, not a mandated limit. The courses’ pacing strategies and readiness thresholds are author suggestions. A score of 720 on a 100–1,000 scale does not mean 72% correct. Mock-test thresholds are not used as official predictors of passing. The separate Foundations D1 weight shown by some community references does not transfer to Professional D1.
