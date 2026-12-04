# 20/40 · Chapter 05 · WORKFLOW PATTERNS AND CONTROL FLOW

Target image filename: images/ch05-01-workflow-patterns-and-control-flow.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Five illustrated pattern mini-diagrams across two rows. Numbered teaching panels explain workflow versus agent, chaining, parallelization and routing. Show sectioning/voting as alternatives within parallelization.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 05 RECAP | 01/04
WORKFLOW PATTERNS AND CONTROL FLOW

1 · WORKFLOW OR AGENT?
A workflow has a code-defined path. An agent dynamically selects actions from observations. Delegate autonomy according to uncertainty and the need for control.
2 · PROMPT CHAINING
Dependent stages consume earlier results. Contract extraction → Analysis → Report. Validate intermediate output with gates; pass only the context each stage needs.
3 · PARALLELIZATION
Independent tasks run concurrently. Sectioning divides work; voting compares independent attempts. Concurrency can reduce elapsed time while increasing total calls and cost.
4 · ROUTING
Classify the request and choose a suitable branch. Routing selects among paths; parallelization runs several independent paths. Model routing chooses a model appropriate to the task.
PATTERN LABELS
Chaining | Parallelization | Routing | Evaluator-optimizer | Agent loop
IRIS EXAMPLE
A fixed integration procedure can be a workflow. An open-ended production investigation may benefit from a bounded agent.
REMEMBER
Choose the simplest pattern that meets requirements. More autonomous control does not automatically improve quality, reliability or cost.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 3674–3960.
Place this image in the Chapter 5 recap group, in position 1/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
# Workflows and agents: how much autonomy is useful?

Chapter 5 · Expanded study handbook. This chapter replaces pages 20–22 of the Foundations handbook and incorporates the study discussion. IRIS examples are teaching simulations, not validated implementations or official exam questions. “Further study” sections extend the chapter; they are not asserted to be exam blueprint requirements.

### From components to architecture

Chapter 1: Messages API, context and Structured Outputs. Chapter 2: Prompt Engineering and Evaluation. Chapter 3: Tool Use and error handling. Chapter 4: RAG. Now we decide how to orchestrate these components: who chooses the next step, how results are assessed, and where constraints are enforced.

![](assets/en/chapter-05/image1.png)

Figure 1. The fundamental distinction is control over the execution path.

A workflow follows paths specified by the application; it may include branches, loops, and LLM-driven decisions. An agent dynamically chooses how to use tools to pursue a goal based on observations. The runtime still controls permissions, execution, and limits. A single tool call does not establish an agent; ten LLM calls can form an entirely predefined workflow.

KEY TAKEAWAY  Do not maximize autonomy: choose the simplest solution that satisfies the requirements.

02  /  CORE

## 1. Workflow vs agent: IRIS example

### Workflow: code defines the steps

An assistant analyzes Production errors. The application determines the steps in advance; Claude classifies the errors and generates the report.

```
errors = get_production_errors()
classification = call_claude(errors)
documentation = search_rag(classification)
report = call_claude(errors, documentation)
return report
```

### Agent: goal and tools

```
Identify the cause of the Production error
and suggest a solution.
Use the tools to gather evidence.
get_production_errors()
get_message_trace()
get_production_config()
read_class_source()
execute_readonly_sql()
search_documentation()
```

Claude may read errors, inspect the HL7 trace, examine an ObjectScript class, and verify configuration with SQL. For another error, it may choose a different order. The application does not impose a fixed sequence but validates all operations.

| Dimension | Workflow | Agent |
| --- | --- | --- |
| Path | Predefined | Dynamic |
| Orchestration | Application | Model within constraints |
| Predictability | Higher | Lower |
| Flexibility | Limited to path | Higher |
| Testing | Generally simpler | More complex |
| Latency/cost | More predictable | More variable |
| Tool use | Possible | Often central |

