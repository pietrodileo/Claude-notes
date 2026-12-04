# 22/40 · Chapter 05 · TURN COMPLETION, RUN STATES AND STOP CONDITIONS

Target image filename: images/ch05-03-turn-completion-run-states-and-stop-conditions.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four top panels, two swimlanes for prompt guidance and runtime enforcement, plus a bounded loop with success, failure and escalation exits. No arrow equating end_turn with verified success.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 05 RECAP | 03/04
TURN COMPLETION, RUN STATES AND STOP CONDITIONS

1 · TRANSPORT AND TURN
A streaming response can finish while the application task remains incomplete. end_turn ends the assistant turn; it does not independently prove task success.
2 · CONTROL THE RUN
Define observable success criteria, maximum calls, cost, timeout and repeated-failure limits. The system prompt communicates them; runtime code enforces the applicable limits.
3 · HANDLE STOP REASONS
tool_use continues the client-tool loop. max_tokens needs truncation handling. Version-dependent server-tool cases can use pause_turn. stop_sequences delimit output rather than expressing business completion.
4 · RECORD TERMINAL STATES
Distinguish success, failure, cancellation, budget exhaustion and escalation. Verify success deterministically where possible. If a write times out, reconcile unknown state before retrying.
TWO CONTROL LAYERS
Prompt → Explain the goal and stop criteria.
Runtime → Track observations and enforce limits.
RECOVERY CHECK
An early end_turn may require another bounded application step or escalation under explicit criteria.
REMEMBER
One user request may involve several model calls. The runtime owns the run lifecycle.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 4185–4461.
Place this image in the Chapter 5 recap group, in position 3/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 9. Streaming: what does end_turn really mean?

Operational extension of chapters 1, 3 and 5. When you send Claude a message and the answer streams progressively, the visible end of streaming does not by itself reveal the technical reason for termination. A naturally completed API response normally has end_turn; a stream can also finish because a tool must run or generation is truncated.

### Case 1 — simple conversation

```
USER: Explain RAG.
ASSISTANT: RAG is a technique that enables...
```

![](assets/en/chapter-05/image12.png)

Figure 12. Simplified SSE sequence for a text response.

```
event: content_block_delta
data: {"type":"content_block_delta","index":0,
       "delta":{"type":"text_delta","text":"RAG"}}
...
event: message_delta
data: {"type":"message_delta",
       "delta":{"stop_reason":"end_turn","stop_sequence":null}}
event: message_stop
data: {"type":"message_stop"}
```

Actual events may include multiple blocks, deltas, pings and errors. message_stop normally concludes the streamed message; stop_reason explains why generation ended (in the message_delta event). On connection loss or error, do not assume the message is complete. Assemble the final message with the SDK before using it as loop input; never perform an irreversible action from partial JSON arguments.

17  /  FURTHER STUDY

## 9.1 One user message, five API calls

Case 2 — “Analyze my repository, fix the bug and run the tests.” In a client-tool loop, what appears in the UI as one continuous response may consist of five distinct streams coordinated by the runtime.

![](assets/en/chapter-05/image13.png)

Figure 13. Each API call has its own stop_reason and stream.

| Call | Action / observation | stop_reason |
| --- | --- | --- |
| 1 | list_files() → file list | tool_use |
| 2 | read_file() → source code | tool_use |
| 3 | edit_file() → change | tool_use |
| 4 | run_tests() → 24 passed | tool_use |
| 5 | “I fixed the bug. All tests passed.” | end_turn |

Each stream normally ends with message_stop, even when stop_reason is tool_use. The runtime executes the requested tool and sends tool_result, then starts another stream. The frontend may combine text, progress and tool outcomes in a continuous view. The exact internal stop_reason of Claude Code or Claude web cannot be inferred merely from the UI stopping: this diagram illustrates a custom integration, not a claim about their internal implementation.

KEY TAKEAWAY  message_stop ≠ end_turn ≠ end of agent run ≠ task success.

18  /  CORE

## 10. Stop reasons and end of the agent run

