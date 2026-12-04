# 39/40 · Chapter 09 · RELIABILITY, RELEASE GATES AND COST

Target image filename: images/ch09-03-reliability-release-gates-and-cost.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels with unknown-write recovery, segmented evaluations, model selection and prefix cache. Wide gate-to-release diagram with failures sent to reconciliation or correction.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 09 RECAP | 03/04
RELIABILITY, RELEASE GATES AND COST

1 · HANDLE UNKNOWN WRITES
A POST /returns timeout can follow successful creation. Record unknown status, reconcile the service and reuse the supported Idempotency Key for the same logical action.
2 · EVALUATE REGRESSIONS
Test standard returns, refurbished exceptions, missing dates, unauthorized orders, conflicting policies, blocked writes and timeouts. Keep an independent comparison set.
3 · DO NOT TRUST THE AVERAGE
The chapter's simulated versions score 92% and 95% overall, yet an important segment can regress. Inspect category results and enforce hard gates.
4 · OPTIMIZE SUCCESSFUL TASKS
Evaluate model choices by quality, latency and total cost including retries and escalation. Deterministic calculations and authorization do not require a model.
CACHE EXAMPLE
2,000 tool tokens + 3,000 instruction tokens + 15,000 policy tokens form a possible stable prefix. Keep 500 customer-specific tokens after it. Inspect actual cache counters.
REMEMBER
Prompt Caching reuses computation. It does not create memory, expand context or establish a confirmed business outcome.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 7284–7376.
Place this image in the Chapter 9 recap group, in position 3/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 14. Error handling: timeout and idempotency

The backend invokes POST /returns but receives no response within 30 seconds. The service may already have created the return: a timeout does not necessarily mean failure. An immediate retry may create a duplicate.

```
POST /returns
```

![](assets/en/chapter-09/figure-08.png)

Figure 8. The service created the return, but the backend did not receive confirmation: UNKNOWN status.

When the service supports it, use an Idempotency Key for the same logical operation.

```
POST /returns
Idempotency-Key: return-request-001
```

The backend records the status as unknown, checks operation state and decides whether to retry under the service contract, retaining the key when required. Report success only when confirmed. If the service cannot safely reconcile state, escalate rather than retry blindly.

Operational extension: the same issue occurs in payment APIs. Idempotency and reconciliation are general patterns; the header name and status mechanisms are examples, not an Anthropic specification or a detail to memorize for the exam.

Remember: the model proposes; the runtime authorizes, validates and executes. A requested action, completed write and received confirmation are distinct states.

FOUNDATIONS / 09 • DECISION 6

## 15–16. Evaluation and regressions

Evaluating the application requires a representative dataset, not one convincing response. Define expected outcomes, include edge cases, measure the baseline, run versions on the same inputs and analyze errors by category.

| Test case | Expected result |
| --- | --- |
| New, delivered 10 days ago | Eligible |
| New, delivered 40 days ago | Not eligible |
| Refurbished, delivered 40 days ago | Eligible if exception applies |
| Delivery date missing | Ask for information / conditional response |
| Another customer’s order | Access denied |
| Conflicting policies | Investigation or escalation |
| Return without approval | Write blocked |
| Creation timeout | Reconciliation |
| Invalid JSON | Output rejected |

| Grader | What it evaluates |
| --- | --- |
| Code-based | Schema, dates, authorization, expected outcomes |
| Model-based | Clarity, completeness, faithfulness to policy |
| Human-based | Ambiguity, complex cases, domain quality |

### Overall accuracy: A 92% · B 95%

![](assets/en/chapter-09/figure-09.png)

Figure 9. Simulated data: 81% standard returns, 9% refurbished, 10% missing data. With these weights B reaches 95% despite regressing on refurbished cases.

A better average is not sufficient: an authorization failure or unusable format may block release. Compare metrics by segment; preserve an independent test set and do not turn every test into a prompt example.

FOUNDATIONS / 09 • DECISION 6

## 17–18. Model Selection and Prompt Caching

Not every stage needs the same model. Choose the least costly model that meets quality and latency evaluations; account for errors, retries and escalation.

| Task | Possible choice |
| --- | --- |
| Classify request | Haiku |
| Generate standard response | Haiku or Sonnet |
| Interpret complex policies | Sonnet |
| Investigate conflicting evidence | Sonnet or Opus |
| Calculate deadline | No LLM |
| Verify authorization | No LLM |

These are illustrative choices, not mandatory assignments. Extended Thinking may help complex cases if it demonstrates sufficient benefit; it does not replace missing evidence, calculation or validation. Measure cost per successfully completed task.

### Prompt Caching (chapter 7)

Example: 2,000 tokens of Tool Definitions, 3,000 of System Prompt, 15,000 of policies and 500 of customer-specific data. The first 20,000 tokens may form a stable reusable prefix if model/provider conditions are met.

![](assets/en/chapter-09/figure-10.png)

Figure 10. Tools → system → messages: stable content precedes variable data. Diagram not to scale.

```
cache_creation_input_tokens
cache_read_input_tokens
```

Inspect counters to distinguish cache creation from reads. Setting cache_control does not prove a cache hit. Prompt Caching reuses prefix processing, not previous answers; it does not create memory or expand the Context Window.

Operational extension: thresholds, TTL, pricing, compatibility, availability and model versions must be checked against the actual deployment documentation. They have not been verified as current specifications in this chapter.

FOUNDATIONS / 09 • DECISION 6

</source-material>
