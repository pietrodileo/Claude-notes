# Prioritised revision

For 6 December, the official reference weights are: D1 Solution Design & Architecture 17%; D2 Claude Models, Prompting & Context Engineering 13%; D3 Integration 19%; D4 Evaluation, Testing & Optimization 16%; D5 Governance, Safety & Risk Management 14%; D6 Stakeholder Communication & Lifecycle Management 14%; D7 Developer Productivity & Operational Enablement 7%. These are domain weights, not probabilities for individual topics. Source: [November 2026 Exam Guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946331/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf), section 6.

## Essential

1. **Patterns and autonomy boundaries — guide 1–3.** D1 requires pattern selection, decomposition, and orchestration; these decisions shape everything else. Justify both an agent and a workflow, and identify evidence that would change the choice.

2. **Data access and tool authority — guide 7–8 and 13.** Central to D3/D5 and a prerequisite for integration. Distinguish authentication, authorisation, and discovery, and locate enforcement in the right backend.

3. **RAG and index diagnosis — guide 9 and 11.** D3 requires chunking, indexing, and retrieval matched to data and queries. Distinguish missing evidence, stale chunks, broken semantic boundaries, and invalid aggregation over top-k results.

4. **Release criteria — guide 10 and 12.** D4 requires datasets, metrics, mixed methodologies, and iterative improvement. Design a gate that does not sacrifice safety for better average accuracy.

5. **Context budgets and reuse — guide 4–6.** D2 and D3’s progressive-discovery objective. Distinguish window capacity, context quality, caching, and on-demand loading.

6. **Production observability and quality — guide 11.** Required by D3/D4 and necessary for regression detection. Choose stage-level signals, percentiles, and segments while retaining useful evidence without indiscriminate sensitive-data logging.

7. **Compliance and human review — guide 13–14.** D5 includes failure modes, controls, regulations, and ethics. Trace data flows and check feature eligibility; knowing acronyms is insufficient.

8. **Communicating decisions and handoff — guide 15.** D6 has the same weight as D5 in the applicable blueprint. State benefits, costs, limits, and escalation, and transfer evidence to the operating team.

## Further study

1. **Evaluate retrieval separately from generation.** A technical dependency for diagnosis; the course recommends the principle without developing datasets or tooling. Describe one case where relevant evidence is not retrieved and another where it is retrieved but misinterpreted.

2. **Index and context lifecycle.** Extends D2/D3: updates, deletions, embedding migrations, and tensions between shared context and isolation. The course does not provide a complete implementation.

3. **Routing and cost per useful outcome.** D4: include errors, fallbacks, review, and retries in the cost. The cheapest model per token can create more rework.

4. **Effective Claude Code configuration — guide 16.** D7 and an application of D5: managed controls, permission rules, and command-filter limitations. Prioritise according to your knowledge gap, not the 7% alone.

5. **Integration authentication and platform compatibility.** The course leaves implementation details open: use documentation for the selected version and deployment. This is necessary for concrete system design; it is not an invented exam checklist.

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

[Building with the Claude API index](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect%20-%20Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/README.md) · [MCP index](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect%20-%20Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/README.md) · [Claude Code in Action index](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect%20-%20Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/README.md).

## Exercise method

Identify the requested outcome and hard constraints first; then assess every alternative against all requirements. Do not automatically eliminate a larger model, verifier, or additional agent: ask what problem it solves and what evidence justifies it. For multiple-response items, select the stated number.

The November guide specifies 63 items in 120 minutes: approximately 1 minute 54 seconds per item as an arithmetic average, not a mandated limit. The course’s two-pass strategy is the author’s suggestion. A score of 720 on a 100–1,000 scale does not mean 72% correct. Mock-test thresholds are not used as official predictors of passing.
