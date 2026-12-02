# 1. API, context, and structured output

[← Architect guide](../../README.md) · [Decision matrix](../../DECISIONS.md) · [Sources](../../SOURCES.md)

[← Guide](README.md) · [Next: prompts and evaluation →](02-prompt-evaluation.md)


**Illustrated study card:**

![Foundations study card 02: API state, message blocks, and budgets](../../study-diagrams/full-course/images/02-foundations-api-state-and-budgets.png)

## The contract that matters

The Messages API is stateless with respect to the conversation: usable context is the context included in the request. Your application stores the history and builds the context to send. This is not a statement about service data retention, nor does it mean every Claude product has the same session model.

A typical web architecture is `client → application backend → provider → backend → client`. Provider credentials belong on the backend, where user authentication, access controls, and budgets are enforced. The browser should not receive the application's secret API key.

A request selects a `model`, supplies `messages`, and sets a generation ceiling with `max_tokens`; global instructions go in `system`. The response contains content, usage, and a stop reason. **Do not treat output as a single string:** `content` is a sequence of blocks that may represent text, tool calls, thinking, or server-side tool results.

The first tutorial's `content[0].text` shortcut is appropriate only when you know the first block is text and that block is all you need. In the general case, inspect block types and preserve the complete structure.

## State: store, select, and send again

A basic chat loop appends the user message, calls the model, stores the assistant content, appends the follow-up, and calls again. Omitting the previous answer removes the follow-up's reference. Saving only the text of a tool call loses the contract needed to associate its result.

**Engineering application.** Separate persistent history from the context sent on a particular turn. You can retain complete history while sending a selection or summary, provided you preserve the goal, constraints, decisions, and necessary tool-call/result pairs. Do not cut a tool sequence in half. Summaries can lose details: keep precision-critical data such as identifiers, authorizations, and verified results in external state.

Caching does not replace state management: it reduces repeated processing of resubmitted input rather than creating implicit conversation memory.

## Budgets and stop reasons

`max_tokens` is a ceiling, not a target length. Exhausting it can leave an answer incomplete even when the text looks plausible. The output budget is also distinct from the context window, which limits the information the model can handle under the rules of the particular version.

| Messages API signal | Operational meaning |
| --- | --- |
| `end_turn` | The model's turn ended; content still needs validation. |
| `tool_use` | The model requests application-side execution; continue the tool loop. |
| `max_tokens` | The ceiling was reached; handle possible truncation. |
| `stop_sequence` | A configured stop sequence was encountered. |

These are the central course cases, not an exhaustive list of future values or other providers' values.

Temperature changes the sampling distribution. Lower temperature generally reduces variability; **it does not guarantee truth or absolute determinism**. It cannot fix missing evidence, an incorrect schema, or insufficient reasoning. Supported ranges and compatibility depend on the model and thinking mode.

## Streaming: responsiveness and integrity are separate concerns

Streaming shows content before the entire message is ready. It improves perceived waiting time without eliminating generation work. The logical structure remains message → blocks → deltas → completion. Deltas can have different types: not all are text intended for the user.

The SDK can assemble the final message while you forward text to the UI. Use the completed message for history and downstream logic. If the stream is interrupted, do not automatically promote its partial buffer to a valid answer.

**Engineering application.** When tool arguments are streaming, do not execute an irreversible operation based on a JSON fragment. First obtain complete arguments, validate them, and authorize the operation. Fine-grained tool streaming can expose fragments before they form valid JSON: useful for responsiveness, but additional error-handling work.

## Structured data: three separate levels

1. **Presentation:** no preamble, code fences, or extra text.
2. **Syntax and schema:** parseable JSON with the required fields and types.
3. **Semantics:** correct values supported by the source.

Passing one level does not imply passing the next. JSON containing an invented amount is still wrong.

The courses demonstrate two recipes:

| Recipe | Mechanism | Limitation |
| --- | --- | --- |
| Assistant prefill + stop sequence | Supply the beginning of the output and stop generation before an unwanted closing sequence. | Format steering, not proof of schema compliance; model-dependent compatibility. |
| Tool as an extraction schema | Define the desired data as `input_schema`, require that tool, and read its `input`. | Requires schema and validation; forced tool choice does not make the values true. |

With prefill, the model continues from the exact supplied endpoint: if the prefix is part of the data, concatenate it with the generated output. The stop sequence is not included in the returned text. Avoid stopping on a string that may legitimately occur inside the data.

Tool-based extraction can end after reading the arguments if the application does not continue the conversation. If you continue a history containing that call, respect the tool-result contract. The extraction example is not a general exception to the tool loop.

**Version limitation.** These historical recipes are not a complete comparison with current structured-output features. When implementing, verify the schema mechanism supported by the model/provider; do not assume prefill works with thinking.

## Checkpoint

An extractor returns valid JSON but truncates some lists and invents missing values. Will lowering temperature solve it? No: separately check `stop_reason` and budgets, schema and required fields, missing-data instructions, and source fidelity. Parseability measures only part of the problem.

## Sources

- [Accessing the API](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/003-accessing-the-api.md)
- [Multi-Turn conversations](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/006-multi-turn-conversations.md)
- [Temperature](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/010-temperature.md)
- [Response streaming](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/012-response-streaming.md)
- [Structured data](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/013-structured-data.md)
- [Tools for structured data](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/06-tool-use-with-claude/042-tools-for-structured-data.md)

Source pages include captions and time references where available.

## Professional extension

[Model selection prompting and output format](../../Professional/01-guide.md#4-model-selection-prompting-and-output-format) · [Context engineering and progressive disclosure](../../Professional/01-guide.md#5-context-engineering-and-progressive-disclosure) · [Optimisation and experimental comparison](../../Professional/01-guide.md#12-optimisation-and-experimental-comparison). Read these sections for the additional architectural conditions and version clarifications; the prerequisite mechanics above are not repeated there.
