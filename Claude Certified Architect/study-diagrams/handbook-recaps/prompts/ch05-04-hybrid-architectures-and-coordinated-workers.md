# 23/40 · Chapter 05 · HYBRID ARCHITECTURES AND COORDINATED WORKERS

Target image filename: images/ch05-04-hybrid-architectures-and-coordinated-workers.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Central workflow with a bounded investigation branch returning evidence to an approval gate. Bottom independent worker branches converge on coordinator. Use documents and evidence tags.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 05 RECAP | 04/04
HYBRID ARCHITECTURES AND COORDINATED WORKERS

1 · KEEP THE STANDARD PATH
A workflow handles known steps with explicit checks. Use an agent only where the investigation path is uncertain. RAG can be one of the agent's tools.
2 · BOUND THE EXCEPTION
For contradictory return documents, permit evidence gathering while retaining authorization and write controls in the workflow. Escalate unresolved conflicts.
3 · ORCHESTRATOR-WORKERS
A coordinator decomposes work, delegates suitable subtasks and integrates results. Workers need explicit scopes and useful output contracts.
4 · MULTI-AGENT TRADE-OFFS
Parallel workers help when investigations are independent. Shared state, conflicting results, duplicated work and coordination overhead require deliberate management.
RETURN EXAMPLE
Standard return → Known policy checks → Controlled action.
Conflicting evidence → Bounded investigation → Reconcile evidence → Resume workflow or escalate.
PATTERN SELECTION
Known dependency → Chaining.
Independent work → Parallelization.
Request category → Routing.
Iterative quality feedback → Evaluator-optimizer.
Uncertain next action → Bounded agent.
REMEMBER
Judge the complete system on evidence, control, measurable outcomes and total cost.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 4462–4617.
Place this image in the Chapter 5 recap group, in position 4/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 12. Hybrid architecture: workflow + agent

One architecture is not required for the whole product. Keep known stages in a workflow; delegate only unpredictable exploration to a bounded agent, with a limited goal, tools, time and budget.

![](assets/en/chapter-05/image15.png)

Figure 15. IRIS: known diagnosis or dynamic investigation, then checks and approval.

The system collects logs and recognizes known errors. For an unknown error, an agent with read-only tools explores traces, code and SQL. Results return to the application path: evidence validation, human approval and authorized application of the fix. Writes are not delegated to the investigation agent.

### RAG as an agent tool

```
search_technical_documentation(query)
  -> Vector Search + BM25
  -> Reciprocal Rank Fusion (RRF)
  -> Reranking
  -> Retrieved evidence
```

The agent decides when to search and which query to use; the tool internally executes the RAG pipeline. Retrieval remains verifiable and can be evaluated separately from agent behavior. Iterative search may improve evidence but costs more time and tokens; do not repeat searches without a reason.

25  /  CORE

## 12.1 Handbook example: returns and complaints

### Standard path

A customer asks if an order can be returned. The application authenticates the user, retrieves the order and policy, applies a verifiable eligibility rule and drafts the answer. Independent reads may be parallel; a router sends warranty requests to a different path; an evaluator may request correction of a missing citation within an iteration limit.

```
order = get_authorized_order(order_id, user_id)
policy = get_return_policy(order.type)
eligibility = check_return_eligibility(order, policy)
draft = generate_response(order, policy, eligibility)
if not validate_evidence(draft, policy):
    draft = revise_with_feedback(draft, policy)
return draft
```

### Exception: contradictory documents

The complaint contains inconsistent delivery dates or conflicting documents. You cannot predict which source must be investigated. Give a bounded agent the case ID, an evidence-gathering goal, read-only tools and a time limit. If conflicts persist, hand citations and open questions to an operator. Keep final writes on the workflow path with explicit checks and approvals.

```
if conflicting_evidence(case):
    investigation = bounded_agent(
        case_id=case.id,
        tools=read_only_tools,
        goal="Resolve evidence conflicts or report uncertainty"
    )
    if not evidence_is_sufficient(investigation):
        return escalate_for_review(investigation)
    evidence = validate_evidence(investigation)
    return controlled_workflow(evidence)
```

Multiple workers help only when investigations can proceed independently and the coordinator can reconcile evidence and constraints. The added complexity must be justified through evaluation.

KEY TAKEAWAY  A standard path does not require full autonomy; exceptions may warrant a bounded agent.

26  /  FURTHER STUDY

## 13. Orchestrator-workers and multi-agent systems

The handbook (p. 22) mentions coordinated workers but does not include orchestrator-workers as a separate row in its five-pattern table. Anthropic explicitly describes it as a workflow in its patterns article. It is relevant architectural further study, not a claim that its name is a mandatory blueprint entry.

![](assets/en/chapter-05/image16.png)

Figure 16. A central LLM determines tasks and synthesizes results.

