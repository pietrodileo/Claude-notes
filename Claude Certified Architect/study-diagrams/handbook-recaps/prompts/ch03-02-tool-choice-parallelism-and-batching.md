# 13/40 · Chapter 03 · TOOL CHOICE, PARALLELISM AND BATCHING

Target image filename: images/ch03-02-tool-choice-parallelism-and-batching.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Top numbered panels for choice and strict extraction. Lower three diagrams compare independent calls, dependent calls and offline message batches. Use exact tool-choice strings.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 03 RECAP | 02/04
TOOL CHOICE, PARALLELISM AND BATCHING

1 · CHOOSE THE SELECTION POLICY
With compatible configurations, auto lets the model decide; any requires a tool; tool selects a named tool; none disables tool use. Verify model and mode support.
2 · SEPARATE STRICTNESS
Strict Tool Use constrains arguments. Selection policy controls tool choice. A tool can also be used for structured extraction without implying a business write.
3 · PARALLELIZE INDEPENDENT WORK
Several tool_use blocks may appear in one response. Execute independent calls concurrently when safe, then return a corresponding result for every call.
4 · RESPECT DEPENDENCIES
If a later operation needs earlier output, use another step. Concurrent execution cannot remove a real data dependency.
THREE DIFFERENT MECHANISMS
Parallel Tool Use: multiple requested operations.
Custom Batch Tool: one application-defined tool handles a batch.
Message Batches: asynchronous processing of separate model requests.
DIAGRAM LABELS
Independent calls | Dependent calls | Batch requests | Matching results
REMEMBER
Measure latency and total work. Preserve IDs and handle individual failures instead of treating a group as one undifferentiated success.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 2456–2677.
Place this image in the Chapter 3 recap group, in position 2/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 5. Tool Choice

The tool\_choice parameter controls Claude’s freedom of choice. auto is the usual setting when tools are supplied. any and tool are forced modes available only on supported models and configurations. \[3\]



![](assets/en/chapter-03/image4.png)

Figure 4. Static version of the interactive selector. The tool column forces get\_appointment; any requires at least one tool, not necessarily both.

| **Mode** | **Behavior** |
| --- | --- |
| auto | Claude decides whether and which tool to use. |
| any | At least one tool, without specifying which. |
| tool | Forces the one specified by name. |
| none | Prevents tool use. |

```
{"tool_choice": {"type": "auto"}}
{"tool_choice": {"type": "any"}}
{"tool_choice": {"type": "tool", "name": "get_appointment"}}
{"tool_choice": {"type": "none"}}
```

**Version note (implementation detail):** current documentation states that manual Extended Thinking does not support any/tool and that some models reject them even without that mode. Where supported, forcing may skip thinking; use auto with explicit instructions if reasoning is needed before selection. Do not memorize a changing model matrix. \[3,5\]

## When to choose each mode?

Use auto for open-ended interactions; none for a text response without tools; any/tool when a structured step is needed and the configuration supports it. The mode neither authorizes an action nor guarantees the truth of values.

**IMPLEMENTATION DEEP DIVE**

## 5.1 Structured extraction with Tool Use

Recall Chapter 1. We want to extract an exam name, date and result from a medical report. Define a tool as an extraction interface, without necessarily calling an external service.

```
{
  "name": "extract_exam_data",
  "description": "Extract structured exam data.",
  "input_schema": {
    "type": "object",
    "properties": {
      "exam_name": {
        "type": "string"
      },
      "date": {
        "type": "string"
      },
      "result": {
        "type": "string"
      }
    },
    "required": [
      "exam_name",
      "date",
      "result"
    ]
  }
}
```

```
{
  "tool_choice": {
    "type": "tool",
    "name": "extract_exam_data"
  }
}
```

Read the tool\_use arguments. If extraction ends there, no dummy function needs to be executed. If we continue a conversation containing tool\_use, we must follow the protocol and return a tool\_result.

## Strict Tool Use and Structured Outputs

Forcing selection is not equivalent to enforcing the schema. In supported cases, strict: true constrains tool inputs to the supported schema; comply with its JSON Schema subset, e.g. additionalProperties: false for objects. For final JSON responses, Structured Outputs (output\_config.format) is a distinct feature. \[6–7\]

