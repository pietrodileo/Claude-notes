# 06/40 · Chapter 01 · STREAM EVENTS INTO A COMPLETE MESSAGE

Target image filename: images/ch01-06-stream-events-into-a-complete-message.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Top row with four numbered panels. Central SSE event timeline with nested content-block brackets. Bottom comparison between buffered JSON and fine-grained fragments.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 01 RECAP | 06/07
STREAM EVENTS INTO A COMPLETE MESSAGE

1 · STREAM FOR RESPONSIVENESS
SSE delivers incremental response events. Early text reduces perceived waiting; it does not guarantee shorter total inference or a successful external action.
2 · RECONSTRUCT THE MESSAGE
message_start → content_block_start → content_block_delta → content_block_stop → message_delta → message_stop
Different blocks can have different delta types. A delta need not equal one token.
3 · ASSEMBLE TOOL INPUT
Collect partial JSON fragments for the correct block. Parse and validate only when the required input is complete. An incomplete fragment is not executable arguments.
4 · FINE-GRAINED TOOL STREAMING
Arguments can arrive before complete JSON is available. Preserve fragments and handle partial or invalid data. Enable only with supported model, API and provider configuration.
FAILURE CHECK
A dropped connection can leave an incomplete message. Reconcile any external operation separately. Inspect stop_reason and validate content before committing results.
DIAGRAM LABELS
Preview | Buffer | Assemble | Parse | Validate
REMEMBER
Visible text, finished transport and confirmed business outcome are different states.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 882–1046.
Place this image in the Chapter 1 recap group, in position 6/7, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 21 Streaming: responsiveness and integrity

Streaming returns the response progressively using Server-Sent Events (SSE). It reduces perceived time before the first text, not necessarily total inference duration. \[9\]

![](assets/en/chapter-01/figure-19.png)

Figure 19. Timing is illustrative; both end at 6s.

## Python SDK example

```
with client.messages.stream(
    model="MODEL_ID", max_tokens=1024,
    messages=[{"role": "user", "content": "My order status?"}]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    message = stream.get_final_message()
# Validate the complete message before saving/committing it.
```

text\_stream forwards text; the SDK can reconstruct the full message. If the connection drops after “Your refund has been...”, partial text is a preview, not a valid outcome. An external action may need independent verification.

![](assets/en/chapter-01/figure-20.png)

Figure 20. The frontend may display text while buffering; only the verified result feeds downstream logic.

REMEMBER · Do not confuse stream completion with operation success. Check stop\_reason, structure and real state.

FOUNDATIONS / CORE CONCEPT

## 22 Blocks and deltas: full SSE sequence

Content block = logical unit. Delta = incremental update during transport. A delta may contain several characters or tokens and need not equal a single token. index identifies the block to update.

```
event: message_start
data: {"type":"message_start","message":{"role":"assistant","content":[]}}

event: content_block_start
data: {"type":"content_block_start","index":0,"content_block":{"type":"text","text":""}}

event: content_block_delta
data: {"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"I will check
"}}

event: content_block_delta
data: {"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"your
order."}}

event: content_block_stop
data: {"type":"content_block_stop","index":0}

event: content_block_start
data: {"type":"content_block_start","index":1,"content_block":
{"type":"tool_use","id":"toolu_001","name":"get_order","input":{}}}

event: content_block_delta
data: {"type":"content_block_delta","index":1,"delta":
{"type":"input_json_delta","partial_json":"{\"order_id\":"}}

event: content_block_delta
data: {"type":"content_block_delta","index":1,"delta":
{"type":"input_json_delta","partial_json":"\"ORD-4281\"}"}}

event: content_block_stop
data: {"type":"content_block_stop","index":1}

event: message_delta
data: {"type":"message_delta","delta":{"stop_reason":"tool_use","stop_sequence":null},"usage":
{"output_tokens":35}}

event: message_stop
data: {"type":"message_stop"}
```

Teaching SSE excerpt: some metadata is omitted. In addition to shown events, ping, error or future types may arrive. message\_delta updates message metadata; content\_block\_delta updates a block. \[9\]

FOUNDATIONS / CORE CONCEPT

## 23 Stream assembly and fine-grained streaming

| Event | Block 0 (text) | Block 1 (tool_use) |
| --- | --- | --- |
| message_start | — | — |
| block_start 0 | "" | — |
| text_delta 0 | I will check | — |
| text_delta 0 | I will check your order. | — |
| block_stop 0 | Complete | — |
| block_start 1 | Complete | input: {} |
| input_json_delta 1 | Complete | {"order_id": |
| input_json_delta 1 | Complete | {"order_id":"ORD-4281"} |
| block_stop 1 | Complete | Complete arguments |
| message_delta / stop | stop_reason = tool_use | Complete message |

Figure 21. Static snapshots of the SSE simulation: input\_json\_delta fragments are concatenated before parsing.

## Standard Tool Streaming vs Fine-Grained

With standard argument streaming, the provider may wait for a complete value before emitting fragments. Fine-grained tool streaming forwards fragments earlier, without server-side buffering and JSON validation. \[10\]

Example: write\_file(path, content) must receive a 1,000-line Python program. Without streaming, arguments arrive at completion; with standard streaming, the large content value can delay delivery; with fine-grained streaming, initial fragments arrive during generation.

![](assets/en/chapter-01/figure-22.png)

Figure 22. Hypothetical timing. Both modes use input\_json\_delta; the difference is when fragments are sent.

REMEMBER · Fine-grained is useful for large payloads, not necessary for a simple get\_order.

DEEP DIVE / BEYOND THE FOUNDATIONS CORE

## 24 Fine-grained tool streaming: configuration

For a custom tool, eager\_input\_streaming: true enables fine-grained delivery when the request uses stream: true. Historical headers or notebook helpers are not necessarily the current interface. \[10\]

```
{
  "model": "MODEL_ID",
  "max_tokens": 8192,
  "stream": true,
  "tools": [
    {
      "name": "write_file",
      "description": "Writes a file",
      "eager_input_streaming": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "path": {
            "type": "string"
          },
          "content": {
            "type": "string"
          }
        },
        "required": [
          "path",
          "content"
        ]
      }
    }
  ],
  "messages": [
    {
      "role": "user",
      "content": "Generate a Python program and save it to main.py"
    }
  ]
}
```

## Received incomplete fragment

```
{"path":"main.py","content":"import os\n
```

With max\_tokens or a disconnection, the rest of the JSON might never arrive. Do not execute irreversible writes before validation. You can accumulate in a buffer or temporary file, then check completion, parsing, schema, permissions, path and business rules.

![](assets/en/chapter-01/figure-23.png)

Figure 23. Do not execute tools based on incomplete fragments.

FOUNDATIONS / CORE CONCEPT

</source-material>
