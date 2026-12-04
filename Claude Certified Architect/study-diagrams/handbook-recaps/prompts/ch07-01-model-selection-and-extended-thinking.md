# 28/40 · Chapter 07 · MODEL SELECTION AND EXTENDED THINKING

Target image filename: images/ch07-01-model-selection-and-extended-thinking.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels around a routing tree with escalation and deterministic-code branch. Add thinking/signature blocks and a quality/cost/latency balance illustration.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 07 RECAP | 01/04
MODEL SELECTION AND EXTENDED THINKING

1 · SELECT THROUGH EVALUATION
Compare quality, latency, cost and risk on the actual task. Model-family examples in the chapter are illustrative assignments, not universal rules.
2 · ESCALATE DELIBERATELY
A cheaper first attempt can escalate difficult cases. Include retries, failed tasks, escalation and review in cost per successful outcome.
3 · USE THINKING WHERE IT HELPS
Extended Thinking can support complex analysis if evaluations demonstrate enough benefit. It does not repair missing evidence or replace deterministic calculations.
4 · PRESERVE RESPONSE BLOCKS
thinking and redacted_thinking have distinct handling requirements. Replay required blocks and signatures unchanged when continuing Tool Use. Displayed reasoning is not a complete audit trail.
IRIS EXAMPLES
Simple classification → Evaluate a low-cost model.
Complex HL7 diagnosis → Evaluate a stronger reasoning configuration.
Exact date arithmetic → Deterministic code.
VERSION NOTE
Explicit thinking budgets and supported configurations depend on model, mode, provider and API version. Historical request fragments require compatibility checks.
REMEMBER
Optimize the whole completed task, including failures, rather than choosing a model from its token price alone.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 5361–5545.
Place this image in the Chapter 7 recap group, in position 1/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
# Models, Thinking, Prompt Caching, documents and cloud

How to turn a working Claude application into an efficient, verifiable, production-ready system.

The previous chapters introduced the Messages API, prompts, Tool Use, RAG, workflows, agents and MCP. This chapter addresses the choices that remain once the application works: which model to use, how much reasoning to allocate, what to reuse between requests, how to supply documents and how to access the model in an enterprise environment.

| Topic | Architectural question |
| --- | --- |
| Model Selection | Which model meets quality, cost and latency requirements? |
| Extended Thinking | Is additional reasoning needed? |
| Prompt Caching | Which computational prefix can I reuse? |
| Multimodal Input | Which format preserves the evidence? |
| Citations | How can claims be traced to their sources? |
| Files API | How can an uploaded file be reused? |
| Code Execution | Which operations need actual execution? |
| Cloud Deployment | Which infrastructure provides access to the model? |

### How to use this chapter

This text replaces pages 27–32 of the Foundations handbook and incorporates the additional explanations from the discussion. “Technical extension” boxes mark details useful in implementation but secondary to architectural principles. They are not official exclusions from the Professional exam blueprint.

The diagrams are static vector reconstructions of the chat visualizations. API examples are illustrative and use placeholders; adapt them to the actual model, SDK/API version and provider. Sources appear at the end.

Quick index · Model Selection 2–3 · Thinking 4–6 · Prompt Caching 7–15 · Multimodal and Citations 16–17 · Files API and Code Execution 18–20 · Cloud 21–23 · Scenarios 24–25 · Review 26–27 · Sources 28.

CHAPTER 7 / FOUNDATIONS

## 1 · Model Selection

Not every request warrants the same model. The Claude families historically presented in the course describe a general orientation, not a permanent ranking: capabilities, speed and price may change across versions.

| Family | Characteristics | Examples |
| --- | --- | --- |
| Haiku | Speed and lower cost | Classification, routing, simple extraction |
| Sonnet | Balance of quality, cost and latency | Coding, RAG, enterprise assistants, Tool Use |
| Opus | Complex tasks and higher capability | Planning, ambiguous analysis and architecture |

### Example: InterSystems IRIS assistant

| Request | Candidate family |
| --- | --- |
| Classify an error or extract its code from a log | Haiku |
| Analyze a Business Process or generate SQL | Sonnet |
| Find a distributed root cause or design a new architecture | Opus |

![](assets/en/chapter-07/figure-01.png)

The router may use deterministic rules (e.g. by endpoint type) or an LLM classifier. Its output does not directly select credentials or permissions: the application maps the family to an allowed model ID.

```
{
  "task": "log_classification",
  "complexity": "low",
  "selected_family": "haiku"
}
```

Key principle. Select the least expensive model that meets measured requirements; evaluate router errors too.

CHAPTER 7 / FOUNDATIONS

## 1.1 · Model Escalation and real cost

Instead of always choosing a model in advance, you can start with an inexpensive model and switch to a more capable one when a check finds an unacceptable result. This is a workflow with a fallback condition.

![](assets/en/chapter-07/figure-02.png)

If the first model returns valid JSON with semantically incorrect values, and the validator checks only syntax, escalation will not happen. A reliable check must measure the actual requirement. Do not retry indefinitely: set cost, attempt and time limits.

### Static version of the chat simulator