KEY TAKEAWAY  The criterion is who determines the path, not how many tools or LLM calls are used.

03  /  CORE

## 2. The core patterns

![](assets/en/chapter-05/image2.png)

Figure 2. Overview of the five patterns presented in the handbook (p. 20).

| Pattern | When to use | Trade-off |
| --- | --- | --- |
| Prompt chaining | Dependent, sequential tasks | Cumulative latency; propagated errors |
| Parallelization | Independent tasks or separate assessments | Cost of all branches; partial results |
| Routing | Known categories, different paths | Classification errors |
| Evaluator-optimizer | Useful feedback and explicit criteria | Iterations; imperfect judgment |
| Agent loop | Path emerges from observations | Less predictable cost and behavior |

The same architecture may combine several patterns. If one call with retrieval and a good prompt is sufficient, do not introduce a more complicated system. Measure the additional value against cost, latency, and reliability.

04  /  CORE

## 3. Prompt chaining: from contract to report

Prompt chaining divides a problem into simpler stages, using one stage’s output as the next stage’s input. It helps when generation and verification compete in one prompt or when stages have natural dependencies.

### A monolithic prompt

```
Read the contract, extract all deadlines,
verify clauses, identify penalties,
check compliance and generate a report.
```

![](assets/en/chapter-05/image3.png)

Figure 3. Three LLM calls and a deterministic gate.

### First call: extraction

```
SYSTEM:
You extract contractual information.
Extract only information present in the document.
USER:
<contract> ... </contract>
Return deadlines and clauses as JSON.
{
  "deadlines": [{
    "clause": "4.2",
    "date": "2027-01-31",
    "description": "Software delivery"
  }]
}
```

The backend checks the schema, required fields, date validity and references. A syntactically valid date is not necessarily supported by the clause: also check semantics. If validation fails, do not automatically propagate the result.

05  /  CORE

## 3.1 Gates, context and independent calls

### Second call: analysis

```
SYSTEM:
You are a contract analyst.
USER:
<extracted_data>
... previously generated JSON ...
</extracted_data>
<source_clauses>
... relevant original clauses ...
</source_clauses>
Identify the risks associated with the deadlines.
```

### Third call: report

```
SYSTEM: Generate a structured technical report.
USER: <analysis> ... </analysis>
<source_clauses> ... </source_clauses>
Use the evidence to write the required sections.
```

Each call may have its own system prompt and context. Keeping the same history is unnecessary if the application explicitly transfers the required data and evidence. The Messages API does not implicitly recover prior request context.

### Gate: intermediate check

```
# Pseudocode
extracted_data = call_claude(extraction_prompt)
if not validate_schema(extracted_data):
    raise ValidationError()
analysis = call_claude(
    build_analysis_prompt(extracted_data, source_clauses)
)
report = call_claude(
    build_report_prompt(analysis, source_clauses)
)
```

Do not use an LLM when a function is sufficient (parsing, schema, calculations). Latencies add up; an undetected early error propagates. In return, smaller tasks are easier to diagnose and test.

KEY TAKEAWAY  Chaining for known, dependent stages. Use a gate when a result must be checked before the next stage.

06  /  CORE

## 4. Parallelization: independent reviews

If tasks do not depend on one another, they can be executed simultaneously and their results aggregated. Example: reviewing a new IRIS REST API for security, performance and functional compliance.

![](assets/en/chapter-05/image4.png)

Figure 4. Fan-out to three specialized reviews; fan-in at the aggregator.

```
LLM 1 — Security
Analyze security only. Check authentication,
authorization, SQL injection and data exposure.

LLM 2 — Performance
Identify inefficient queries, redundant calls
and potential bottlenecks.

LLM 3 — Compliance
Compare implementation with specifications.
Identify unmet requirements.
```