Example: investigate an integration problem. The orchestrator decides whether to delegate database, HL7 message, code or other source analysis. Workers receive a goal, relevant context, constraints and authorized tools. They return structured evidence; the coordinator reconciles it and synthesizes the diagnosis.

| Parallelization | Orchestrator-workers |
| --- | --- |
| Subtasks defined in advance | Subtasks determined dynamically |
| Example: same three reviews each time | Example: different investigations per error |
| Fan-out and aggregation | Decomposition, delegation and synthesis |

A worker can be a simple LLM call or a subagent with its own loop. Multi-agent does not automatically improve performance: coordination, cost, context transfer, error handling and conflicts increase. Share essential constraints; separate operations on shared state and verify final synthesis.

27  /  CORE

## 14. Decision matrix and pattern selection

| Scenario | Pattern |
| --- | --- |
| Extract, validate and generate report | Prompt chaining |
| Review security and performance | Parallelization |
| Send requests to the right specialist | Routing |
| Select model by complexity | Routing |
| Iteratively improve a response | Evaluator-optimizer |
| Investigate an unknown cause | Agent loop |
| Dynamically decompose and delegate | Orchestrator-workers |
| Standard process with unpredictable exceptions | Hybrid architecture |

![](assets/en/chapter-05/image17.png)

Figure 17. Read from the top: a yes suggests the pattern on the right; otherwise continue. Patterns can coexist.

Selection depends on the dominant requirement. Start with one call; if the path is known, consider chaining, parallelization, routing or evaluator-optimizer. If steps cannot be predicted, consider agent or hybrid. If subtasks are unknown and can be delegated, consider orchestrator-workers. Do not automatically replace a working workflow with an agent.

28  /  CORE

## 15. Common mistakes and checkpoint

| Mistake | Correct interpretation |
| --- | --- |
| Tool use implies agent | A workflow can use tools too. |
| Workflows cannot contain loops | They can: control over the path is what matters. |
| More agents = better quality | Added complexity must be justified. |
| Parallelization always saves cost | May reduce latency, not necessarily cost. |
| Evaluator guarantees correctness | Judgment can be wrong. |
| end_turn = success | Natural response end, not a verification. |
| message_stop = end_turn | Stream also ends for tool_use. |
| Agent needs every tool | Grant minimum necessary capabilities. |
| Prompt prevents risky actions | Effective permissions and controls are required. |
| Timeout = failed write | Remote state may be unknown. |

### Handbook checkpoint (p. 22)

You must extract contract data and write a report with fixed sections. Do you need an autonomous agent? No: extraction, validation, analysis and generation can be known workflow stages. If a clause requires cross-reference searches and you cannot predict which documents are needed, introduce an agent bounded to the search phase. Autonomy requires a concrete justification.

### Connection to earlier chapters

Ch. 1: history, streaming, stop_reason and schema. Ch. 2: specialized prompts, evaluation criteria and diagnosis. Ch. 3: tool use, permissions, errors and idempotency. Ch. 4: retrieval and evidence-grounded generation. Ch. 5 organizes them into verifiable paths with controlled autonomy.

29  /  CORE

## 16. Summary and sources

| Pattern | Key idea |
| --- | --- |
| Prompt chaining | Sequence: each stage depends on the previous |
| Parallelization | Concurrency: independent tasks |
| Routing | Classification: appropriate path |
| Evaluator-optimizer | Feedback: generate, evaluate and revise |
| Agent loop | Autonomy: dynamic actions based on observations |
| Hybrid architecture | Controlled autonomy: bounded exploration |
| Orchestrator-workers | Dynamic delegation: decomposition and synthesis |

KEY TAKEAWAY  Prefer the minimum level of autonomy sufficient for the task. Keep execution, authorization, validation, error handling and verification of success in the runtime.

### Sources and study scope

Primary source: Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, chapter 5, pp. 20–22. The infographic on p. 20 introduces patterns; p. 21 covers trade-offs and tools; p. 22 covers stopping, recovery, the return example and checkpoint. Chapters 1–4 are referenced for API, evaluation, tool use and RAG.

Anthropic, Building effective agents (December 19, 2024): patterns, sectioning/voting, orchestrator-workers and agentic principles. https://www.anthropic.com/research/building-effective-agents

Claude Platform Docs, Stop reasons and fallback: https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons
Claude Platform Docs, Streaming messages: https://platform.claude.com/docs/en/build-with-claude/streaming

Examples, prompts, API snippets, diagrams and pseudocode extend the chapter and are original reconstructions of the study discussion. Voting, orchestrator-workers and detailed streaming/stopping behavior are further study: useful for reasoning, not a list of official objectives. Consult the applicable Exam Guide for actual exam scope. Verify API details for the model and provider; helper functions are not SDK signatures.

FOUNDATIONS  /  CHAPTER 06

</source-material>
