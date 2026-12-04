# 40/40 · Chapter 09 · DIAGNOSE THE FAILING LAYER AND RELEASE SAFELY

Target image filename: images/ch09-04-diagnose-the-failing-layer-and-release-safely.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four diagnostic panels above an evidence-path tree. Bottom implementation-control strip and chapter-responsibility mini-map. Use magnifier, candidate stack, model bubble and rules engine icons.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 09 RECAP | 04/04
DIAGNOSE THE FAILING LAYER AND RELEASE SAFELY

1 · EVIDENCE NEVER RETRIEVED
Inspect index, query, filters and chunking. Evaluate Hybrid Search or Contextual Retrieval for the diagnosed gap.
2 · CANDIDATE EXCLUDED FROM CONTEXT
Inspect ranking, Top-K and context assembly. Evaluate reranking or related-clause retrieval. A reranker cannot recover an absent candidate.
3 · EVIDENCE PRESENT, ANSWER WRONG
Inspect prompt, model interpretation and validators. Stronger reasoning cannot substitute for evidence that was never supplied.
4 · INTERPRETATION RIGHT, APPLICATION WRONG
Inspect the Business Rules Engine. Correct the implementation and retain regression cases for the exception, general rule, missing date and policy version.
DEVELOPMENT AND RELEASE
CLAUDE.md: conventions.
Skill: verification procedure.
Hooks: covered lifecycle checks.
CI and branch protection: repository gates.
RECORD THE PATH
Expected evidence → Retrieved candidates → Final context → Outcome → Validator reason
REMEMBER
The nine chapters connect messages, evaluation, tools, evidence, autonomy, integration, optimization, development and application design. Locate the failure before adding complexity.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 7377–7543.
Place this image in the Chapter 9 recap group, in position 4/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 19. Claude Code: implementation and release

Chapter 9 connects development to the Claude Code concepts in chapter 8. Suppose we implement a change to the returns policy. Model instructions, reusable procedures and runtime gates have distinct responsibilities.

| Component | Use |
| --- | --- |
| CLAUDE.md | Architecture conventions and Business Rules location |
| Skill | Verification procedure before a Pull Request |
| PreToolUse Hook | Block certain actions before execution |
| PostToolUse Hook | Run checks after a modification |
| Stop Hook | Check completion conditions |
| CI Pipeline | Run required tests and checks |
| Branch Protection | Prevent unauthorized merges or writes |

A possible procedure: CLAUDE.md identifies the Business Rules file and test commands; a Skill describes occasional verification; PreToolUse intercepts covered actions before execution; PostToolUse provides feedback after changes; Stop may require further checks before completion. CI and branch protection enforce merge requirements on the server.

If Claude Code claims “all tests passed,” inspect actual test results, diff and scope; ensure tests were not weakened. For unattended runs, use scoped credentials and limits. A Hook covers only what it intercepts, and server-side protection remains necessary for authors outside the local workflow.

Remember: CLAUDE.md and Skills guide behavior; Hooks, permissions, CI and branch protection enforce different controls. Success must have observable evidence.

Operational extension: event names are those illustrated in the handbook. Configuration syntax, exact hook behavior, runner privileges and repository rules depend on version and deployment; they have not been verified here.

FOUNDATIONS / 09 • TROUBLESHOOTING

## 20. Diagnose before optimizing

The final exercise (handbook p. 38) presents a faster new version that denies refurbished returns covered by an exception. Compare old and new candidates on identical cases; locate where evidence or the rule is lost.

Do not automatically move to Opus, increase Extended Thinking, rewrite the System Prompt or add a second agent without identifying the bottleneck.

![](assets/en/chapter-09/figure-11.png)

Figure 11. Diagnostic tree: retrieval, selection and decision/generation are distinct layers.

### Case A — The exception is not retrieved

```
Clause 1: return within 30 days.
```

Retrieval is the first suspect. Inspect index, query, filters and chunking; evaluate Hybrid Search or Contextual Retrieval.

### Case B — The exception is a candidate but not in context

```
Rank 1: General rule
Rank 2: Shipping conditions
Rank 3: Refund methods
Rank 12: Refurbished exception
```

If the prompt includes only the top three results, the problem is ranking/selection. Evaluate reranking, increasing selected candidates or retrieving related clauses.

FOUNDATIONS / 09 • TROUBLESHOOTING

## 20. Diagnose before optimizing (continued)

### Case C — Claude receives the exception but ignores it

```
General rule: 30 days.
Refurbished exception: 60 days.
```

Claude still replies “The 30-day deadline has expired.” Retrieval worked: inspect prompt, reasoning, model and validator.

### Case D — Claude understands the policy, the backend rejects it

```
eligible = elapsed_days <= 30
```

Business Logic always applies the general limit, ignoring the exception. No model improvement can fix this application error. Correct the code and verify applicable rules.

