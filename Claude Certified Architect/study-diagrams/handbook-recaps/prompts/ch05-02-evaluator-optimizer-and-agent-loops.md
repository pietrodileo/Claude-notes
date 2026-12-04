# 21/40 · Chapter 05 · EVALUATOR-OPTIMIZER AND AGENT LOOPS

Target image filename: images/ch05-02-evaluator-optimizer-and-agent-loops.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Upper two comparison panels show revision loop and investigation loop. Lower HL7 trace → code → diagnosis example. Distinguish an evaluator from a tool observation using different icons.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 05 RECAP | 02/04
EVALUATOR-OPTIMIZER AND AGENT LOOPS

1 · EVALUATOR-OPTIMIZER
Generate a candidate, evaluate it against explicit criteria and revise with feedback. Limit revisions and preserve a stopping rule. Useful feedback must identify what needs improvement.
2 · AGENT LOOP
Decide → Act → Observe → Decide again.
The runtime executes tools and returns observations. Claude selects the next step from the current evidence and objective.
3 · DIFFERENT FEEDBACK SOURCES
An evaluator judges a candidate. Environmental feedback reports real tool results, tests or system state. A confident model statement is not external ground truth.
4 · DESIGN USEFUL TOOLS
Clear descriptions, arguments and observations help the agent act correctly. Balance task-specific tools with composable operations. Validate tool requests and results.
HANDBOOK EXAMPLES
REST documentation: revise against technical criteria.
Image-to-CAD: verify the resulting artifact.
HL7 investigation: read a trace, inspect code and explain the diagnosed failure.
REMEMBER
Runtime revision is different from offline evaluation of an architecture. Agentic iteration remains subject to real evidence, permissions and budgets.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 3961–4184.
Place this image in the Chapter 5 recap group, in position 2/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 6. Evaluator-optimizer: feedback at runtime

A generator creates a draft; an evaluator compares it against explicit criteria; an optimizer revises it using feedback. The roles can use the same model with different prompts: distinct models are not required. The runtime limits iterations.

![](assets/en/chapter-05/image8.png)

Figure 8. Application-controlled revision loop.

### Example: REST API technical documentation

```
GENERATOR:
Generate API documentation: endpoint, HTTP method,
parameters, authentication, response and error handling.

EVALUATOR:
Compare the documentation with source code and requirements.
Check completeness and correctness.
Identify missing or fabricated information.
Return an assessment and specific feedback.
{
  "passed": false,
  "score": 7,
  "feedback": [
    "HTTP 409 response is missing",
    "The episode_id parameter is required",
    "Access control is not documented"
  ]
}
```

A score alone is insufficient: feedback must specify changes and be grounded in sources rather than the evaluator’s stylistic preferences.

11  /  CORE

## 6.1 Revision, CAD and evaluation

```
OPTIMIZER:
Revise the previous documentation.
Correct issues identified by the evaluator without
introducing information absent from the source code.
<feedback> ... </feedback>
# Pseudocode: at most 3 revisions, evaluate each version
draft = generate(source_code)
for revision in range(4):
    evaluation = evaluate(source_code, draft)
    if evaluation["passed"]:
        return draft
    if revision == 3:
        return escalate_for_review(draft)
    draft = improve(source_code, draft, evaluation["feedback"])
```

### Handbook example: image → CAD

![](assets/en/chapter-05/image9.png)

Figure 9. The first rendering is too short and lacks the hole; feedback guides a correction.

The generator writes the CAD model; a program renders it; the evaluator compares the observable result with the original image. Assess the actual result, not the generator’s claim. If judgment is too subjective, a loop may only appear to converge; define acceptance criteria and limits.

| Evaluation (ch. 2) | Evaluator-optimizer (ch. 5) |
| --- | --- |
| Measures system behavior | Assesses current request output |
| Typically a test dataset | One operational run |
| Improves or compares versions | Improves the current response |
| Typically development and verification | Part of the workflow |

KEY TAKEAWAY  Actionable feedback and clear criteria justify the loop; LLM judgment remains fallible.

12  /  CORE

## 7. Agent loop: decide, act, observe

An agent receives a goal, context and tools. The model chooses a next action; the runtime executes authorized operations; results update the context; the model decides again. The path depends on observations. There is no Messages API message type named agent: a custom agent can use ordinary API calls and the tool use loop from chapter 3.

![](assets/en/chapter-05/image10.png)

Figure 10. The agent loop combines model decisions, execution and feedback.

### Example: HL7 Production error

```
USER:
Why was HL7 message 12345 not processed
correctly by the Production?

TOOLS:
get_message_trace(message_id)
read_class_source(class_name)
get_production_config(component)
search_documentation(query)
```