Assume the first model costs 1 unit per request and the stronger model 4. A second call is needed in 25% of cases. The average cost is 1 + 0.25 × 4 = 2 units, compared with 4 if the stronger model is always used.

![](assets/en/chapter-07/figure-03.png)

| Escalation | Average cost | Savings vs 4 |
| --- | --- | --- |
| 0% | 1.00 | 75% |
| 25% | 2.00 | 50% |
| 50% | 3.00 | 25% |
| 75% | 4.00 | 0% |
| 100% | 5.00 | −25% |

General formula: C = initial cost + escalation probability × fallback cost. The comparison excludes routing, validation, additional retries and human review. In production, also measure p95 latency, error rate and cost per correctly completed task.

Key principle. Do not optimize token price in isolation: optimize cost per useful, verified result.

CHAPTER 7 / FOUNDATIONS

## 2 · Extended Thinking

Extended Thinking allows Claude to devote additional processing to reasoning before answering or, where supported, between tool calls. It may improve complex tasks, but can increase token usage, cost and latency. It is not an agent, a tool or a RAG system.

![](assets/en/chapter-07/figure-04.png)

### IRIS example: duplicate HL7 messages

Request: “An IRIS Production creates duplicates during retries after a timeout. Identify the causes and propose a strategy.” The task requires relating idempotency, timeouts after commit, concurrency, Business Operation retries, unique identifiers and transaction boundaries. Thinking can help compare hypotheses. Extracting only OBR.21 from an HL7 message probably does not need it.

### Explicit-budget configuration (historical)

```
response = client.messages.create(
    model=MODEL_ID,
    max_tokens=8000,
    thinking={"type": "enabled", "budget_tokens": 4000},
    messages=[{"role": "user", "content": "Analyze the problem..."}]
)
```

In this mode, budget_tokens caps manual reasoning and may not be fully consumed. max_tokens limits total request output: the 4,000 thinking tokens are not added on top of the 8,000. Respect the relationship between budget and maximum for the selected mode.

Technical extension · not an exam priority. Current documentation distinguishes manual and adaptive Thinking: on models that support it, use thinking={"type":"adaptive"} and, where available, output_config={"effort":"medium"}. Manual budgets are deprecated or unavailable on some versions. Do not treat a signature as universal; check compatibility with sampling, prefill and tool_choice. [S2–S3]

CHAPTER 7 / FOUNDATIONS

## 2.1 · Thinking and Redacted Thinking blocks

The Messages API returns a list of blocks, not a string. A thinking block contains the reasoning made available by the API, often summarized, and an opaque signature. A redacted_thinking block represents a portion safety-redacted; its data field contains unreadable encrypted data. It is not an error and does not necessarily mean the final answer was censored.

```
{
  "role": "assistant",
  "content": [
    {"type": "thinking", "thinking": "...", "signature": "..."},
    {"type": "redacted_thinking", "data": "EmwKAhgBEgy3..."},
    {"type": "text", "text": "Possible retry problem."}
  ],
  "stop_reason": "end_turn"
}
```

| Block | Application responsibility |
| --- | --- |
| thinking | Preserve block and signature where required; do not treat it as a complete trace. |
| redacted_thinking | Do not decrypt, display or edit; resend unchanged when required. |
| text | Display final text and retain any citations. |
| tool_use | Validate, authorize and execute the client tool. |

The expression response.content[0].text is not general: the first block may be thinking. To display text only, filter by type; to continue the protocol, preserve the original structure.

```
for block in response.content:
    if block.type == "text":
        print(block.text)
```

Technical extension · not an exam priority. Redacted Thinking is opaque provider content. It is not a way to obtain the complete chain of thought. On compatible models, display: "omitted" is a separate choice that omits thinking text while retaining information needed by the protocol. Preservation rules depend on model and turn; during Tool Use resend the required blocks exactly as received. [S2–S3]

CHAPTER 7 / FOUNDATIONS

## 2.2 · Thinking with Tool Use

Thinking may precede a tool call. The application remains responsible for executing a client tool: Claude merely claiming to have performed a lookup is insufficient.

![](assets/en/chapter-07/figure-05.png)

Continuation example: the application saves the original assistant message, including thinking (and redacted_thinking, if present), executes the tool and appends the result in a user message linked by the call ID.

```
{"role":"assistant","content":[
  {"type":"thinking","thinking":"...","signature":"..."},
  {"type":"tool_use","id":"toolu_123",
   "name":"get_order_history","input":{"order_id":123}}
]}
{"role":"user","content":[
  {"type":"tool_result","tool_use_id":"toolu_123",
   "content":"Two inserts share the same request ID."}
]}
```

### Diagnose the problem before enabling Thinking

| Problem | Intervention |
| --- | --- |
| Information is missing or RAG fails to retrieve the document | Retrieval / Tool Use; fix the index |
| Hard reasoning over available evidence | Extended Thinking |
| JSON violates schema | Structured Outputs + validation |
| Exact calculation required | Code Execution / deterministic tool |
| Unauthorized action | Runtime controls |

Key principle. Thinking may improve reasoning, not access to information, authorization or deterministic correctness. Measure improvement against a baseline.

CHAPTER 7 / FOUNDATIONS

</source-material>