| **Control** | **Ensures** | **Does not ensure** |
| --- | --- | --- |
| tool\_choice | Tool selection (if supported) | Value correctness |
| strict: true | Supported schema compliance | Truth, authorization |
| Structured Outputs | JSON response shape | Faithfulness to source |
| Backend validation | Encoded rules | Untested semantic quality |

A medical report may omit its date. The illustrative schema requires a string, so in production explicitly define null or a missing-data policy. Do not invent a date just to satisfy the schema.

**CORE CONCEPT**

## 6. Parallel Tool Use: multiple calls

One turn can contain several tool\_use blocks. The user asks to compare the status of appointments 12345 and 67890. Claude might produce:

```
{
  "role": "assistant",
  "stop_reason": "tool_use",
  "content": [
    {
      "type": "tool_use",
      "id": "toolu_001",
      "name": "get_appointment",
      "input": {
        "appointment_id": "12345"
      }
    },
    {
      "type": "tool_use",
      "id": "toolu_002",
      "name": "get_appointment",
      "input": {
        "appointment_id": "67890"
      }
    }
  ]
}
```

The backend checks both access permissions, executes the independent reads and returns both results in the same user message:

```
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_001",
      "content": "{\"status\":\"CONFIRMED\"}"
    },
    {
      "type": "tool_result",
      "tool_use_id": "toolu_002",
      "content": "{\"status\":\"CANCELLED\"}"
    }
  ]
}
```

Claude can compare the two states. Association is by ID, not completion order. If a call fails, still return its error result; do not omit the block. \[2,8\]

Concurrency is a runtime decision. Even when Claude generates several requests in one turn, a synchronous dispatcher may execute them one at a time. Dependencies and service load determine actual concurrency.

**CORE CONCEPT**

## 6.1 Dependencies and latency



![](assets/en/chapter-03/image5.png)

Figure 5. Two reads can run concurrently; resolving an ID, reading appointments and cancelling one requires ordering and checks before the write.

A call that needs another call’s result must wait. Even calls with independent inputs may need coordination if they modify shared state.



![](assets/en/chapter-03/image6.png)

Figure 6. Two calls taking 3 and 2 seconds require 5 seconds in series and ideally 3 concurrently.

```
for tool in tool_calls:
    execute(tool)

# Concurrent execution (async-compatible tools)
results = await asyncio.gather(
    execute_async(tool_a),
    execute_async(tool_b)
)
```

Overhead, quotas and service limits can reduce the benefit. asyncio.gather is an implementation example; what matters for study is distinguishing dependencies, grouping and concurrency.

**IMPLEMENTATION DEEP DIVE**

## 6.2 Custom Batch Tool and Message Batches

The Claude with Google Cloud course cited in the handbook shows a Custom Batch Tool that accepts a list of operations. This is an interface choice: one tool call groups several internal invocations.

```
{
  "name": "batch_execute",
  "input": {
    "invocations": [
      {
        "name": "get_appointment",
        "arguments": {
          "appointment_id": "12345"
        }
      },
      {
        "name": "get_appointment",
        "arguments": {
          "appointment_id": "67890"
        }
      }
    ]
  }
}
```

| **Concept** | **Meaning** |
| --- | --- |
| Parallel Tool Use | Claude emits several calls in one turn. |
| Custom Batch Tool | One tool groups several backend operations. |
| Message Batches API | Asynchronous processing of multiple model requests. |

The synchronous for loop shown in the tutorial groups operations but executes them sequentially. Actual concurrency requires a concurrent runtime where operations permit it.

## Inconsistency in the original tutorial

The handbook (p. 13) notes that arguments is declared as a JSON object but the tutorial calls json.loads on it as if it were a string. If it is already a Python dictionary, it does not need decoding. This observation is reported by the handbook; the original notebook was not re-inspected for this revision.

```
# If arguments is an object:
args = invocation["arguments"]
# Do not call json.loads(args) on a dictionary.
```

**Remember:** do not confuse tool batching, runtime concurrency and the model request batch API. Do not let a batch dispatcher execute arbitrary names: validate every operation.

**CORE CONCEPT**

</source-material>
