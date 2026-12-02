# 3. Tool use: contract, execution, and errors

[← Architect guide](../../README.md) · [Decision matrix](../../DECISIONS.md) · [Sources](../../SOURCES.md)

[← Guide](README.md) · [Next: RAG →](04-rag-search.md)


**Illustrated study card:**

![Foundations study card 04: Execute the complete tool loop](../../study-diagrams/full-course/images/04-foundations-tool-loop.png)

## The model proposes; the runtime executes

A tool extends the model with current data, calculations, or actions. For a **client tool**, Claude produces the name and arguments; your code executes the function. Declaring a tool does not execute anything by itself.

Each tool has a `name`, `description`, and `input_schema`. The description should explain what it does, when to use it, what it returns, and essential constraints. Properties need names, types, and descriptions that disambiguate inputs: “date” is much less useful than “ISO 8601 timestamp with an offset.”

The schema and function must agree on required fields, units, allowed values, and defaults. Backend validation remains necessary: a declaration neither authorizes the caller nor establishes that the arguments make sense.

The reminder project illustrates the division of labor: the model interprets the request; reliable tools read the time, calculate a date, and perform the write. A longer prompt alone is a poor substitute for operational precision.

## The complete loop

```mermaid
sequenceDiagram
    participant A as Application
    participant C as Claude
    participant T as Application tool
    A->>C: messages + schemas
    C-->>A: assistant content containing tool_use
    Note over A: preserve all blocks
    A->>T: validate, authorize, execute
    T-->>A: result or error
    A->>C: history + user tool_result
    C-->>A: further requests or final answer
```

A `tool_use` block contains `id`, `name`, and `input`. The corresponding result is a `tool_result` block in a `user` message, with `tool_use_id` matching the received ID. Report execution errors as that call's result with `is_error: true`, rather than disguising failure as success.

Preserve the complete assistant message before adding results. Return a result for each call and, when several tools are requested in one message, group their results in the expected follow-up. Retain the schemas needed for historical calls and subsequent decisions.

**Instructional example, Messages API format:**

```json
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_example",
      "content": "{\"status\":\"not_found\"}",
      "is_error": true
    }
  ]
}
```

Do not locate tools through a fixed index such as `content[1]`: iterate over blocks and select `tool_use`. A response can contain text, multiple calls, and other blocks. Continue the loop until the model no longer requests execution or an application stop condition intervenes.

## Useful errors and authority

An error such as “timezone required” supports a corrected call; “generic error” provides little feedback. Results should support the next decision without exposing sensitive stack traces or secrets.

**Engineering application.** Use an allowlisted tool registry rather than dynamically executing arbitrary generated names. Authorize access using the user's identity and the resource. A plausible `customer_id` does not establish access to that customer.

Set turn, time, and cost limits, and distinguish recoverable from terminal failures. If a payment times out, you do not automatically know whether it executed: use idempotency and inspect state before retrying. The model must not invent confirmation when the result is missing.

## Parallelism starts with dependencies

Two independent reads can run together. “Calculate the deadline → create a reminder for that date” must be sequential. Multiple tool calls in one message can reduce round trips, but the application decides how to execute them while respecting dependencies and resource limits.

The Google Cloud course demonstrates a custom **batch tool** accepting several invocations. It groups requests but **does not guarantee concurrency**: the tutorial's synchronous `for` loop executes them one after another. Simultaneous execution requires a concurrent runtime, where the operations permit it.

The example also declares `arguments` as an object but calls `json.loads` on it. Make schema and implementation consistent. This guide preserves the architectural idea without copying that defect. The course's batch tool is not the Message Batches API for asynchronous request processing.

## Tool choice and streaming

In the course's Anthropic format, `auto` leaves the choice to the model, `any` requires a tool, and `tool` with `name` requires that specific tool. Forced choice supports schema-based extraction; it does not replace semantic validation and may have thinking-related restrictions.

Fine-grained tool streaming delivers arguments earlier, including incomplete or invalid JSON. Distinguish raw API events from SDK helpers: notebook wrapper names and options are not necessarily public API parameters. Do not treat the tutorial's `fine_grained=True` as a universal `messages.create` signature.

## Who implements what?

| Type | Schema | Execution |
| --- | --- | --- |
| Custom client tool | Application-defined. | Application or connected service. |
| Course text editor tool | Predefined, versioned specification. | Your filesystem implementation. |
| Computer use | Predefined, versioned specification. | Your controlled environment, input handling, and screenshots. |
| Server-side web search | Declared according to the provider contract. | Provider service; results and citations appear in dedicated blocks. |
| Server-side code execution | Declared according to the version. | Provider sandbox. |

“Built-in” may mean the model knows the schema without implying managed execution. This distinction determines trust boundaries and operational responsibility.

## Checkpoint

Claude returns two calls. Your dispatcher executes only the first and appends its result as assistant text. What must change? Iterate over all `tool_use` blocks, preserve the original message, execute authorized calls, return ID-linked results in a user message, and continue the loop. The failure is in the application protocol rather than model capability.

## Sources

- [Tool schemas](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/034-tool-schemas.md)
- [Handling message blocks](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/035-handling-message-blocks.md)
- [Sending tool results](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/036-sending-tool-results.md)
- [Implementing multiple turns](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/038-implementing-multiple-turns.md)
- [Fine grained tool calling](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/040-fine-grained-tool-calling.md)
- [The text edit tool](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/041-the-text-edit-tool.md)
- [The web search tool](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/042-the-web-search-tool.md)
- [The batch tool](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/06-tool-use-with-claude/041-the-batch-tool.md)

Source pages include captions and time references where available.

## Professional extension

[APIs MCP and delegation to other agents](../../Professional/01-guide.md#7-apis-mcp-and-delegation-to-other-agents) · [Least privilege identity and authorised actions](../../Professional/01-guide.md#8-least-privilege-identity-and-authorised-actions) · [Safety prompt injection and human review](../../Professional/01-guide.md#13-safety-prompt-injection-and-human-review). Read these sections for the additional architectural conditions and version clarifications; the prerequisite mechanics above are not repeated there.
