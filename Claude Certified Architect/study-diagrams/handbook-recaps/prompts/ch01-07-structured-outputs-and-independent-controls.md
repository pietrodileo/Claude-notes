# 07/40 · Chapter 01 · STRUCTURED OUTPUTS AND INDEPENDENT CONTROLS

Target image filename: images/ch01-07-structured-outputs-and-independent-controls.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four numbered panels for quality layers, JSON outputs, strict tools and selection. Central two-axis matrix for tool choice versus argument constraints. Bottom refund extraction example.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 01 RECAP | 07/07
STRUCTURED OUTPUTS AND INDEPENDENT CONTROLS

1 · THREE QUALITY LAYERS
Presentation: data without extra prose.
Syntax and schema: valid JSON, fields and types.
Semantics: values supported by evidence.
2 · CHOOSE THE OUTPUT CHANNEL
JSON Outputs constrains supported final-text output to a schema. Strict Tool Use constrains tool arguments with strict: true on the tool definition.
3 · KEEP CONTROLS INDEPENDENT
Tool choice controls whether or which tool is selected. strict controls argument structure. required lists mandatory fields; it does not enable strict mode.
4 · HANDLE MISSING INFORMATION
Required means present, not known. Use supported nullable or optional fields and clarification paths. Never fabricate a missing amount or order ID.
HANDBOOK EXAMPLE
Source amount: EUR 49.90
amount = "49.90" → Wrong type.
amount = 200.00 → Wrong value.
amount = 49.9 → Still requires domain validation.
TECHNIQUE CHECK
Prompt instructions, prefilling and stop sequences depend on compatibility and do not replace native constraints or validation.
REMEMBER
Schema compliance, semantic correctness and authorization are independent.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 1047–1523.
Place this image in the Chapter 1 recap group, in position 7/7, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 25 Structured outputs: three quality layers

An extractor must turn a message into software-consumable data, not a prose response. Example input: “I would like a refund of EUR 49.90 for ORD-4281.”

```
{
  "order_id": "ORD-4281",
  "request_type": "refund",
  "amount": 49.9,
  "currency": "EUR"
}
```

| Layer | Check | Failure example |
| --- | --- | --- |
| Presentation | Data only, no preamble or Markdown. | Here is the JSON: { ... } |
| Syntax & schema | Parseable JSON, types and structure. | "amount": "49.90" |
| Semantics | Values supported by source. | "amount": 200.00 |

Figure 24. The three checks are independent: schema-valid output can be semantically wrong.

## Three wrong responses, for different reasons

```
Of course! Here is the requested JSON:
{"order_id":"ORD-4281","amount":49.90}
I hope that helps!

{"order_id":"ORD-4281","amount":"49.90"}
{"order_id":"ORD-4281","amount":200.00}
```

json.loads fails on the first complete text. The second object parses but violates the numeric type. The third passes the schema but contradicts the source. Semantic validation may require comparison with a document, database or deterministic rules.

REMEMBER · Schema compliance ≠ value correctness ≠ authorization.

FOUNDATIONS / CORE CONCEPT

## 26 Prompting, assistant prefilling and stop

## sequences

## Basic technique: prompt instructions

```
Extract the order ID and amount.
Return only a JSON object, without Markdown.
If the amount is missing, return null.
```

These instructions help but do not establish structural guarantees. The historical assistant prefilling technique starts the answer with supplied text in the final assistant message.

```
{
  "model": "COMPATIBLE_LEGACY_MODEL",
  "max_tokens": 1024,
  "messages": [
    {
      "role": "user",
      "content": "Extract data as JSON."
    },
    {
      "role": "assistant",
      "content": "{"
    }
  ],
  "stop_sequences": [
    "</json>"
  ]
}
```

Instruct the model to end JSON with \</json\> if you want to use that sequence. Claude generates the continuation; the stop sequence is not returned in the text.

![](assets/en/chapter-01/figure-25.png)

Figure 25. Blue: supplied prefill; green: generated text; orange: stop sequence excluded from returned text.

```
prefill = "{"
generated_text = '"order_id":"ORD-4281","amount":49.90}'
full_output = prefill + generated_text
data = json.loads(full_output)
```

Do not choose a stop sequence that may appear inside data (for example a closing brace in a nested object). Prefill and stop sequences guarantee neither schema compliance nor true values.