| API signal | Interpretation / action |
| --- | --- |
| end_turn | Natural end of response. May close the simple loop. |
| tool_use | Execute authorized client tools and return their results. |
| max_tokens | Generation limit reached: handle possible truncation. |
| stop_sequence | A configured stop sequence was emitted. |
| pause_turn | Server-side loop paused; continue per the protocol. |
| refusal | The model declined to respond: handle the state. |
| model_context_window_exceeded | Context exhausted: treat result as truncated. |

### Basic loop: end_turn as the normal exit

```
while True:   # illustrative; add hard limits in production
    response = call_claude(messages)
    save_assistant_message(response)
    if response.stop_reason == "tool_use":
        execute_tools_and_append_results()
    elif response.stop_reason == "end_turn":
        return response
    else:
        return handle_other_stop_reason(response)
```

In a simple loop, end_turn indicates no further calls are requested for that turn, and the runtime returns the response. It does not imply correctness or success. The application may instead verify the result, continue with a new user message, request input, or terminate with a different status.

### Further study: server tools and pause_turn

The five-call example assumes client tools. Server tools may run at the provider during a response; they do not always require an application round trip. For pause_turn, resend the assistant content unchanged with the relevant configuration, without a new user message; preserve the container ID when required. Values and support depend on mode and version: consult Anthropic documentation. Do not equate pause_turn with end_turn or an application timeout.

19  /  CORE

## 11. Stop conditions: two layers of control

The crucial distinction: stop_reason describes why a single generation ended; success conditions define what makes a task successful; stop conditions define when to stop or suspend a run, including without success. Developers choose criteria based on the use case and consequences of errors. The runtime enforces them.

### Layer 1 — communicate them in the system prompt

```
SYSTEM:
You are an InterSystems IRIS debugging agent.
<objective>
Identify and fix the reported bug.
</objective>
<success_conditions>
- The code has been corrected.
- Compilation finishes without errors.
- All required tests pass.
</success_conditions>
<stop_conditions>
- The goal has been achieved and verified.
- Essential information is missing.
- You do not have the required permissions.
- You fail to make progress after repeated attempts.
</stop_conditions>
Do not claim success without verifying tests.
```

### Layer 2 — runtime configuration

```
MAX_ITERATIONS = 15
MAX_DURATION_SECONDS = 120
MAX_COST_USD = 0.50
{
  "max_iterations": 15, "timeout_seconds": 120,
  "max_cost_usd": 0.50, "max_consecutive_failures": 3,
  "require_successful_compilation": true,
  "require_all_tests_passed": true
}
```

The JSON is application configuration, not a native Messages API parameter. Numbers are illustrative, not universal recommendations. Hard budgets must be enforced before and during calls and tools (timeouts, cancellation and remaining-cost estimation), not only checked afterward. You can communicate remaining budget to help the model plan, but do not rely on voluntary compliance.

20  /  CORE

## 11.1 If Claude returns end_turn too early

Suppose Claude edits a class and ends the turn with this API response (essential fields, omitting ID, model and usage). But the backend knows tests have not run.

```
{
  "role": "assistant",
  "content": [{"type": "text", "text": "I fixed the bug."}],
  "stop_reason": "end_turn"
}
```

![](assets/en/chapter-05/image14.png)

Figure 14. After end_turn, the runtime may finish, continue or escalate.

To continue, preserve the assistant message in history with role and content (not stop_reason), then append a new user message containing specific feedback. This is a new model turn but may belong to the same application agent run.

```
{
  "role": "user",
  "content": "The change was made, but tests have not been run. Success conditions are not met. Run the tests and verify the result."
}
{
  "role": "assistant",
  "content": [{"type": "tool_use", "id": "toolu_04",
    "name": "run_tests", "input": {}}],
  "stop_reason": "tool_use"
}
```

The tool runs and its result is returned using the normal protocol. Continuing after end_turn is not always necessary: it is an optional architectural control. If the model is blocked or conditions cannot be verified, ask for clarification or escalate rather than repeat without new information.

21  /  CORE

## 11.2 Robust loop and observable criteria