The application sends the user message and tool schemas (name, description, input_schema) to the model. The runtime validates identity, permissions and arguments before each execution. The next two pages show the message exchange; tool IDs are fictional.

KEY TAKEAWAY  Claude chooses; the runtime executes and verifies; the environment supplies evidence.

13  /  CORE

## 7.1 API messages: HL7 investigation

### Iteration 1 — read the trace

```
{
  "role": "assistant",
  "content": [{"type": "tool_use", "id": "toolu_01",
    "name": "get_message_trace",
    "input": {"message_id": "12345"}}]
}
```

The API response has stop_reason = tool_use. The backend preserves the entire assistant content, executes the tool and appends the result as a user message associated with the same ID.

```
{
  "role": "user",
  "content": [{"type": "tool_result",
    "tool_use_id": "toolu_01",
    "content": "ERROR #5002 INVALID OREF in MessageProcessor"}]
}
```

### Iteration 2 — inspect the code

Claude now knows where to investigate and chooses to read the relevant class. The next request includes the necessary history, not just the new message.

```
{
  "role": "assistant",
  "content": [{"type": "tool_use", "id": "toolu_02",
    "name": "read_class_source",
    "input": {"class_name": "MessageProcessor"}}]
}
{
  "role": "user",
  "content": [{"type": "tool_result",
    "tool_use_id": "toolu_02",
    "content": "Set patient = ..FindPatient(patientId)\nSet name = patient.Name"}]
}
```

The code accesses patient.Name without checking the returned reference. This is a clue, not yet a proven diagnosis. If the call fails, return a tool_result with is_error: true and useful error information without secrets.

14  /  CORE

## 7.2 From diagnosis to the application loop

### Iteration 3 and final response

Claude may read the Production configuration or FindPatient() to determine when it returns an invalid reference. If evidence confirms the hypothesis, it may produce a final answer like the following.

```
The cause is access to the Name property of an
invalid object reference. FindPatient does not always
return a valid object and the caller does not check it.
Add a $IsObject check before accessing the property.
```

### Pseudocode: agent loop with client tools

```
messages = [{"role": "user", "content": user_request}]
for step in range(MAX_STEPS):
    response = call_claude(messages, tools)
    messages.append({"role": "assistant",
                     "content": response.content})
    if response.stop_reason == "end_turn":
        return validate_final_result(response)
    if response.stop_reason != "tool_use":
        return handle_unexpected_stop(response)
    results = []
    for block in response.content:
        if block.type == "tool_use":
            result = execute_authorized_tool(block)
            results.append({"type": "tool_result",
                            "tool_use_id": block.id,
                            "content": result.content,
                            "is_error": result.is_error})
    messages.append({"role": "user", "content": results})
return escalate()
```

Helper functions are illustrative, not SDK methods. Iterate over all tool_use blocks and preserve the full response, not content[0].text. One response may contain text and several tools. Associate every result with the correct ID in the following user message. This loop assumes client tools and complete responses; server-side modes require specific handling (section 10).

15  /  CORE

## 8. Tool design and observations

### Specific or composable tools?

| Ad hoc coding tools | Generic coding tools |
| --- | --- |
| fix_null_pointer_error() | read_file() |
| refactor_python_class() | search_files() |
| add_rest_endpoint() | edit_file() |
| fix_sql_performance() | execute_command() |
| update_readme() | Combination of the above |

The second approach is more flexible: Claude Code combines reading, searching, shell and editing without a dedicated tool for every refactoring. But generic tools broaden the action surface. A billing assistant may instead use get_invoice(), calculate_refund(), submit_refund_request() to enforce business rules and permissions; it does not need unlimited shell or SQL access. Choose the smallest useful abstraction and clearly describe the contract, constraints and result.

### Environmental feedback and ground truth

An agent modifying an ObjectScript class must not merely say “I fixed the code and it now works.” It needs an observable environmental result, for example a tool returning:

```
{"compilation": "success", "tests_passed": 24,
 "tests_failed": 0}
{"compilation": "failed",
 "error": "Method FindPatient does not exist"}
```

The second result allows the next step to be adapted. The first proves what the tests cover, not the absence of all bugs. Bind evidence to the exact tested version and check that tests were not weakened. The agent needs to observe the current state; do not assume an action succeeded.

![](assets/en/chapter-05/image11.png)

Figure 11. Computer use: after a click, observe the updated screenshot before deciding again.

The model proposes mouse/keyboard input, the controlled environment executes it and returns screenshots. A click may open a page, produce an error or do nothing. The same applies to APIs, databases and file systems.

16  /  FURTHER STUDY

</source-material>