| Symptom | First investigation | Candidate intervention |
| --- | --- | --- |
| Evidence absent from candidates | Index, query, filters, chunking | Hybrid Search / Contextual Retrieval |
| Evidence present but out of<br>context | Ranking, top-k, assembly | Reranking / selection |
| Evidence in prompt, wrong answer | Prompt, model, validation | Fix interpretation / generation |
| Interpretation correct, wrong result | Business Rules Engine | Fix code and tests |

Keep the exception case in the evaluation set, alongside general-rule, missing-date and policy-version cases, so the next version must demonstrate the fix without regressions. Record expected evidence, candidates, final context, outcome and validator reason.

Diagnose before optimizing: identify the responsible component before choosing the solution. Better latency does not justify a correctness regression.

FOUNDATIONS / 09 • SYNTHESIS

## 21. How all chapters fit together

| Chapter | Responsibility |
| --- | --- |
| 01 — API and Context | Messages, state, structured output. |
| 02 — Prompt Engineering and Evaluation | Define behavior and measure quality. |
| 03 — Tool Use | Connect Claude to real data and operations. |
| 04 — RAG | Provide the evidence needed for decisions. |
| 05 — Workflows and Agents | Decide how much autonomy to delegate. |
| 06 — MCP | Standardize and reuse integrations. |
| 07 — Models, Caching and Thinking | Optimize quality, cost and latency. |
| 08 — Claude Code | Develop and verify the application. |
| 09 — Architecture Walkthrough | Combine components into a reliable system. |

### Fundamental principle of Foundations

![](assets/en/chapter-09/figure-12.png)

Figure 12. Probabilistic model capabilities integrated with verifiable application controls.

An AI Architect does not try to delegate everything to AI. Delegate tasks where the model adds value and keep responsibilities that require guarantees, precision, security and control in the application. The best architecture is not the one with the most agents, tools or the most powerful model: it is the least complex one meeting requirements whose reliability can be demonstrated.

FOUNDATIONS / 09 • EXAM REVIEW

## 22. Decision matrix for exam review

| If the scenario presents… | Consider… |
| --- | --- |
| Known repeatable process | Workflow |
| Unpredictable investigation | Bounded Agent |
| Independent tasks | Parallelization |
| Dependent tasks | Chaining |
| Different request categories | Routing |
| Few stable documents | Full Context |
| Large knowledge base | RAG |
| Exact identifiers missing | BM25 / Hybrid Search |
| Correct document ranked too low | Reranking |
| Chunk missing original context | Contextual Retrieval |
| Integrations reused across apps | MCP |
| Exact calculations and rules | Deterministic code |
| Mandatory output format | Structured Outputs and validation |
| High-impact operation | Authorization and Approval Gate |
| Timeout after write | Idempotency and Reconciliation |
| Frequently repeated prefix | Prompt Caching |
| Particularly complex reasoning | Evaluate Extended Thinking |
| Unattended software change | Permissions, Hooks, CI and verification |
| Regression after update | Per-category Evaluation and Root Cause Analysis |

The matrix is a reasoning guide, not a set of absolute rules. Consider quality, latency, cost, dependencies, security, observability and actual requirements.

FOUNDATIONS / 09 • EXAM REVIEW

## 23. Checkpoint: exam-style question

Original practice question, not taken from the official exam. Answer before reading the solution.

A company uses Claude to manage return requests. The process is well defined, but some customers submit conflicting documents that require further investigation. The company wants to reduce costs, preserve predictability and prevent unauthorized returns. Which architecture is most appropriate?

A. Fully autonomous agent with access to all company services.

B. Predefined workflow with a bounded agentic investigation stage, retaining deterministic write controls.

C. Opus with Extended Thinking for all requests, including responsibility for authorization.

D. RAG for every operation, eliminating the Business Rules Engine.

### Answer and reasoning

Best answer: B. The workflow keeps the ordinary process predictable; the Bounded Agent handles only investigative uncertainty; the backend enforces authorization and business rules.

A: introduces unnecessary autonomy and privileges. C: a more capable model does not guarantee authorization. D: RAG retrieves information but does not replace Business Logic.

### Sources and exam scope

Primary source: Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, chapter 9, p. 38; connections to chapters 1–8, pp. 3–37. Secondary teaching source: the expanded chapter 9 explanation in the project conversation, reproduced in this document with its flows, examples, diagrams and quiz.

Architectural principles are the study focus. Fictional return-domain details, numbers, implementations, simplified syntax, charts and REST/IRIS/payment analogies are extensions: do not memorize them as official exam content. The Foundations chapter is not the Professional blueprint; objectives and weights follow the applicable Exam Guide. No new online verification of specifications or blueprint was performed.

HANDBOOK UPDATE \| 2 DECEMBER 2026

</source-material>