```
# Pseudocode: client tools; helper functions are illustrative
for iteration in range(MAX_ITERATIONS):
    if timeout_exceeded():
        return "TIMEOUT"
    if budget_exceeded():
        return "BUDGET_EXCEEDED"
    response = call_claude(messages, tools, remaining_budget)
    save_assistant_message(response)  # role + full content
    if response.stop_reason == "tool_use":
        results = execute_authorized_tools(response)
        save_tool_results(results)  # paired user message
        update_application_state(results)
        if unrecoverable_failure():
            return "FAILED"
        if no_progress_limit_reached():
            return "ESCALATED"
    elif response.stop_reason == "end_turn":
        if success_conditions_met():
            return "SUCCESS"
        if requires_human_intervention():
            return "ESCALATED"
        if needs_user_input():
            return "NEEDS_INPUT"
        messages.append({"role": "user",
                         "content": build_validation_feedback()})
    else:
        return handle_other_stop_reason(response)
return "MAX_ITERATIONS_REACHED"
```

### Deterministic verification of success conditions

```
def success_conditions_met():
    return (
        state.required_changes_present
        and state.compilation_successful
        and state.tests_executed
        and state.tests_failed == 0
        and state.required_tests_passed
        and state.tested_revision == state.current_revision
    )
```

State derives from actual tool results and backend checks, not Claude’s claims. Zero failed tests does not establish that the required tests were run. After later changes invalidate stale test results. If quality criteria are not deterministic, use explicit evaluators and, in critical cases, human review.

This pseudocode is a teaching extension: production code must also handle cancellation, network errors, bounded retries, permissions, persistent state and per-tool budget checks.

22  /  CORE

## 11.3 Run states, recovery and escalation

| Application state | Meaning |
| --- | --- |
| SUCCESS | Goal achieved and verified |
| TIMEOUT | Time limit exhausted |
| MAX_ITERATIONS_REACHED | Maximum iterations reached |
| BUDGET_EXCEEDED | Cost budget exhausted |
| NEEDS_INPUT | Essential input missing; pause and ask |
| ESCALATED | Human intervention or approval required |
| FAILED | Unrecoverable error |

These states are defined by the application, not stop_reason values. A run can finish unsuccessfully or pause and resume from a checkpoint. Preserve goals, constraints, verified state, IDs, tool results, completed actions and open questions. Distinguish reads, reversible writes and actions that are difficult to undo.

### Repeated failures and writes with unknown outcomes

```
{"error": "PERMISSION_DENIED"}
```

If the same permission error recurs without new information, do not retry indefinitely. Stop or hand the case to an authorized person. If a refund or payment request times out, do not assume it failed: use an idempotency key and verify actual state before retrying, according to the service contract. Do not claim success until confirmed.

### Further study: stop_sequences are not stop conditions

```
# Example request option
stop_sequences = ["[END]"]
# Example response metadata
{"stop_reason": "stop_sequence", "stop_sequence": "[END]"}
```

The sequence configures when generation stops if emitted, not the success of the process. It is distinct from a run budget and an acceptance criterion. The stop string is excluded from returned generated text.

23  /  CORE

## 11.4 Who controls what?

| Condition | System prompt | Runtime |
| --- | --- | --- |
| Goal | Describes | Verifies where possible |
| Quality criteria | Describes | Evaluates via rubric/review |
| Required tests | Requests | Runs/verifies evidence |
| Max iterations | Optional | Enforces |
| Cost budget | Optional | Enforces |
| Timeout | Optional | Enforces |
| Permissions | May describe | Enforces |
| Human approval | States when | Enforces the gate |

### How to choose the conditions

Start from requirements: define an acceptable and observable result. For a report: schema, required sections, sources and no unsupported claims. For a coding task: expected diff, compilation, tests on current revision. For a refund: eligibility, authorization, approval and service confirmation. For an investigation: sufficient evidence or explicit reporting of uncertainty.

Operational limits depend on SLAs, budget, risk and task distribution. Use telemetry on iterations, cost and latency to choose thresholds that allow progress without waste. Treat clarification requests as suspended states, not success. Save checkpoints and verify permissions before resuming. A timeout is a process limit; it does not automatically prove that a remote operation was canceled.

KEY TAKEAWAY  end_turn: natural response completion. Success conditions: verified goal. Stop conditions: termination or suspension. System prompt: instructions. Runtime: enforcement.

24  /  CORE

</source-material>
