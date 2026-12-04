# 05/40 · Chapter 01 · TOOL USE, MCP AND DYNAMIC EXPOSURE

Target image filename: images/ch01-05-tool-use-mcp-and-dynamic-exposure.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels over a large model/backend/MCP/server loop. Use distinct call-ID and JSON-RPC-ID tags. Draw authorization as a gate before execution.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 01 RECAP | 05/07
TOOL USE, MCP AND DYNAMIC EXPOSURE

1 · CONTRACT BEFORE EXECUTION
A tool definition gives name, description and input_schema. Claude receives a contract, not executable implementation. A tool_use block proposes an operation.
2 · THE BACKEND RUNS THE LOOP
Preserve the assistant call, validate identity, tool name, arguments and permissions, execute, then return tool_result in a user message. Match tool_use_id to the original call.
3 · MCP CONNECTS SYSTEMS
A host discovers and adapts server capabilities through an MCP client. MCP standardizes integration. It is distinct from the Messages API and from tool execution itself.
4 · EXPOSE ONLY RELEVANT TOOLS
The runtime chooses the tools array for each request. Smaller catalogs can reduce ambiguity and token cost. Resource authorization remains necessary.
EXECUTION PATH
Claude → Backend / Harness → MCP client → MCP server → Service
Return path: Service result → MCP result → tool_result → Claude
REMEMBER
Claude call IDs and MCP JSON-RPC IDs belong to different protocols. Managed server tools execute in the provider runtime under their own contract.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 668–881.
Place this image in the Chapter 1 recap group, in position 5/7, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 17 Tool Use: declaration and call

Tool Use is the ability to request an operation, not an integration protocol. You can use ordinary Python functions, REST APIs, SQL or MCP. The model receives the contract, not executable code. \[7\]

```
def get_order(order_id):
    return database.get_order(order_id)

{
  "model": "MODEL_ID",
  "max_tokens": 1024,
  "tools": [
    {
      "name": "get_order",
      "description": "Retrieve information about an order.",
      "input_schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          }
        },
        "required": [
          "order_id"
        ]
      }
    }
  ],
  "tool_choice": {
    "type": "auto"
  },
  "messages": [
    {
      "role": "user",
      "content": "What is the status of order ORD-4281?"
    }
  ]
}
```

## Response with two blocks

```
{
  "role": "assistant",
  "content": [
    {
      "type": "text",
      "text": "I will check your order status."
    },
    {
      "type": "tool_use",
      "id": "toolu_001",
      "name": "get_order",
      "input": {
        "order_id": "ORD-4281"
      }
    }
  ],
  "stop_reason": "tool_use"
}
```

Claude can request one or more tools. The backend must iterate over all blocks and validate user identity, tool name, arguments and permissions before execution.

FOUNDATIONS / CORE CONCEPT

## 18 Tool Use Loop: execution and results

The backend invokes get\_order("ORD-4281") and obtains status=delivered and delivery\_date=2026-11-10 from the database. The result must refer to the Claude call ID rather than being inserted as plain assistant text.

```
[
  {
    "role": "user",
    "content": "What is the status of ORD-4281?"
  },
  {
    "role": "assistant",
    "content": [
      {
        "type": "text",
        "text": "I will check your order status."
      },
      {
        "type": "tool_use",
        "id": "toolu_001",
        "name": "get_order",
        "input": {
          "order_id": "ORD-4281"
        }
      }
    ]
  },
  {
    "role": "user",
    "content": [
      {
        "type": "tool_result",
        "tool_use_id": "toolu_001",
        "content": "{\"status\":\"delivered\",\"delivery_date\":\"2026-11-10\"}"
      }
    ]
  }
]
```

![](assets/en/chapter-01/figure-16.png)

Figure 16. First half of the loop: the call is a proposal; execution occurs in the runtime.

![](assets/en/chapter-01/figure-17.png)

Figure 17. Second half: the backend calls Claude again with updated history.

tool\_result belongs to a user message even though the backend creates it. Link every result to its tool\_use\_id; for multiple calls, return all results in the expected follow-up. Use is\_error: true on failure rather than pretending success. Retain needed schemas and bound the loop.

REMEMBER · The model does not itself execute a client function. The runtime must authorize it, invoke it and return the observation.

FOUNDATIONS / CORE CONCEPT

## 19 MCP, harness and the tool catalog

MCP is an integration protocol distinct from the Messages API. With a custom MCP client, the harness (host) discovers server tools, adapts their contracts and forwards authorized calls. An MCP server implements access to a service such as IRIS.

![](assets/en/chapter-01/figure-18.png)

Figure 18. Execution path. Return follows the reverse path: MCP result → Messages API tool\_result.

## MCP discovery and invocation (JSON-RPC fragments)

```
{"jsonrpc":"2.0", "id":1, "method":"tools/list"}
{"jsonrpc":"2.0", "id":2, "method":"tools/call",
 "params":{"name":"get_order",
           "arguments":{"order_id":"ORD-4281"}}}

{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "Order delivered on November 10."
      }
    ]
  }
}

{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_001",
      "content": "Order delivered on November 10."
    }
  ]
}
```

MCP ID (2) and Claude ID (toolu\_001) belong to different protocols. In practice the MCP session must be initialized with authentication and access controls; the examples isolate the essential messages.

| Tool type | Who executes |
| --- | --- |
| Python / REST | Backend |
| MCP custom | Harness + MCP server |
| Claude Code MCP | Claude Code harness + server |
| Server Web Search | Anthropic runtime |
| Managed MCP Connector | Anthropic runtime + remote server |

The MCP Connector is a managed alternative to a custom client (see \[8\]); it does not mean the model itself opens sockets or runs code.

DEEP DIVE / BEYOND THE FOUNDATIONS CORE

## 20 Dynamic exposure and authorization

The harness sends in the tools array the contracts of all tools it wants to expose in that request. It can obtain them from MCP catalogs (tools/list) or define them in code. It need not expose every registered tool.

```
{
  "model": "MODEL_ID", "max_tokens": 1024,
  "tools": [
    {"name": "get_order", "description": "Read an order",
     "input_schema": {"type":"object", "properties":{
       "order_id":{"type":"string"}}, "required":["order_id"]}},
    {"name": "get_customer", "description": "Read a customer",
     "input_schema": {"type":"object", "properties":{
       "customer_id":{"type":"string"}}, "required":["customer_id"]}},
    {"name": "cancel_order", "description": "Cancel an order",
     "input_schema": {"type":"object", "properties":{
       "order_id":{"type":"string"}}, "required":["order_id"]}}
  ],
  "tool_choice": {"type":"auto"},
  "messages": [{"role":"user","content":"Status of ORD-123?"}]
}
```

Expected reply: tool\_use with name=get\_order and input={"order\_id":"ORD-123"}. With auto the choice is not forced.

| Tool | Customer | Operator | Admin |
| --- | --- | --- | --- |
| get_order | ✓ | ✓ | ✓ |
| get_customer | ✓ | ✓ | ✓ |
| cancel_order | — | ✓ | ✓ |
| approve_refund | — | ✓ | ✓ |
| execute_sql | — | — | ✓ |
| update_policy | — | — | ✓ |

Fewer tools may mean fewer tokens, less ambiguity and a smaller risk surface; it does not replace resource- level authorization. Schemas consume input tokens and are resent in the standard stateless flow. Changing them can break the cached prefix: balance selection with stability.

FOUNDATIONS / CORE CONCEPT

</source-material>