The aggregator can be deterministic code (for example, merging and deduplicating structured findings) or an LLM that synthesizes results. Handle failed or incomplete branches: do not claim a complete review when a result is missing. Writes to shared state require coordination; independent reads are easier to parallelize.

```
# Pseudocode: concurrent requests
reviews = await asyncio.gather(
    review_security(code), review_performance(code),
    review_compliance(code, requirements)
)
report = aggregate(reviews)
```

07  /  CORE

## 4.1 Latency, costs and variations

The interactive chat example used 5 s for Security, 8 s for Performance, 6 s for Compliance, and 2 s for Aggregator. The figure reproduces its initial state as a static visualization.

![](assets/en/chapter-05/image5.png)

Figure 5. Sequential: 21 s. Parallel: 10 s. Theoretical latency reduction: 52.4%.

```
T_sequential = 5 + 8 + 6 + 2 = 21 s
T_parallel   = max(5, 8, 6) + 2 = 10 s
Reduction    = (21 - 10) / 21 = 52.4%
```

The formula excludes networking and orchestration overhead, concurrency limits and rate limits. Cost still includes every call: parallelization does not imply saving money. A synchronous for loop that invokes a service three times does not create concurrency.

### Further study: sectioning and voting

| Variant | How it works | Example |
| --- | --- | --- |
| Sectioning | Independent subtasks | Security, performance, compliance |
| Voting | Multiple assessments of the same task | Three classifiers on the same document |

Voting may help with moderation or vulnerability detection. Majority agreement is not a guarantee: similar models or prompts may share the same errors. Thresholds and aggregation rules must be evaluated on realistic cases. These variants appear in Anthropic’s patterns article but are not separate entries in the Foundations chapter table.

KEY TAKEAWAY  Parallelization for independent tasks or multiple perspectives, not tasks requiring a previous output.

08  /  CORE

## 5. Routing: choose the right branch

Routing classifies a request and sends it to the most appropriate workflow, prompt or model. It resembles message routing in an IRIS Production. Example: a hospital assistant for bookings, payments, reports and technical support.

![](assets/en/chapter-05/image6.png)

Figure 6. The router selects one branch, unlike fan-out.

```
SYSTEM: Classify the request into one category:
bookings, payments, reports, technical_support, unknown.
Return only the category as JSON.
USER: I cannot download the report.

ASSISTANT: {"category": "reports"}
# Pseudocode
category = classify(user_message)
if category == "bookings":
    return booking_workflow(user_message)
elif category == "payments":
    return payment_workflow(user_message)
elif category == "reports":
    return report_workflow(user_message)
elif category == "technical_support":
    return support_workflow(user_message)
else:
    return request_clarification()
```

The reports branch may have a dedicated system prompt and tools. The router selects a category, but alternatives and paths are defined by the developer: this is not necessarily an agent. Validate output categories and define fallbacks for ambiguous or out-of-domain input; permissions must still be enforced by the runtime.

09  /  CORE

## 5.1 Model routing and model selection

![](assets/en/chapter-05/image7.png)

Figure 7. Illustrative example: routing by complexity.

A simple request may be processed by Haiku, an intermediate one by Sonnet, and a complex one by Opus. This is a family-level guideline, not a universal mapping of capability or price. Available versions change; compare models on real tasks.

A smaller model may solve a particular problem perfectly. Conversely, a router that often selects insufficient models may introduce retries, escalation and unexpected costs. Measure cost per resolved task, not just price per token. The same logic applies to specialized prompts and tools.

### Routing vs parallelization

| Routing | Parallelization |
| --- | --- |
| Selects a suitable path | Executes several useful branches for one task |
| Example: report request | Example: security + performance review |
| Risk: incorrect branch | Risk: partial results or conflicts |
| Optimizes specialization and potentially cost | Optimizes latency or assessment diversity |

KEY TAKEAWAY  Recognizable categories and specialized paths: routing. Evaluate the classifier on real requests and handle uncertainty.

10  /  CORE

</source-material>