Update \[1\]: prefilling is accepted by Claude 4.5 and earlier models still available on the platform, not later ones. Do not combine it with JSON Outputs; some thinking modes are disabled or incompatible. Prefer native features for current development.

FOUNDATIONS / CORE CONCEPT

## 27 JSON Outputs: schema and constrained

## decoding

Native JSON Outputs constrain the structure of the final text block through output\_config.format. The schema property contains a supported JSON Schema, not an arbitrary schema. \[11\]

```
{
  "model": "MODEL_ID",
  "max_tokens": 1024,
  "messages": [
    {
      "role": "user",
      "content": "Extract order and amount: EUR 49 refund for ORD-4281."
    }
  ],
  "output_config": {
    "format": {
      "type": "json_schema",
      "schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          },
          "amount": {
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "order_id",
          "amount"
        ],
        "additionalProperties": false
      }
    }
  }
}

{"type":"text","text":"{\"order_id\":\"ORD-4281\",\"amount\":49}"}
# Pseudocode: read the appropriate completed text block
text = next(b.text for b in response.content if b.type == "text")
data = json.loads(text)
```

| After {"amount": ... | Allowed by schema? |
| --- | --- |
| 49.90 | ✓ |
| null | ✓ |
| 0 | ✓ |
| "unknown" | — |
| true | — |
| "49.90" | — |

Figure 26. Constrained decoding: continuations compatible with number or null. A valid schema does not imply a true amount.

The provider constrains generation using a grammar. Still handle max\_tokens, refusal, schema limitations and semantic checks.

FOUNDATIONS / CORE CONCEPT

## 28 Strict tool use and JSON Schema

Strict Tool Use is not enabled by required: it is enabled by strict: true on the individual tool definition. input\_schema describes argument structure. JSON Outputs uses the same schema concept for final text. \[12\]

```
{
  "tools": [
    {
      "name": "request_refund",
      "description": "Submit a refund request",
      "strict": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          },
          "amount": {
            "type": "number"
          }
        },
        "required": [
          "order_id",
          "amount"
        ],
        "additionalProperties": false
      }
    }
  ]
}

{
  "type": "tool_use",
  "id": "toolu_001",
  "name": "request_refund",
  "input": {
    "order_id": "ORD-4281",
    "amount": 49
  }
}
```

![](assets/en/chapter-01/figure-27.png)

Figure 27. The backend deserializes the text.

![](assets/en/chapter-01/figure-28.png)

Figure 28. The backend reads structured arguments directly, but must validate them for the domain.

| Property | Function |
| --- | --- |
| properties | Fields and types. |
| required | Mandatory presence. |
| additionalProperties: false | Disallows extra fields. |
| strict: true | Native argument constraint. |
| output_config.format | Native JSON output constraint. |

JSON Outputs and Strict Tool Use may coexist in a compatible request. The schema does not authorize a refund; real checks remain in the backend.

FOUNDATIONS / CORE CONCEPT

## 29 Tool choice and extraction tools

tool\_choice is a Messages API parameter, not part of MCP or the schema. On compatible configurations it controls whether Claude must request a tool and which one. \[7\]

| tool_choice | Direct response | get_order | extract_refund | request_refund |
| --- | --- | --- | --- | --- |
| auto | ✓ | ✓ | ✓ | ✓ |
| any | — | ✓ | ✓ | ✓ |
| tool: extract_refund | — | — | ✓ | — |
| none | ✓ | — | — | — |

Figure 29. With auto the decision is delegated; any requires at least one tool, tool requires the specified one, none disallows tools in the turn. This is not a list of actual executions.

```
"tool_choice": {"type":"auto"}
"tool_choice": {"type":"any"}
"tool_choice": {"type":"tool","name":"extract_refund"}
"tool_choice": {"type":"none"}
```

Historical technique: a synthetic extraction tool lets you obtain arguments as data without an external action. Forcing extract\_refund is a backend decision.

```
{
  "model": "COMPATIBLE_MODEL",
  "max_tokens": 1024,
  "messages": [
    {
      "role": "user",
      "content": "I want a EUR 49 refund for ORD-4281."
    }
  ],
  "tools": [
    {
      "name": "extract_refund",
      "description": "Extract refund request data",
      "strict": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          },
          "amount": {
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "order_id",
          "amount"
        ],
        "additionalProperties": false
      }
    }
  ],
  "tool_choice": {
    "type": "tool",
    "name": "extract_refund"
  }
}
```

The original course pattern used tool\_choice without strict; strict is added here as a modern improvement. Verify compatibility: some thinking modes and newer models reject any/tool.

FOUNDATIONS / CORE CONCEPT

## 30 Extraction, required and missing values

## extract\_refund reply and backend consumption

```
{
  "content": [
    {
      "type": "tool_use",
      "id": "toolu_002",
      "name": "extract_refund",
      "input": {
        "order_id": "ORD-4281",
        "amount": 49
      }
    }
  ],
  "stop_reason": "tool_use"
}

for block in response.content:
    if block.type == "tool_use" and block.name == "extract_refund":
        data = block.input
        # Validate source and business rules here.
```

You need not implement extract\_refund if extraction ends when arguments are read. If you continue the conversation retaining tool\_use, return the required tool\_result. For pure extraction, prefer JSON Outputs today when available.

## Validation: schema with optional reason

```
{"type":"object", "properties":{
 "order_id":{"type":"string"}, "amount":{"type":"number"},
 "reason":{"type":"string"}},
 "required":["order_id","amount"], "additionalProperties":false}
```

| Example object | Schema | Why |
| --- | --- | --- |
| {"order_id":"ORD-4281","amount":49} | ✓ | Fields present |
| {"order_id":"ORD-4281"} | — | Missing amount |
| {"order_id":"ORD-4281","amount":"49"} | — | Wrong type |
| {"order_id":"ORD-4281","amount":49,<br>"reason":"Defective"} | ✓ | Optional field |
| {"order_id":"ORD-4281","amount":49,<br>"currency":"EUR"} | — | Extra disallowed |
| {"order_id":"ORD-4281","amount":9999} | ✓ | Possibly invented |

If the customer only says “I was told I would receive a refund”, the amount should be null, not zero or 50. Thus amount must accept \["number", "null"\] and the prompt must explicitly request null when absent. As in SQL, NULL ≠ 0.

REMEMBER · required mandates field presence, not a known value; null is allowed only if the schema permits it.

FOUNDATIONS / CORE CONCEPT

## 31 Tool choice and strict: independent controls

Strict controls argument shape; tool\_choice controls tool selection. They are not two names for the same feature. The following example makes get\_order available and constrains its input, but leaves Claude free not to invoke it.

```
{
  "tools": [
    {
      "name": "get_order",
      "description": "Retrieves an order",
      "strict": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          }
        },
        "required": [
          "order_id"
        ],
        "additionalProperties": false
      }
    }
  ],
  "tool_choice": {
    "type": "auto"
  }
}
```

| tool_choice | strict | Result |
| --- | --- | --- |
| auto | false | Tool optional; compliance not guaranteed. |
| auto | true | Tool optional; constrained arguments. |
| tool | false | Tool required; compliance not guaranteed. |
| tool | true | Tool required; constrained arguments. |

The table assumes a configuration supporting forced tool use and a completed generation. For any/tool, the API can reject certain models or thinking modes. Choosing strict does not resolve an incompatibility.

## Which mechanism should you choose?

| Technique | Controls |
| --- | --- |
| Prompt | Requested behavior, not a hard constraint. |
| Prefill / stop sequences | Start and stop, on compatible models. |
| Forced Tool Use | Tool selection. |
| Strict Tool Use | Argument schema. |
| JSON Outputs | Final output schema. |
| Backend validation | Verifiable truth, rules, permissions. |

REMEMBER · A strict tool is not necessarily required; a required tool is not necessarily strict. Neither grants authorization.

FOUNDATIONS / CORE CONCEPT

## 32 Integrated scenario: from chat to refund

The customer: “I want to return headphones from order ORD-4281. They are refurbished. Can I get a refund?” The backend must verify identity, applicable policy, product type, delivery date and possible exception.

| Step | Owner | Outcome |
| --- | --- | --- |
| 1. Context Management | Backend | Summary + messages + state + policy. |
| 2. Messages API | Backend | model, max_tokens, tools, system. |
| 3. Tool Use | Claude | get_order(ORD-4281) |
| 4. Tool execution | Backend / MCP | Authorized access; tool_result. |
| 5. Structured Output | Claude | Extracted JSON data. |
| 6. Business validation | Backend | Deadline, eligibility, permissions, confirmation. |
| 7. Final response | Application | Report only the verified outcome. |

Figure 30. Complete workflow. Claude is one part of the system; state and authority reside in the application.

```
{
  "order_id": "ORD-4281",
  "product_type": "refurbished",
  "delivery_date": "2026-11-10",
  "return_window_days": 14,
  "requested_amount": null
}
```

Under an illustrative 14-day-from-delivery policy, the backend can calculate the deadline deterministically (24 November 2026 if the rule adds 14 calendar days). Do not invent an amount or an exception.

```
from datetime import date, timedelta
received = date.fromisoformat("2026-11-10")
deadline = received + timedelta(days=14)
# Actual eligibility and approval use verified business rules.
```

REMEMBER · A write tool must have real authorization policies; a timeout proves neither success nor failure. Check state/idempotency before retrying.

FOUNDATIONS / CORE CONCEPT

## 33 Revision: diagnosis and decision matrix

Handbook checkpoint: an extractor returns valid JSON but truncates lists and invents missing values. Does lowering temperature fix it? No. Diagnose the two problems separately.

| Symptom / requirement | First intervention |
| --- | --- |
| Claude forgets a follow-up | Resend relevant history, context and data. |
| Context too long | Summary, compaction, retrieval; preserve state. |
| Same document repeatedly sent | Prompt Caching |
| Repeated file upload | Files API |
| Truncated lists | stop_reason / max_tokens |
| High perceived latency | Streaming |
| Very large tool input | Fine-Grained Tool Streaming |
| Unknown or ignored tool | tools catalog, descriptions, dispatcher. |
| Only content[0].text | Iterate over content blocks. |
| Unlinked tool result | tool_use_id |
| Malformed JSON / missing fields | JSON Outputs / schema |
| Nonconforming tool arguments | Strict Tool Use |
| Invented values | Source, missing-value instructions, semantic validation. |
| Unauthorized operation | Deterministic backend checks. |

## Four questions to keep separate

| Question | Answer |
| --- | --- |
| Which tools are available? | tools |
| Is a tool required? | tool_choice |
| How must arguments be shaped? | input_schema + strict |
| Who executes and verifies? | Harness / backend + policy |

REMEMBER · Prefer the simplest technique that satisfies the requirement: do not use MCP, agents or caching merely because they exist.

DEEP DIVE / BEYOND THE FOUNDATIONS CORE

## 34 Sources, compatibility and study priorities

Starting source: Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, chapter 1, pp. 3–6. Study conversation explanations and links to chapters 3 (Tool Use), 6 (MCP) and 7 (caching) have been integrated. Figures are original static reconstructions.

Official Anthropic documentation consulted on 3 December 2026. Evolving technical details depend on model and provider versions; illustrative numbers are not guaranteed prices or limits.

\[1\] Messages API / Prefilling https://platform.claude.com/docs/en/build-with-claude/working-with-messages \[2\] Compaction on demand / threshold https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand Threshold compaction https://platform.claude.com/docs/en/build-with-claude/compaction-threshold \[3\] Message threads https://platform.claude.com/docs/en/build-with-claude/message-threads \[4\] Prompt caching https://platform.claude.com/docs/en/build-with-claude/prompt-caching \[5\] Pricing https://platform.claude.com/docs/en/about-claude/pricing \[6\] Model and parameter deprecations https://platform.claude.com/docs/en/about-claude/model-deprecations \[7\] Define tools / Tool choice https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools Compatibility errors https://platform.claude.com/docs/en/api/errors \[8\] MCP connector https://platform.claude.com/docs/en/agents-and-tools/mcp-connector \[9\] Streaming messages https://platform.claude.com/docs/en/build-with-claude/streaming \[10\] Fine-grained tool streaming https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming \[11\] Structured outputs https://platform.claude.com/docs/en/build-with-claude/structured-outputs \[12\] Strict tool use https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use Compatibility note: Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1 and Mythos 5.1, according to the consulted documentation, reject tool\_choice any/tool. Do not generalize this restriction to every model.

Priority: understand statelessness, blocks, budgets, streaming, validation and model/runtime separation. Softmax, beta compaction/threads, pricing and compatibility flags are technical deep dives. This document is not an official Professional blueprint map.

![](../study-diagrams/full-course/images/02-foundations-api-state-and-budgets.png)

</source-material>
