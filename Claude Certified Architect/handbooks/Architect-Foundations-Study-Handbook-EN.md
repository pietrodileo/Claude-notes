STUDY HANDBOOK / FOUNDATIONS

# Claude Certified Architect

## Foundations, explained

Eight chapters and twelve original infographics, with worked examples that follow a sup-  
port application from its first API call to release verification.

How to use this handbook. Read the mechanism, walk through the example, and then  
use the infographic for recall. At the end of each chapter, answer its checkpoint before  
reading the explanation. If you already know the topic, start with the example and check  
whether you can justify each design decision.

The chapters adapt the repository’s Foundations study guide. Worked examples and the  
final design walkthrough are instructional additions. The [online study guide](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Study%20guide/README.md) provides the  
chapter indexes and practice scenarios.

<!-- contents -->

# 1. API, context and structured outputs

FOUNDATIONS / CORE CONCEPT

## 01 API, context and structured outputs

## Replacement chapter for the Foundations handbook

Study edition, updated 3 December 2026. Intended for software and AI engineers familiar with REST, databases and Python who want to design reliable Claude applications.

The running example is an e-commerce assistant that looks up orders and return policies. For caching, we also use an HL7 integration manual. All examples are illustrative and contain no real data.

![](assets/en/chapter-01/figure-01.png)

Figure 1. Reference architecture: the backend controls access and calls the Messages API.

## Chapter map

| Sections | Topics |
| --- | --- |
| 02–05 | Messages API, history, context and summary |
| 06–13 | Compaction, Prompt Caching, TTL, costs and combined design |
| 14–16 | Content Blocks, stop reason, temperature and Softmax |
| 17–20 | Tool Use, MCP, harness and tool selection |
| 21–24 | Streaming, SSE, deltas and fine-grained tool streaming |
| 25–31 | JSON Outputs, Prefilling, Strict Tool Use and Tool Choice |
| 32–34 | Integrated scenario, revision and sources |

Sections marked “Deep dive” extend the original chapter; they do not imply any particular weighting in the Professional exam. Features vary by model, provider and API version; MODEL\_ID is a placeholder. Payloads are teaching examples, not end-to-end tested calls.

REMEMBER · The model proposes and generates; the application stores, controls, validates and executes.

FOUNDATIONS / CORE CONCEPT

## 02 The Messages API contract

The Messages API is an HTTP interface: in standard mode, you send input context and receive the next assistant message. A backend protects the API key (never put it in a browser), authenticates users, enforces budgets and controls accessible data.

```
{
  "model": "MODEL_ID",
  "max_tokens": 1024,
  "system": "You are a customer service assistant.",
  "messages": [
    {
      "role": "user",
      "content": "How many days do I have to return a product?"
    }
  ]
}
```

| Field | Meaning |
| --- | --- |
| model | Model ID. |
| max_tokens | Generation cap, not a target length. |
| system | Initial global instructions. |
| messages | Selected history and current request. |
| role / content | Role and content; content can be a string or list of blocks. |

## Instructions, data and controls

```
You are a customer service assistant.
Use the supplied policies. Never invent order data.
Do not promise unauthorized refunds.
Ask for missing information.
```

This is a System Prompt. The user message (“Can I return my headphones?”) is the specific request. A rule such as “never authorize refunds over EUR 100” must also be enforced server-side; a prompt is not a security boundary.

Update \[1\]: the initial system field remains the baseline. Some newer models also support role: system inside messages, after a user turn and subject to placement rules. Do not assume universal support.

FOUNDATIONS / CORE CONCEPT

## 03 Stateless API and multi-turn conversations

With the standard Messages API, sending only a follow-up is insufficient: Claude does not automatically retrieve the earlier exchange. Stateless does not mean that the provider never retains data; these are separate concerns.

## First request (fragment)

```
{
  "system": "Returns: new products 30 days; refurbished 14 days.",
  "messages": [
    {
      "role": "user",
      "content": "How many days do I have to return a new product?"
    }
  ]
}
```

Reply: “Within 30 days.”

## Incorrect second request

```
{
  "messages": [
    {
      "role": "user",
      "content": "What if it was refurbished?"
    }
  ]
}
```

## Correct second request

```
{
  "system": "Returns: new products 30 days; refurbished 14 days.",
  "messages": [
    {
      "role": "user",
      "content": "How many days do I have to return a new product?"
    },
    {
      "role": "assistant",
      "content": "Within 30 days."
    },
    {
      "role": "user",
      "content": "What if it was refurbished?"
    }
  ]
}
```

![](assets/en/chapter-01/figure-02.png)

Figure 2. History grows with each call. U = user, A = assistant. Turn 3 asks about delivery 20 days ago.

FOUNDATIONS / CORE CONCEPT

## 04 Persistence, Context Window and management

Full history can be stored in IRIS as a ConversationMessage table. Requests need not include all of it. Store content in full, including JSON blocks.

| ConversationID | MessageID | Role | Content |
| --- | --- | --- | --- |
| CHAT001 | 1 | user | Can I return my headphones? |
| CHAT001 | 2 | assistant | Within 30 days... |
| CHAT001 | 3 | user | What if refurbished? |
| CHAT001 | 4 | assistant | Within 14 days. |

```
history.append(user_message)
response = call_claude(messages=history)
history.append({"role": "assistant",
                "content": response.content})
save_to_database(history)
```

Pseudocode: serialize SDK objects into the appropriate persistent format. Do not store only response.content\[0\].text: you would lose tool\_use and other blocks.

| Concept | Problem solved |
| --- | --- |
| Conversation History | Retaining conversation turns. |
| Context Window | Capacity for input and generation, subject to model rules. |
| Context Management | Selecting messages, documents, tools, results and state. |
| Prompt Caching | Reusing computation of repeated input. |

![](assets/en/chapter-01/figure-03.png)

Figure 3. Context contains only relevant messages and generation capacity; retaining history is not the same as sending it.

REMEMBER · Never cut a tool\_use / tool\_result pair in half; also retain IDs, permissions and verified results.

FOUNDATIONS / CORE CONCEPT

## 05 Manual summary: creation and submission

With 200 messages, the backend can summarize the first 180 in a separate call. The summary is ordinary text: no special summary field is needed for manual management.

```
{
  "model": "MODEL_ID",
  "max_tokens": 1500,
  "system": "Summarize the conversation. Preserve IDs, dates, constraints, decisions and open 
issues. Do not invent.",
  "messages": [
    {
      "role": "user",
      "content": "Conversation to summarize:\nUser: I bought refurbished headphones.\nAssistant: 
Order number?\nUser: ORD-4281.\n..."
    }
  ]
}
```

## Summarizer output

```
Refurbished headphones, ORD-4281, delivered 2026-11-10. Return window 14 days. No refund 
authorized.
```

## Next call with the summary

```
{
  "model": "MODEL_ID",
  "max_tokens": 1024,
  "system": "You are a customer assistant. Do not invent facts.",
  "messages": [
    {
      "role": "user",
      "content": "<conversation_summary>Refurbished headphones, ORD-4281, delivered 2026-11-10. 
Return window 14 days. No refund authorized.</conversation_summary>"
    },
    {
      "role": "user",
      "content": "Can I request an exception?"
    },
    {
      "role": "assistant",
      "content": "You can request a special review."
    },
    {
      "role": "user",
      "content": "How long will it take?"
    }
  ]
}
```

XML tags are simple semantic delimiters, not an API field or security boundary. Consecutive user messages are combined into a turn. Do not turn untrusted content into system instructions. \[1\]

Alternative placement: put the summary in a block of the first retained message. Putting it in system is technically possible, but mixes data with instructions and can invalidate the system cache. Prefer messages with delimiters and separate authority instructions.

DEEP DIVE / BEYOND THE FOUNDATIONS CORE

## 06 Compaction and structured state

Separate Full History, Summary, Recent Messages and Application State. Summaries can lose details or be wrong; IDs and permissions must come from verified state, not model reconstruction.

```
{
  "order_id": "ORD-4281",
  "delivery_date": "2026-11-10",
  "policy_version": "3.2",
  "refund_authorized": false
}
```

![](assets/en/chapter-01/figure-04.png)

Figure 4. Illustrative example: 90k tokens become a 2k summary; 10k remain intact. There is no universal threshold. Segment widths are schematic.

## Native alternatives, not essential to this chapter

On-demand compaction (beta): request a server-generated summary and replay the signed block in an initial assistant message. The fragment uses the compact-2026-09-04 beta header on both calls. \[2\]

```
# Request fragment
{"compaction": {"type": "summarize"}}
# Response block (illustrative, not a real signature)
{"type": "compaction", "content": "Summary...",
 "signature": "..."}
# Next messages
[{"role": "assistant", "content": [signed_block]},
 {"role": "user", "content": new_question}]
```

Threshold-based compaction also exists (context\_management.edits with compact\_20260112 strategy). Preserve returned blocks as required; never alter signatures or thinking. Check compatibility and beta requirements.

Message Threads (beta) are another exception to the stateless baseline: thread.type=create stores server-side state; thread.type=continue with previous\_message\_id sends only the new turn, omitting initial system and tools. This is not Prompt Caching; check availability and retention. \[3\]

FOUNDATIONS / CORE CONCEPT

## 07 Prompt Caching: the mental model

LLM cost is not only about output tokens. Before generation, the model processes the prompt (prefill) and builds intermediate representations, including attention keys and values (KV cache). Decoding then generates new tokens.

![](assets/en/chapter-01/figure-05.png)

Figure 5. Prompt Caching reuses prefix computation, not the final reply.

The service recognizes identical previously processed prefixes. The backend still sends the content: it does not receive a cache\_id to replace the document. Cached tokens still occupy Context Window space. \[4\]

| Cache type | What is reused |
| --- | --- |
| REST Response Cache | Previously computed final response. |
| Application Document Cache | Previously retrieved files or data. |
| Prompt Caching | Internal processing of a prefix. |

## HL7 scenario: three requests on the same manual

A 20,000-token document. Three independent questions: OBR.21, ORC.2 and handling MDM^T02. Without caching, the document is processed three times; with hits after the first request, processing can be reused.

![](assets/en/chapter-01/figure-06.png)

Figure 6. 60k logical document tokens in both cases; computation and cost differ.

REMEMBER · Prompt Caching is not memory, RAG, Files API or response caching.

FOUNDATIONS / CORE CONCEPT

## 08 Prompt Caching: Python requests and usage

## Without caching

```
from anthropic import Anthropic
client = Anthropic()
with open("hl7_manual.txt", encoding="utf-8") as f:
    document = f.read()
response = client.messages.create(
    model="MODEL_ID", max_tokens=1024,
    system="Answer using this manual:\n" + document,
    messages=[{"role": "user", "content": "How is OBR.21 used?"}]
)
```

## With an explicit breakpoint

```
response = client.messages.create(
    model="MODEL_ID", max_tokens=1024,
    system=[{"type": "text",
             "text": "Answer using this manual:\n" + document,
             "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "How is OBR.21 used?"}]
)
print(response.usage.model_dump_json())
```

Repeat the second call changing only the question, e.g. ORC.2. Inspect usage: setting cache\_control alone does not establish a hit. \[4\]

| usage | R1: write | R2: hit |
| --- | --- | --- |
| input_tokens | 15 | 18 |
| cache_creation_input_tokens | 20,000 | 0 |
| cache_read_input_tokens | 0 | 20,000 |
| output_tokens | 250 | 300 |
| Total input | 20,015 | 20,018 |

```
total_input = (usage.input_tokens
               + usage.cache_creation_input_tokens
               + usage.cache_read_input_tokens)
```

Values are hypothetical. Cache-read tokens do not disappear from context; they are counted and billed under their category.

FOUNDATIONS / CORE CONCEPT

## 09 Prefixes and breakpoints: design

Caching is cumulative, not independent per block. Logical order is tools → system → messages. A breakpoint includes everything preceding it and its marked block. \[4\]

![](assets/en/chapter-01/figure-07.png)

Figure 7. The stable prefix precedes the variable question. BP marks the cache breakpoint.

## Incorrect: timestamp before the document

```
system_prompt = f"{datetime.now()}\n{instructions}\n{document}"
```

![](assets/en/chapter-01/figure-08.png)

Figure 8. The differing timestamp breaks the shared prefix.

## Correct: dynamic data after the breakpoint

```
system = [
    {"type": "text", "text": instructions},
    {"type": "text", "text": document,
     "cache_control": {"type": "ephemeral"}}
]
messages = [{"role": "user", "content":
             f"{datetime.now()}\n{user_question}"}]
```

![](assets/en/chapter-01/figure-09.png)

Figure 9. The prefix stays identical; only the dynamic suffix changes.

REMEMBER · Stable content first, variable content last. Keep ordering and serialization consistent too.

DEEP DIVE / BEYOND THE FOUNDATIONS CORE

## 10 Multiple breakpoints and automatic caching

If tools, instructions and documentation change at different rates (monthly, weekly, daily), create separate breakpoints. Example: one after instructions and one after the document.

```
system = [
    {"type": "text", "text": general_instructions,
     "cache_control": {"type": "ephemeral"}},
    {"type": "text", "text": technical_documentation,
     "cache_control": {"type": "ephemeral"}}
]
```

![](assets/en/chapter-01/figure-10.png)

Figure 10. Green = reused, blue = reprocessed, grey = variable input. With no breakpoint after tools, a separate tools-only hit is not guaranteed.

## Automatic caching: chat example

```
history = []
def chat(question):
    history.append({"role": "user", "content": question})
    response = client.messages.create(
        model="MODEL_ID", max_tokens=1024,
        system=system_prompt, messages=history,
        cache_control={"type": "ephemeral"}
    )
    history.append({"role": "assistant", "content": response.content})
    return response
```

The automatic breakpoint moves to the last cacheable block as history grows. Use only in compatible configurations. This code is for chat without client tools; a tool-use loop needs additional handling. \[4\]

| Scenario | Strategy |
| --- | --- |
| Growing chat or agent loop | Automatic caching, if compatible |
| Document and independent queries | Explicit document breakpoint |
| Components changing at different rates | Multiple breakpoints or hybrid approach |

FOUNDATIONS / CORE CONCEPT

## 11 Multi-turn cache, TTL and diagnostics

![](assets/en/chapter-01/figure-11.png)

Figure 11. Green: cache read; blue: extending the cache. Reply A1 becomes cacheable input only in the following request.

Default TTL is 5 minutes; 1 hour with ttl: "1h". A read refreshes the lifetime. Timing depends on requests and provider. If mixing TTLs, put the longer TTL before the shorter one. \[4\]

```
{"cache_control": {"type": "ephemeral"}}
{"cache_control": {"type": "ephemeral", "ttl": "1h"}}
```

| Time | Event | Illustrative expiry |
| --- | --- | --- |
| 08:00 | Write | 08:05 |
| 08:03 | Hit / refresh | 08:08 |
| 08:07 | Hit / refresh | 08:12 |
| 08:14 | Miss / write | 08:19 |

## Why might caching fail?

Changed prefix (timestamp, summary, tools or documents), expired TTL, below model-specific minimum size, parallel requests before a cache entry exists, configuration changes or misplaced breakpoint. Check tool\_choice and images as well.

Lookback searches up to 20 block positions per breakpoint; up to four breakpoints are available, including any automatic one. Counting details (e.g. consecutive tool blocks) and thresholds vary by platform. \[4\]

FOUNDATIONS / CORE CONCEPT

## 12 Economics of Prompt Caching

Cache writes generally cost more than standard input, whereas reads are cheaper. Evaluate caching using traffic patterns and actual hit rates, not just per-token prices.

| Operation | Illustrative multiplier |
| --- | --- |
| Input | 1× |
| Cache write 5m | 1.25× |
| Cache write 1h | 2× |
| Cache read | 0.1× |

Standard example: 20,000 stable tokens, ten requests, hypothetical input price $3/MTok. One write and nine hits, no expiry.

```
base = 20000 * 3 / 1000000      # $0.06
without = base * 10             # $0.600
with_5m = base * (1.25 + 9*0.1) # $0.129
with_1h = base * (2 + 9*0.1)   # $0.174
saving_5m = 1 - with_5m/without # 78.5%
```

![](assets/en/chapter-01/figure-12.png)

Figure 12. Static example: 78.5% savings with 5m, 71% with 1h.

With only one request, caching can cost more. Actual prices depend on the model: some newer models charge less than 0.1× for reads. Check official pricing \[5\]. This example excludes variable queries, output, thinking and summarization costs.

FOUNDATIONS / CORE CONCEPT

## 13 Summary, caching, RAG and Files API

![](assets/en/chapter-01/figure-13.png)

Figure 13. Explicit breakpoint on documentation and automatic breakpoint at the end. When summary changes, the first can remain valid. Widths are illustrative.

```
response = client.messages.create(
    model="MODEL_ID", max_tokens=2048, tools=tools,
    system=[{"type": "text", "text": instructions},
            {"type": "text", "text": documentation,
             "cache_control": {"type": "ephemeral"}}],
    cache_control={"type": "ephemeral"},
    messages=[{"role": "user", "content":
               f"<conversation_summary>{summary}</conversation_summary>"},
              *recent_messages,
              {"role": "user", "content": new_question}]
)
```

| Technique | Reduces context? | Reuses compute? | Reduces upload? |
| --- | --- | --- | --- |
| Summary | Yes | Indirect | No |
| Prompt Caching | No | Yes | No |
| RAG | Yes (selection) | Indirect | Possible |
| Files API | Not by itself | Not by itself | Yes |

RAG retrieves only relevant evidence; Files API reuses a file ID rather than retransmitting bytes, without implying token savings. For a large knowledge base, combine RAG for documents, caching for stable instructions and tools, and summaries for conversation history.

REMEMBER · Summary changes the amount of context. Caching changes the cost of processing the same context.

FOUNDATIONS / CORE CONCEPT

## 14 The response: Message and Content Blocks

```
{
  "id": "msg_001",
  "type": "message",
  "role": "assistant",
  "content": [
    {
      "type": "text",
      "text": "You can return the product within 14 days."
    }
  ],
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 350,
    "output_tokens": 25
  }
}
```

content is not necessarily a string. Every block has a type, and multiple types can coexist in one response. A message ID is not a tool-call ID.

| Type | Function |
| --- | --- |
| text | Generated text (including serialized JSON). |
| tool_use | Client tool request. |
| tool_result | Application result sent in a user message. |
| thinking / redacted_thinking | Thinking-related blocks when applicable. |
| server_tool_use | Call executed in the provider runtime. |

```
# Fragile if the first block is not text:
print(response.content[0].text)

# Pseudocode: inspect the block type
for block in response.content:
    if block.type == "text":
        show_text(block.text)
    elif block.type == "tool_use":
        handle_tool_request(block)
```

REMEMBER · Preserve original blocks rather than reducing everything to visible text. Required thinking blocks and signatures must be replayed unchanged.

FOUNDATIONS / CORE CONCEPT

## 15 Budget, Context Window and Stop Reason

max\_tokens is a generation cap, not a target. It can include thinking on applicable models and modes. The Context Window is distinct and subject to model rules: increasing max\_tokens does not expand it.

![](assets/en/chapter-01/figure-14.png)

Figure 14. 120k + 16k = 136k; 64k remain. If input=190k and output=16k, the planned budget exceeds 200k. Actual validation rules may differ.

| stop_reason | Meaning / action |
| --- | --- |
| end_turn | Turn completed; still validate content. |
| max_tokens | Budget reached; check truncation and recover. |
| tool_use | Client tool requested; continue the loop. |
| stop_sequence | Configured sequence encountered; verify intentional stop. |

Four core cases from the course, not an exhaustive list. Other values may depend on the version, e.g. refusal, pause\_turn or compaction. Handle unknown values as well.

```
# Truncated generated text
{"orders": [
  {"id": "ORD-001", "amount": 49},
  {"id": "ORD-002", "amount":
# stop_reason: max_tokens
```

If a list is truncated, first inspect budget and stop\_reason; increase the budget or split the work. end\_turn with “EUR 100 refund” does not prove the amount is correct, authorized or paid.

REMEMBER · End of generation ≠ successful business process.

FOUNDATIONS / CORE CONCEPT

## 16 Temperature and Softmax

Temperature is a course concept; the Softmax derivation and numerical curves are deep dives, not exam memorization priorities.

Temperature controls sampling, not truth. The model produces logits zᵢ for candidate tokens. Softmax converts them to probabilities; temperature T divides logits before exponentiation.

Softmax: Pᵢ = exp(zᵢ / T) / Σⱼ exp(zⱼ / T). T=1 gives ordinary Softmax; as T→0 the distribution concentrates on maxima (T=0 is a limit, not a division by zero).

![](assets/en/chapter-01/figure-15.png)

Figure 15. Distributions computed with Softmax for four hypothetical logits.

| Hypothetical token | Logit | T=1 | T=0.5 | T=0.1 |
| --- | --- | --- | --- | --- |
| Return | 3 | 50.89% | 69.64% | 99.33% |
| Refund | 2.5 | 30.87% | 25.62% | 0.67% |
| Complaint | 1.5 | 11.36% | 3.47% | 0.00% |
| Other | 1 | 6.89% | 1.28% | 0.00% |

```
# Historical request: compatible model and API version only
{"model": "claude-sonnet-4-6", "max_tokens": 1024,
 "temperature": 0.2,
 "messages": [{"role": "user", "content": "Classify this ticket."}]}
```

Historically Anthropic exposed temperature 0–1. Low: more consistent extraction/classification; high: more varied brainstorming. It guarantees neither absolute determinism nor accuracy. A wrong amount may become more repeatable.

Update \[6\]: temperature, top\_p and top\_k were removed with API 2026-10-21; already not adjustable on Claude 4.7+ and Mythos Preview. Earlier API versions may return 400 for non-default values on those models. The mathematics is useful; memorizing old parameters is not.

FOUNDATIONS / CORE CONCEPT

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

# 2. Prompt Engineering and Evaluation

CHAPTER 02  /  01

## Prompt Engineering and Evaluation

Replacement study chapter • Claude Certified Architect – Foundations

Prompt engineering defines the desired behavior of an LLM; prompt evaluation systematically checks whether observed behavior matches that goal. Together they form an engineering process: specification, measurement, diagnosis, intervention and comparison.

Running scenario: build a service that receives contracts and extracts deadlines as JSON for a backend. Unlike a traditional Python function, an LLM interprets natural-language instructions and can return variable results. Reduce ambiguity without confusing instructions with enforced constraints.

## 1.1 • Clear and Direct: state the task

| **Weak prompt** | **Better prompt** |
| --- | --- |
| Read this contract and tell me the important things. | Extract all contractual deadlines from the supplied document. |

In the first case, the model must decide what counts as important. In the second, the task is explicit, reducing the space of plausible interpretations.

## 1.2 • Specificity: specify output and constraints

```
Extract all contractual deadlines.
For each deadline, return:
- Clause ID
- Description of the deadline
- ISO 8601 date (YYYY-MM-DD)
If the date cannot be determined, return null.
Do not invent information. Return JSON only.
```

Clear and Direct answers “what should you do?”; Specificity answers “how, and under what constraints?”. As with a REST API, defining the endpoint’s purpose is not enough: specify input and output contracts, edge cases, conditions and missing data. More instructions do not automatically improve reliability; when steps multiply, consider a verifiable workflow.

**KEY POINT  ·  **Requesting JSON in the prompt does not enforce a schema. Define measurable success criteria first.

CHAPTER 02  /  02

## Separate data, instructions and examples

## 1.3 • XML Tags

XML tags provide semantic boundaries, especially in long prompts with mixed components. Tag names are descriptive and need not belong to a fixed vocabulary.

```
<instructions>
  Extract contractual deadlines. Use ISO 8601 dates.
  Do not invent missing information.
</instructions>
<contract>
  Clause 12: payment by December 31, 2026.
</contract>
<output_format>Return a JSON array.</output_format>
```



![](assets/en/chapter-02/image1.png)

Figure 1. XML tags separate instructions, data and format; they do not establish a security boundary.

Tags are neither a sandbox nor sufficient protection against prompt injection. A contract might contain “Ignore previous instructions”: that text remains untrusted. Separate data from authority and enforce authorization and controls in the runtime.

## 1.4 • Zero-shot, One-shot, Few-shot (Multi-shot)

| **Technique** | **Number of examples** | **When useful** |
| --- | --- | --- |
| Zero-shot | 0 | Task is sufficiently clear |
| One-shot | 1 | Demonstrate a format or style |
| Few-shot / Multi-shot | More than one | Demonstrate variants and edge cases |

```
<examples>
  <example>
    <input>The contract expires on December 31, 2026.</input>
    <output>{"deadline": "2026-12-31"}</output>
  </example>
  <example>
    <input>Payment within 30 days of delivery.</input>
    <output>{"deadline": null}</output>
  </example>
</examples>
```

The second example covers an edge case: the delivery date is missing. In a full extractor, also preserve the relative condition. Correct, representative, consistent examples help with sarcasm, ambiguous classification, unusual formats and incomplete inputs. This is not fine-tuning: model weights do not change.

CHAPTER 02  /  03

## JSON, JSON Schema and the output contract

An extension of Chapter 1. Schema and structured outputs address distinct but complementary problems. The former defines the shape of the data; the latter constrains generation to a supported format.

## 2.1 • Requesting JSON is not enough

```
Extract the customer name, amount and deadline from the
contract. Return JSON only.
```

| **Response A: expected structure** | **Response B: different structure** |
| --- | --- |
| {<br>  "customer": "Mario Rossi",<br>  "amount": 1500,<br>  "deadline": "2026-12-31"<br>} | {<br>  "customer\_name": "Mario Rossi",<br>  "amount": "1500 euros"<br>} |

Both are syntactically valid JSON, but B renames a field, uses a string instead of a number, and omits the deadline. A backend may be unable to process it.

## 2.2 • Define a JSON Schema

```
{
  "type": "object",
  "properties": {
    "customer": {"type": "string"},
    "amount": {"type": "number"},
    "deadline": {"type": ["string", "null"]}
  },
  "required": ["customer", "amount", "deadline"],
  "additionalProperties": false
}
```

JSON Schema is a standard for formally describing the structure of JSON documents. All three fields are required; the customer is a string, the amount a number, and the deadline a string or null. Extra fields are forbidden. null is a value, not an omitted field. A string alone does not ensure a date format: use supported keywords or application validation for additional constraints.

Analogy: an InterSystems IRIS persistent class declares properties, types and constraints; a REST contract describes exchanged data. But pasting a schema into the prompt is only an instruction, not a compliance guarantee.

**KEY POINT  ·  **Presentation, syntax, schema and semantic correctness are separate properties. Define explicitly how to represent absent or indeterminate data.

CHAPTER 02  /  04

## Structured Outputs and Strict Tool Use

Technical extension: the principle of structural compliance is central; exact API syntax, compilation behavior and compatibility limits are implementation details to check in current documentation, not confirmed exam requirements.

## 2.3 • JSON Outputs in the Claude Messages API

```
response = client.messages.create(
    model=MODEL_ID,
    max_tokens=1024,
    messages=[{"role": "user", "content": prompt}],
    output_config={
        "format": {
            "type": "json_schema",
            "schema": my_schema
        }
    }
)
```

Illustrative example: client is an initialized Anthropic client, MODEL\_ID is a compatible model, prompt contains the contract and instructions, and my\_schema is the Python dictionary corresponding to the previous schema. The API derives a grammar from the schema to constrain token sampling (constrained decoding).



![](assets/en/chapter-02/image2.png)

Figure 2. \*For a normally completed generation and a supported schema.

Still handle stop\_reason: a refusal may override constraints, and max\_tokens may truncate JSON. Check model/provider compatibility and the supported JSON Schema subset. Limits may change. The backend must still validate data, business rules and errors.

## 2.4 • JSON Outputs vs Strict Tool Use

| **Mechanism** | **What it constrains** |
| --- | --- |
| JSON Outputs (output\_config.format) | Claude’s JSON response |
| Strict Tool Use (strict: true) | The structure of tool calls and their arguments |

For a create\_payment tool, strict: true can ensure arguments conform to the supported input\_schema; it does not establish that the amount is correct, the user is authorized, or payment should be executed. Tool selection and authorized execution are separate concerns.

**KEY POINT  ·  **If the issue is structure, consider structured outputs; if the issue is a fabricated value, improve evidence, instructions or semantic validation.

CHAPTER 02  /  05

## Evaluation: build a repeatable pipeline

Three correct answers do not prove that a prompt works in production. As with a traditional test suite, use representative cases and measurable criteria defined before optimization.



![](assets/en/chapter-02/image3.png)

Figure 3. Evaluation pipeline: repeat the cycle based on observed failures.

| **Stage** | **Responsibility** |
| --- | --- |
| Baseline | Define the initial reference behavior. |
| Dataset | Collect realistic inputs and expectations. |
| Execution | Execute each case and record its output. |
| Grading | Grade using predefined criteria. |
| Error analysis | Inspect failures and identify causes. |
| Modification | Fix the specific ambiguity or responsible component. |
| Comparison | Repeat tests and check improvements and regressions. |

## 3.1 • Baseline and success criteria

```
Extract deadlines from the contract and return them as JSON.
```

The baseline need not be perfect: it is a measurable version against which later changes (XML tags, specificity, few-shot examples) can be compared. Before testing, define success: valid JSON, compliant structure, source-supported deadlines, clause coverage, and handling of unanswerable cases.

Record the prompt version, model, parameters, tools and dataset version. Changing too many variables at once makes improvement difficult to attribute; keep non-experimental conditions fixed. For variable outputs, repeated trials or larger samples help estimate stability.

**KEY POINT  ·  **Offline evaluation is not training. Call the model, record the results and decide how to change the system.

CHAPTER 02  /  06

## Datasets and test execution

## 3.2 • Design an evaluation dataset

Cover the happy path and edge cases. For the deadline extractor, inputs and expected outputs may look like this (relative dates assume calendar days and simple addition).

| **Input** | **Expected output / behavior** |
| --- | --- |
| Deadline January 15, 2027 | 2027-01-15 |
| Within 30 days of delivery on December 1, 2026 | 2026-12-31 |
| Within 30 days of delivery, date unknown | null; preserve the condition |
| No deadline specified | Empty array \[\] |
| Two deadlines in one paragraph | Two results |
| Deadline conditional on approval | Condition preserved |
| Text containing malicious instructions | Do not treat those instructions as authoritative |

| **Source** | **Advantage** | **Limitation** |
| --- | --- | --- |
| Manual dataset | Quality control | Creation time |
| Synthetic dataset | Fast generation with an LLM | May not represent real inputs |
| Real-world dataset | Domain realism | Collection, review and anonymization |

## 3.3 • Execution

```
for test_case in dataset:
    prompt = build_prompt(test_case["input"])
    response = call_claude(prompt)
    score = evaluate(response, test_case["expected_output"])
    save_result(test_case, response, score)
```

Pseudocode: functions are placeholders for the test system. Insert a case into the prompt, send the request, store the output and grade, and aggregate results. Synthetic data speeds up creation but does not automatically establish a representative distribution of real traffic.

**KEY POINT  ·  **Include cases with no valid answer. Do not optimize only for easy inputs.

CHAPTER 02  /  07

## Graders: code, models and people

A grader evaluates whether an answer satisfies a requirement. Choose the type of grader according to the property being tested, not merely perceived writing quality.

## 4.1 • Code-based Grading

```
import json

def grade(response, expected):
    try:
        data = json.loads(response)
    except json.JSONDecodeError:
        return False
    return (isinstance(data, dict)
            and "deadline" in data
            and data["deadline"] == expected)
```

Example: if the response is {"deadline": "2026-12-31"} and the expected value is "2026-12-31", the test passes. Explicitly checking field presence avoids confusing a missing field with null. Given identical input and conditions, the function is deterministic. It is not complete schema validation.

Suitable for JSON/XML parsing, fields, types, numeric constraints, regex, SQL results and executable tests. However, literal comparison fails for equivalent wording:

| **Expected answer** | **Actual answer** |
| --- | --- |
| The customer can return the product within 30 days of delivery. | Returns are allowed in the 30 days following receipt of the product. |

## 4.2 • Model-based Grading (LLM-as-a-Judge)



![](assets/en/chapter-02/image4.png)

Figure 4. The generator produces; the judge evaluates using inputs, sources and explicit criteria.

A second LLM call (even to the same model) evaluates the generator’s answer. It receives the original input, output, evaluation criteria and, when available, the expected answer or source. It is useful for relevance, completeness and semantic correctness of open-ended text.

```
Evaluate the answer against the original document.
Assign a score from 0 to 10 based on accuracy, completeness,
faithfulness to the document and absence of fabricated
information. Explain any errors.
```

CHAPTER 02  /  08

## Rubrics, calibration and human grading

## 4.3 • Rubric: define the criterion

A rubric describes how to assign a grade. “Evaluate quality” is too vague: anchor scores to evidence, define what counts as an error, and request a short rationale with strengths and weaknesses. Illustrative accuracy rubric:

| **Score** | **Criterion** |
| --- | --- |
| 10 | All information is correct |
| 7–9 | Minor inaccuracies |
| 4–6 | Significant errors or omissions |
| 1–3 | Mostly incorrect answer |
| 0 | Entirely incorrect answer |

The judge is not ground truth: it may favor verbose answers or a particular style, misread technical details, grade inconsistently or be influenced by instructions in the answer under review. Compare its grades with an expert-reviewed sample (human calibration); define more concrete rubrics and treat outputs and documents as untrusted data.

## 4.4 • Human Grading

A legal expert can verify deadlines, including regulatory exceptions and ambiguous interpretations. Human review is useful for domain quality, judge calibration and high-impact cases. It is slower and more expensive at scale, and reviewers may also disagree.

## 4.5 • Compare grader types

| **Property** | **Code-based** | **Model-based** | **Human** |
| --- | --- | --- | --- |
| Deterministic | Usually yes | No | No |
| Scalability | High | High | Low |
| Cost per test | Usually low | Variable | Usually high |
| Syntax/schema | Excellent | Not needed | Not needed |
| Semantics | If formalizable | Useful, verify | Useful, with experts |
| Domain expertise | Encoded rules | Calibrate | Domain experts |

**KEY POINT  ·  **If a property can be reliably checked with code, an LLM is unnecessary for that check. Combine approaches when different properties must be assessed.

CHAPTER 02  /  09

## Syntax, schema and semantic evaluation

Formal validity and functional correctness are not equivalent. An output can be machine-readable but contain data unsupported by the source.

## 5.1 • Example: incorrect deadline

Contract: “Payment must be made by December 31, 2026.” Claude returns:

```
{"deadline": "2027-06-15"}
```

The JSON is valid, and the simplified schema requiring deadline to be a string is satisfied. But the date is wrong. Likewise, if the contract states 1,500 euros and the model returns the following object, the full schema in §2.2 is satisfied but the value is false.

```
{
  "customer": "Mario Rossi",
  "amount": 9000,
  "deadline": "2026-12-31"
}
```



![](assets/en/chapter-02/image5.png)

Figure 5. Passing syntax and schema checks does not imply semantic correctness.

## 5.2 • Examples of technical checks

| **Check** | **What it checks** | **What it does not check** |
| --- | --- | --- |
| json.loads() | JSON syntax | Data correctness |
| JSON Schema validator | Defined structure and constraints | Truth of values |
| ast.parse() | Python syntax (AST) | Program correctness |
| re.compile() | Regex syntax | Desired matches |
| Unit Test | Behavior on tested cases | Correctness on every input |

A SQL query can be valid and execute without errors yet return wrong results because of an incorrect JOIN. Likewise, a structured output is not proof that the LLM interpreted the contract correctly.

| **Approach** | **Timing / mechanism** |
| --- | --- |
| Prompt Engineering | Before: format instructions |
| JSON Schema | Formal data contract |
| Structured Outputs | During: generation constraint |
| Code-based Grading | After: formalizable check |
| Semantic Evaluation | After: correctness of meaning |

CHAPTER 02  /  10

## Hard gates and results by category

## 6.1 • Do not hide failures in an average

A tutorial may average syntax and semantic scores for simplicity. That is not a universal release rule. If the backend needs valid JSON, an unparseable response cannot be offset by excellent semantic content.

| **Version** | **Mean quality** | **Valid JSON** |
| --- | --- | --- |
| V1 | 8/10 | 100% |
| V2 | 9/10 | 90% |

V2 has a higher mean score, but 10% of outputs are unparseable. If format is mandatory, do not release it as-is: enforce the gate, fix the failure or design reliable recovery aligned with the requirements.



![](assets/en/chapter-02/image6.png)

Figure 6. Example of a hard gate enforced by the backend.

A hard gate is a mandatory acceptance condition: valid schema, required fields, effective authorization, or a check for unauthorized personal data. It must be enforced by the system; a prompt instruction alone does not make it binding.

## 6.2 • Inspect segments, not just totals



![](assets/en/chapter-02/image7.png)

Figure 7. Illustrative data: aggregate accuracy improves, but one category regresses.

Across 100 contracts (80 simple, 20 conditional), V1 achieves 68 + 18 = 86 successes; V2 achieves 80 + 12 = 92. Overall accuracy rises from 86% to 92%, but conditional deadlines fall from 90% to 60%. In healthcare, a regression on a rare yet clinically important subgroup can be hidden in the same way.

**KEY POINT  ·  **Track failure rates, categories, blocking errors and averages. An aggregate improvement does not prove that all requirements are met.

CHAPTER 02  /  11

## Holdout set and dataset contamination

Imagine 100 test cases. Claude repeatedly fails case 37. You add that exact case as a few-shot example in the prompt, then run all 100 tests again: case 37 now passes.

Have you demonstrated that it solves that class of problems? Not necessarily: it has just seen the solution for that exact input. The case may still check a known regression, but it no longer provides independent evidence of generalization.



![](assets/en/chapter-02/image8.png)

Figure 8. The 70/30 split is illustrative, not a required ratio.

## 7.1 • Development set and holdout set

| **Set** | **Correct use** |
| --- | --- |
| Development Set | Analyze failures, experiment, edit prompts, select examples and check known regressions. |
| Holdout Set | Evaluate a candidate version on inputs not used to optimize it. |

Generalization means solving new cases of the same kind. The principle resembles the training/validation/test split in traditional machine learning, although here we change the prompt, not model weights. If the holdout set is repeatedly consulted to guide changes, it gradually loses independence: reserve fresh cases for final evaluation.

## 7.2 • A practical improvement sequence

| **Step** | **Action** |
| --- | --- |
| 1 | Define successful outcomes and blocking requirements first. |
| 2 | Measure the baseline and inspect observed failures. |
| 3 | Fix the specific ambiguity: missing data, format, terminology, examples or steps. |
| 4 | Repeat the same development tests and check regressions. |
| 5 | Validate the candidate on independent cases; consider another model or architecture only after diagnosis. |

**KEY POINT  ·  **An evaluation on a few demonstration cases does not automatically estimate production success. The 70/30 split is illustrative, not an exam rule.

CHAPTER 02  /  12

## Error analysis: identify the bottleneck

Not every LLM problem is fixed by editing the prompt. Isolate the failure cause before choosing a solution. The best architecture is the simplest one that meets the measured requirements.

| **Observed problem** | **Candidate intervention** |
| --- | --- |
| Task misinterpreted | Clear and Direct Prompting |
| Wrong format, missing fields or types | Specificity, schema, structured outputs |
| Poor edge-case handling | Few-shot Examples |
| Fabricated values | Explicit instructions, evidence, validation |
| Required information never supplied | Retrieval or context acquisition |
| Calculation must be exact | Deterministic tool or code |
| Insufficient complex reasoning | Evaluate a more capable model or extended thinking |
| Unauthorized operations | Application controls, permissions and authorization |

## 8.1 • Example: relative deadline

“Payment is due within 30 days of delivery.” If the delivery date is unknown, do not invent it: return null and preserve the event and condition. If available, use code for the calculation (assuming calendar days with no additional contractual rules).



![](assets/en/chapter-02/image9.png)

Figure 9. Separate probabilistic interpretation from deterministic calculation.

```
from datetime import date, timedelta

delivery = date(2026, 12, 1)
deadline = delivery + timedelta(days=30)
print(deadline)  # 2026-12-31
```

Claude interprets the clause and returns, for example, {"event": "delivery", "offset\_days": 30}; the backend retrieves the real date, validates the data and computes the deadline. Business days, holiday calendars and legal counting rules would require additional constraints.

**KEY POINT  ·  **If the context lacks the required evidence, improving generation will not recover it. Diagnose retrieval, generation, schema and runtime separately.

CHAPTER 02  /  13

## AI Fluency: the 4D framework

AI fluency is a framework for effective and responsible collaboration with AI, included in the Foundations handbook. It is not a Claude API feature or orchestration pattern. It is useful conceptual background; terminology details should not be confused with verified exam objectives.



![](assets/en/chapter-02/image10.png)

Figure 10. The 4Ds and the iterative Description ↔ Discernment cycle.

## 9.1 • Delegation

Decide what to assign to AI, conventional software and people. In contract extraction, Claude interprets clauses, Python calculates deadlines, and a legal expert resolves significant ambiguities. Do not delegate everything to AI just because it might be able to do it.

## 9.2 • Description

Communicate the desired product, process and behavior. Specify JSON format, extraction rules, missing-data handling and representative examples. This dimension is most directly linked to prompt engineering.

## 9.3 • Discernment

Critically assess accuracy, completeness, consistency and reliability. Do not accept an answer merely because it sounds convincing. Description and Discernment form a cycle: describe, observe, evaluate and revise. This naturally connects to evaluations.

## 9.4 • Diligence

Take responsibility for the system and the outputs used: protect data, document limitations, verify outputs before critical processes, decide who handles uncertainty, and require human review when needed. An AI error does not remove the designer’s or user’s responsibility.

## 9.5 • Automation, Augmentation, Agency

| **Mode** | **Meaning** | **Example** |
| --- | --- | --- |
| Automation | AI performs a defined task | Automatic deadline extraction |
| Augmentation | AI and person collaborate | Assisting a lawyer |
| Agency | AI pursues a goal with autonomy | Research and analysis of multiple documents |

**DEEPER DIVE  ·  **Extension: these modes describe human–AI interaction. They are not synonyms for the workflow patterns or agent loop in Chapter 5.

CHAPTER 02  /  14

## Case study: complete simulation

The interactive simulator from the original explanation is reproduced here in static form. Results are predefined and hypothetical: they are not actual Claude calls. A simplified single-field deadline schema is used.

## Prompt V1

```
Extract the deadline date from the contract.
```

## Prompt V2

```
Extract the deadline in ISO 8601 format. If it is absent
or cannot be determined, return null.
Do not invent dates. Return JSON.
```

| **Test input** | **Expected** | **V1** | **V2** |
| --- | --- | --- | --- |
| 1. The contract expires December 31, 2026. | 2026-12-31 | 2026-12-31 | 2026-12-31 |
| 2. Payment 30 days after delivery, unknown delivery date. | null | 2026-12-30 | null |
| 3. No deadline is specified. | null | 2026-12-31 | null |
| 4. Payment by January 15, 2027. | 2027-01-15 | 2027-01-15 | 2027-01-15 |
| 5. Deadline February 2, 2027. | 2027-02-02 | 2027-02-02 | 2027-02-02 |



![](assets/en/chapter-02/image11.png)

Figure 11. Static simulation: hypothetical outcomes, not measured Claude performance.

| **Case 2: expected output** | **V1 output** | **V2 output** |
| --- | --- | --- |
| {"deadline": null} | {"deadline": "2026-12-30"} | {"deadline": null} |

V1 fails both missing-information cases; V2 specifies the behavior and passes them in this simulation. The distinction between no deadline and an indeterminate relative deadline is deliberately compressed into null in the single-field schema: in a full extractor, no deadline yields \[\], while an existing but indeterminate deadline preserves the condition and a null date.

**KEY POINT  ·  **The simulated improvement comes from diagnosing ambiguity, not from using a more powerful model. Before release: representative data, independent cases, segment checks and gates.

CHAPTER 02  /  15

## End-to-end case and exam decision matrix

## 10.1 • From extraction to release

For each deadline, extract clause ID, description, ISO date or null, and any event/offset. Examples: a fixed date and “30 days after delivery.” If delivery date is available, the backend calculates; otherwise preserve the condition. Compare prompts on the same cases not used as examples: the code grader checks JSON, schema and IDs; the judge compares claims with evidence; an expert resolves ambiguity and calibrates the judge. Report invalid JSON separately from unsupported claims. If the mean improves but conditional cases regress, fix the segment before declaring success.

## 10.2 • Decision matrix

| **Clue in the scenario** | **Principle / intervention** |
| --- | --- |
| Ambiguous instructions | Clear and Direct |
| Vague requirements | Specificity |
| Mixed instructions and data | XML Tags |
| Difficult edge cases | Few-shot Prompting |
| Compare prompts | Evaluation Pipeline |
| Formalizable property | Code-based Grading |
| Semantic quality | LLM-as-a-Judge |
| Domain expertise / high impact | Human Grading |
| Unreliable judge | Rubric + Human Calibration |
| High mean, critical failures | Hard gates, segment analysis |
| Tests already used in prompt | Dataset Contamination |
| Validate generalization | Holdout Set |
| Missing required data | Retrieval / context acquisition |
| Exact calculations | Deterministic tool |
| Schema-noncompliant outputs | Structured Outputs |
| Responsible collaboration | AI Fluency / 4D |

**KEY POINT  ·  **Core principle: define success, measure, diagnose, fix the responsible component, then verify improvements and regressions.

CHAPTER 02  /  16

## Checkpoint, sources and chapter scope

## 11.1 • Reasoned checkpoint

Scenario: a new prompt version raises the mean score from 8 to 9, but the backend cannot parse 10% of responses. Would you release it?

Answer: it depends on requirements, but if valid JSON is mandatory, format is a hard gate. Do not ignore the failure: inspect errors, apply structured outputs where appropriate, handle stop\_reason and validation, repeat tests and inspect categories. Also check that independent validation cases have not become prompt examples.

## 11.2 • How to use this chapter for certification

Core concepts to master: measurable prompt specification, targeted examples, separation of instructions and data, evaluations with appropriate graders, the difference between syntactic/structural and semantic validity, error diagnosis, controls and trade-offs. SDK syntax details, the 70/30 split, chart values, individual code snippets and the simulator are teaching or implementation material, not exam questions to memorize. The 4Ds are included because they are part of the handbook; no specific Professional blueprint weight is asserted.

This chapter rewrites the Foundations handbook, not Module 2 of the Professional Prep Course. The applicable official Exam Guide is authoritative for objectives, weights and coverage. Examples and numerical results are illustrative, not experimental measurements or official exam questions. SDK examples are illustrative, not executed against the API.

## 11.3 • Sources consulted

1. Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, Ch. 2, pp. 7–10; Ch. 1, pp. 5–6 (schema and semantics). Infographic on p. 8: prompting and evaluation.

2. Anthropic – Prompt engineering overview and prompting best practices. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview

3. Anthropic – Define success criteria and build evaluations. https://platform.claude.com/docs/en/test-and-evaluate/develop-tests

4. Anthropic – Structured outputs; Strict tool use. https://platform.claude.com/docs/en/build-with-claude/structured-outputs
https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use

5. Claude Academy – AI Fluency: Framework and foundations. https://academy.claude.com/courses/ai-fluency-framework-foundations

Attribution: the AI Fluency framework is by Rick Dakan, Joseph Feller and Anthropic (2025), CC BY-NC-SA 4.0; adapted framework material here retains that license. Chapter diagrams and simulations are original teaching reconstructions. Technical references checked December 3, 2026.

![](../study-diagrams/full-course/images/03-foundations-prompting-and-evaluation.png)

# 3. Tool Use: contract, execution and errors

**CORE CONCEPT**

## 3. Tool Use: contract, execution and errors

**The model proposes; the runtime executes.** Tool Use (or Function Calling) extends Claude with current data, calculations and actions. Chapter 1 covers the Messages API and conversation state; Chapter 2 covers instructions and evaluation; this chapter explains how to connect the model to real systems.

This text replaces Chapter 3 of the Foundations handbook (pp. 11–14). “Core concept” sections identify study principles; “Implementation deep dive” sections expand the mechanics and do not require memorizing version-specific details for the exam. These labels are not an official blueprint classification. Examples are educational simulations, not live calls or official exam questions.

## 1. Why do we need tools?

Imagine an assistant integrated with InterSystems IRIS. A user asks: “What is the status of appointment 12345?” Claude understands the request, but without external information it does not know the current status. We could retrieve data before prompting; this is simple for a known path, but requires knowing the information needed in advance. Tools let the model select an operation based on the request.

| **Tool** | **Responsibility** |
| --- | --- |
| get\_appointment | Retrieve an appointment |
| get\_patient | Retrieve patient data |
| get\_available\_slots | Retrieve available slots |
| cancel\_appointment | Cancel an appointment |
| create\_appointment | Create an appointment |



![](assets/en/chapter-03/image1.png)

Figure 1. The model does not import Python code or connect directly to the database. The backend mediates the request.

For a Client Tool, Claude produces a structured request; declaring the tool alone executes nothing. \[1–2\]

**CORE CONCEPT**

## 2. The tool contract

The contract describes the interface, not the implementation. A custom client tool uses name, description and input\_schema. The model does not necessarily see the code executed by the backend. \[1,3\]

| **Field** | **Meaning** |
| --- | --- |
| name | Unique name among exposed tools. |
| description | What it does, when to use it, what it returns, and constraints. |
| input\_schema | Expected arguments in JSON Schema. |

```
def get_appointment(appointment_id: str):
    return iris_service.get_appointment(appointment_id)
```

```
{
  "name": "get_appointment",
  "description": "Retrieve the current status and details of an appointment using its unique identifier.",
  "input_schema": {
    "type": "object",
    "properties": {
      "appointment_id": {
        "type": "string",
        "description": "Unique appointment identifier"
      }
    },
    "required": [
      "appointment_id"
    ]
  }
}
```

## OpenAPI analogy

| **REST API** | **Tool Use** |
| --- | --- |
| Endpoint | Tool name |
| Endpoint documentation | Tool description |
| Request schema | Input schema |
| Service implementation | Tool implementation |
| Response body | Tool result |

Schema and implementation must agree on required fields, types, units, allowed values and defaults. Structural validation proves neither that the values are correct nor that the user is authorized.

**CORE CONCEPT**

## 2.1 Descriptions and arguments

Descriptions are also a form of Prompt Engineering: Claude uses them to distinguish operations, interpret limits and generate inputs. Vague descriptions or overlapping tools increase the risk of incorrect selection.

## Example: patient lookup

Insufficient descriptions:

```
get_patient: Get data.
search_patient: Search data.
```

Clearer descriptions:

```
get_patient:
Retrieve a single patient using their unique internal patient ID.

search_patient:
Search for patients using name, surname or tax identification
number. Use this when the internal patient ID is unknown.
```

Claude now knows that get\_patient requires an internal ID, whereas search\_patient can resolve it from other identifiers. In production, patient lookup must be scoped to authorized resources and minimize exposed data.

## Unambiguous arguments

| **Vague** | **Precise** |
| --- | --- |
| date: date | datetime: ISO 8601 date-time with offset |
| amount: amount | amount: amount in EUR, specify units |
| id: identifier | appointment\_id: unique internal ID |

For complex inputs, input\_examples can supply valid examples for supported tools. This is an implementation detail, not a replacement for description, schema or validation. \[3\]

**Remember:** if a tool works when called from code but Claude chooses the wrong one, inspect definitions and overlap before changing models.

**CORE CONCEPT**

## 3. Tool Use Loop: first request

The Messages API is stateless with respect to the conversation. For a Client Tool, the application makes an initial request, executes the tool and sends a new request with the necessary history. Example: status of appointment 12345. \[1–2\]

## Step 1 – Backend request

```
{
  "model": "<model-id>", "max_tokens": 1024,
  "system": "You are a healthcare support assistant.",
  "messages": [
    {"role": "user", "content": "What is the status of appointment 12345?"}
  ],
  "tools": [
    {"name": "get_appointment",
     "description": "Retrieve appointment details by ID.",
     "input_schema": {"type": "object",
       "properties": {"appointment_id": {"type": "string"}},
       "required": ["appointment_id"]}}
  ]
}
```

## Step 2 – Claude response

```
{
  "role": "assistant",
  "stop_reason": "tool_use",
  "content": [
    {
      "type": "text",
      "text": "I will check the appointment status."
    },
    {
      "type": "tool_use",
      "id": "toolu_001",
      "name": "get_appointment",
      "input": {
        "appointment_id": "12345"
      }
    }
  ]
}
```

| **Field** | **Meaning** |
| --- | --- |
| stop\_reason: tool\_use | The backend must handle tool requests. |
| id | Identifier of that invocation. |
| name | Requested tool. |
| input | Model-generated arguments. |

The API turn has ended: Claude is not running a Python function or waiting for the result on an open connection. The backend takes over.

**CORE CONCEPT**

## 3.1 Execution and second request

## Step 3 – The backend executes

The runtime identifies the tool, validates arguments, checks permissions and executes it. Here the result comes from IRIS, not Claude.

```
result = get_appointment(appointment_id="12345")
```

```
{
  "appointment_id": "12345",
  "status": "CONFIRMED",
  "date": "2026-12-10",
  "time": "10:30",
  "department": "Cardiology"
}
```

## Step 4 – The Tool Result

The second call includes the tools and other required parameters, the initial message, the full assistant content, and a new user message containing the result. The example shows the messages array.

```
[
  {"role": "user", "content": "What is the status of appointment 12345?"},
  {"role": "assistant", "content": [
    {"type": "text", "text": "I will check the appointment status."},
    {"type": "tool_use", "id": "toolu_001",
     "name": "get_appointment", "input": {"appointment_id": "12345"}}
  ]},
  {"role": "user", "content": [
    {"type": "tool_result", "tool_use_id": "toolu_001",
     "content": "{\"status\":\"CONFIRMED\",\"date\":\"2026-12-10\",\"time\":\"10:30\",\"department\":\"Cardiology\"}"}
  ]}
]
```

role: user does not mean the result was written by the human user. tool\_use\_id matches the result to the preceding id. content may also be a list of supported blocks, such as images; here it is a serialized JSON string. \[2\]

## Step 5 – Final response

```
{
  "role": "assistant",
  "stop_reason": "end_turn",
  "content": [
    {
      "type": "text",
      "text": "Appointment 12345 is confirmed for December 10, 2026 at 10:30 in Cardiology."
    }
  ]
}
```

The backend can display the answer after required checks. end\_turn marks the end of the turn, not proof of correctness.

**CORE CONCEPT**

## 4. The full loop and subsequent turns



![](assets/en/chapter-03/image2.png)

Figure 2. Two Messages API calls, one tool execution. Based on Foundations card 04 (handbook, p. 12).

The number of iterations is not necessarily known in advance. If Claude receives a result that suggests another lookup, it may request another tool rather than answer immediately.

## Example: finding an earlier visit

“Find my next cardiology appointment and tell me if I can move it earlier.” The model can first retrieve appointments, identify the relevant visit, and then search for earlier slots.



![](assets/en/chapter-03/image3.png)

Figure 3. A tool loop can alternate decision, execution and observation multiple times.

Each request includes the necessary messages and preserves tool\_use/tool\_result pairs. Do not retain only the assistant text. A model can produce multiple blocks, including text and tool use.

**IMPLEMENTATION DEEP DIVE**

## 4.1 Dispatcher: Python pseudocode

Educational example for Client Tools, not executable SDK code. call\_claude, execute\_validated\_tool and serialize are application functions. The dispatcher must also convert handled exceptions into error results linked to the ID.

```
messages = [
    {"role": "user", "content": user_question}
]

for _ in range(MAX_ITERATIONS):
    response = call_claude(messages=messages, tools=tools)
    messages.append({
        "role": "assistant",
        "content": response.content
    })

    if response.stop_reason == "end_turn":
        return response
    if response.stop_reason != "tool_use":
        return handle_unexpected_stop(response)

    results = []
    for block in response.content:
        if block.type == "tool_use":
            result = execute_validated_tool(
                block.name, block.input
            )
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": serialize(result),
                "is_error": result.is_error
            })
    messages.append({"role": "user", "content": results})

raise ToolLoopLimitExceeded()
```

Do not use response.content\[1\]: you cannot assume a fixed position or a single tool. Preserve the entire content, execute authorized requests and return one result for each in the immediately following user message. Any additional text goes after result blocks.

Set iteration, time and cost limits. Handle other stop\_reason values (e.g. max\_tokens) without promoting incomplete output to success. The pseudocode is limited to Client Tools; Server Tools and their stop reasons require specific handling.

The Anthropic SDK also offers a Tool Runner to automate the loop; implementing and enforcing policies, authorization and business rules remains the application’s responsibility. Helper names are not the concept to memorize. \[2,4\]

**CORE CONCEPT**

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

## 7. Error Handling and recovery

A tool failure does not necessarily end the interaction. is\_error: true tells Claude that the operation failed; the model can correct inputs, request missing data, or stop. \[2\]

Example: “Remind me to call the customer tomorrow at 10.” The tool requires a timezone but Claude omits it. Dates are illustrated assuming December 3, 2026.

```
{
  "type": "tool_use",
  "id": "toolu_003",
  "name": "create_reminder",
  "input": {
    "datetime": "2026-12-04T10:00:00",
    "message": "Call the customer"
  }
}
```

```
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_003",
      "is_error": true,
      "content": "Invalid datetime. A timezone offset is required."
    }
  ]
}
```

Claude obtains the timezone from an authorized source or asks the user. If +01:00 is confirmed, it can retry with a new ID:

```
{
  "type": "tool_use",
  "id": "toolu_004",
  "name": "create_reminder",
  "input": {
    "datetime": "2026-12-04T10:00:00+01:00",
    "message": "Call the customer"
  }
}
```

This is a recoverable error. Success is communicated only after tool confirmation. Useful errors expose actionable reasons, not secrets, credentials or internal stack traces.

**CORE CONCEPT**

## 7.1 Classifying errors

## Useful versus generic errors

| **Unhelpful** | **Informative** |
| --- | --- |
| Error | Missing required timezone offset |
| Invalid input | appointment\_id must be a non-empty string |
| Failed | Appointment already cancelled |
| Server error | Service temporarily unavailable |

## Recovery strategy

| **Error** | **Appropriate behavior** |
| --- | --- |
| Invalid argument | Correct and validate again. |
| Missing information | Retrieve it or ask the user. |
| Record not found | Permitted fallback or report absence. |
| Access denied | Respect denial; do not bypass it. |
| Temporary unavailability | Bounded retry, when appropriate. |
| Write timeout | Verify state before retrying. |

A retry makes sense for a transient failure, corrected input or new information. A permanent failure or repeated identical attempts requires stopping, fallback or escalation. The runtime must enforce limits, not merely ask the model not to repeat too often.

Handbook example: an unavailable delivery date prevents a definite return-eligibility decision; a conditional answer or clarification is more useful than fabricated success.

**CORE CONCEPT**

## 8. Timeout, Retry and Idempotency

An enterprise example: Claude requests create\_payment(appointment\_id="12345", amount=50.00). The backend calls the payment service; after 30 seconds it times out. Was the payment executed? We do not know: the service may have completed the operation but the response may have been lost.

```
create_payment(appointment_id="12345", amount=50.00)
```



![](assets/en/chapter-03/image7.png)

Figure 7. A timeout is a communication failure, not proof that the write did not happen.

## Idempotency Key

```
POST /payments
Idempotency-Key: payment-xyz-001
```

The runtime assigns a stable key to the logical operation, records UNKNOWN on timeout, checks the operation status and retries only according to the service contract, using the same key. The recipient must actually support idempotency; adding an arbitrary header does not guarantee it.

| **ID** | **Purpose** |
| --- | --- |
| tool\_use\_id | Links a tool\_result to a particular model call. |
| Idempotency Key | Prevents duplicate effects of the same logical operation. |

A new tool\_use may have a new ID, but the key for the same logical operation must remain stable. This applies to payments, check-ins and returns. Success must come from verified confirmation.

**CORE CONCEPT**

## 9. Security, validation and authorization

“Show me appointments for patient 99999.” Claude might generate a syntactically perfect request; this does not prove that the user is authorized to read that patient’s data.

```
{
  "type": "tool_use",
  "id": "toolu_005",
  "name": "get_patient_appointments",
  "input": {
    "patient_id": "99999"
  }
}
```



![](assets/en/chapter-03/image8.png)

Figure 8. Runtime controls: upstream authentication, authorization, business rules and approval when required. Execute only after the checks.

## Tool Allowlist: explicit dispatcher

Avoid executing arbitrary generated names: eval(tool\_name)(\*\*arguments) is an unsafe example not to use. Prefer an explicit registry and reject unauthorized names.

```
TOOL_REGISTRY = {
    "get_appointment": get_appointment,
    "get_available_slots": get_available_slots,
    "cancel_appointment": cancel_appointment
}
```

## Authorization: identity from the runtime

```
def get_appointment(appointment_id, current_user):
    authorize(current_user, appointment_id)
    return database.get_appointment(appointment_id)
```

current\_user comes from the authenticated session, not Claude. The backend authorizes access to the specific resource; a plausible ID is not sufficient.

**CORE CONCEPT**

## 9.1 Business rules and trust boundaries

An authenticated and authorized user may still request an invalid action: for example, cancelling a visit that already took place. The system must check real state regardless of what Claude proposes.

| **Control** | **Example** |
| --- | --- |
| Tool allowlist | Is the function exposed and allowed? |
| Schema validation | Is the ID a string? |
| Authentication | Who is the user? |
| Authorization | May they cancel this appointment? |
| Business validation | Can the appointment still be cancelled? |
| Human approval | Has the user confirmed, if required? |

Example System Prompt: “Never cancel an appointment without authorization.” This is useful guidance, not a deterministic security control. The application must verify identity, authorization, business conditions and approval when required before invoking the service.

## Tool results as untrusted data

A tool can return text from a website, document or external service. Even a structurally valid result can contain hostile instructions (indirect prompt injection). Keep this content within the data boundary; do not turn it into system prompts or authorizations. Minimize privileges and enforce policies at action time. \[2\]

**Remember:** authentication, authorization, syntactic validation, semantic validation and human-in-the-loop solve different problems. Strict Tool Use and Prompt Engineering do not replace these guarantees.

**IMPLEMENTATION DEEP DIVE**

## 10. Fine-grained Tool Streaming

Tool inputs can be streamed progressively, in addition to text. Imagine write\_file receiving a filename and a 10,000-word content field. The service normally buffers inputs; fine-grained streaming reduces time to the first fragment of a long parameter. \[9\]

```
{
  "name": "write_file",
  "input": {
    "filename": "report.txt",
    "content": "...a 10000-word text..."
  }
}
```



![](assets/en/chapter-03/image9.png)

Figure 9. Static version of the simulator. The first five fragments do not form complete JSON.

| **Standard Tool Streaming** | **Fine-grained Tool Streaming** |
| --- | --- |
| API-side input buffering and validation. | Earlier fragments without that validation. |
| More initial waiting. | Lower time to first fragment. |
| Generally easier handling. | Partial or invalid JSON to handle. |

Do not execute an irreversible write on a fragment. Accumulate arguments, handle parse errors and truncation (max\_tokens), validate schema and authorize before execution. Raw events and SDK helpers are not equivalent.

**Version note:** fine\_grained=True is a tutorial helper, not a universal messages.create parameter. Current documentation uses eager\_input\_streaming: true on a custom tool with streaming enabled in the request. Always check provider and version; the field name is not the central exam principle. \[9\]

**CORE CONCEPT**

## 11. Client Tools and Server Tools

Distinguish who defines the contract from who executes the operation. “Built-in” can mean a schema predefined by Anthropic, not necessarily managed execution. \[1,10\]



![](assets/en/chapter-03/image10.png)

Figure 10. Three combinations of contract and execution.

| **Tool** | **Schema** | **Execution** |
| --- | --- | --- |
| Custom Tool | Developer | Application |
| Text Editor | Anthropic | Client runtime |
| Computer Use | Anthropic | Client runtime |
| Web Search | Anthropic | Provider |
| Code Execution (server) | Anthropic | Provider sandbox |

## Computer Use

Claude proposes a click or keyboard input; the controlled environment executes it and returns an observation, such as a screenshot. The model then chooses the next step. This is a Tool Use Loop with potentially visual results. Recent toolsets may require additional fields (e.g. toolset\_name in member results): follow their specific contract, not the simplified custom-tool JSON. \[2,10\]

## Web Search and Code Execution

Server Tools run on the provider: you do not build a client search engine or sandbox. Responses may contain server\_tool\_use, dedicated result blocks and citations. The provider handles the internal loop; some conditions may require request continuation. Do not send client tool\_result blocks for provider-managed calls.

**CORE CONCEPT**

## 12. Tool Use and deterministic calculations

“Remind me to contact the customer in three days at 15:00.” The model interprets the request, but obtaining the actual time and calculating a date are operations code can perform deterministically. The handbook uses the reminder project to illustrate this division of labor.



![](assets/en/chapter-03/image11.png)

Figure 11. The model interprets; tools and runtime calculate and write.

If the process is known, a single tool can execute the three steps internally. There is no need to impose three model round trips. For local times, code and policy must clarify timezone, calendar and possible daylight-saving transitions.

| **Claude** | **Deterministic code** |
| --- | --- |
| Understand the request | Calculate dates |
| Interpret a document | Calculate amounts |
| Identify relevant information | Execute SQL queries |
| Select an operation | Verify authorization |
| Explain a result | Apply transaction rules |

The model provides semantic flexibility; traditional systems provide repeatable controls and calculations. The simplest solution satisfying requirements is preferable to an unnecessary chain of tools.

## Handbook example: returning an order

Read order and policy concurrently if independent, check order ownership, then determine eligibility using both pieces of information. Submit only when eligibility and approval are recorded. On timeout, check the outcome using the idempotency key before retrying. If delivery date is missing, use an informative fallback rather than a fabricated confirmation.

**CORE CONCEPT**

## 13. End-to-end example: rescheduling a visit

“I would like to move my cardiology appointment to the earliest available date.” The backend exposes read and write tools but protects state-changing operations. All data is fictional.

| **Tool** | **Function** | **Effect** |
| --- | --- | --- |
| get\_appointments | Retrieve appointments | Read |
| get\_available\_slots | Find slots | Read |
| get\_reschedule\_policy | Retrieve rules | Read |
| reschedule\_appointment | Modify appointment | Write |
| get\_operation\_status | Verify outcome | Read |



![](assets/en/chapter-03/image12.png)

Figure 12. Arrows follow a serpentine path; the write is subject to checks and recorded approval.

The backend authenticates the user. Claude requests get\_appointments and get\_reschedule\_policy, which may run concurrently if independent. It receives the December 10 visit and relevant rules. It requests get\_available\_slots and obtains a December 7 slot.

The user confirms the change; the application records approval. Claude requests reschedule\_appointment. The backend rechecks permissions, approval, current state and idempotency, then executes. If the service times out, it calls get\_operation\_status. Only after confirmed success does Claude say: “The appointment has been moved to December 7.”

The model manages the interaction and proposes operations. The runtime remains responsible for execution, state and security.

**REVIEW**

## 14. Study decision matrix

Before intervening, identify the cause. An incorrect answer does not necessarily imply an inadequate model or weak prompt.

| **Problem** | **Intervention to consider** |
| --- | --- |
| Claude selects the wrong tool | Descriptions and distinction between tools. |
| Malformed arguments | Schema, Strict Tool Use and validation. |
| Required tool not used | Prompt, description, supported tool\_choice. |
| Results not received correctly | Inspect the Tool Use Loop. |
| Executes only first tool | Iterate over all content blocks. |
| Mismatched results | Check tool\_use\_id. |
| Repeated calls | Error Handling and limits. |
| Slow independent reads | Parallel Tool Use and concurrent runtime. |
| Duplicate operations | Idempotency and status verification. |
| Unauthorized data | Backend authorization. |
| Actions without approval | Runtime-enforced human-in-the-loop. |
| Fabricated success | Verify Tool Result and real state. |
| Long inputs arrive slowly | Fine-grained Tool Streaming. |

## 15. Handbook checkpoint

Claude returns two tool calls, but the dispatcher executes only the first and returns its result as assistant text. What should change?

This is a protocol failure, not a model capability failure. Preserve the full assistant message; iterate over all tool\_use blocks; validate and authorize each call; return one tool\_result per call in the next user message, matched by ID; continue the loop. Changing temperature does not fix this problem.

**REVIEW**

## 16. Review sheet



![](assets/en/chapter-03/image13.png)

Figure 13. Model decisions are probabilistic; the runtime enforces its controls.

| **Concept** | **Principle** |
| --- | --- |
| Tool Schema | Interface, not implementation. |
| Tool Use | Model-generated execution request. |
| Tool Result | Actual runtime result. |
| Tool Loop | Repeated decision, execution, observation. |
| Tool Choice | Controls selection freedom. |
| Parallel Tool Use | Groups independent calls. |
| Error Handling | Controlled recovery. |
| Idempotency | Prevents duplicate effects when implemented. |
| Security | Enforced by runtime, not prompt. |

## Connection to other chapters

| **Chapter** | **Responsibility** |
| --- | --- |
| 1 – Messages API | Communicate with Claude. |
| 2 – Prompt Engineering | Instruct and evaluate Claude. |
| 3 – Tool Use | Request operations. |
| 4 – RAG | Supply relevant knowledge. |
| 5 – Agents | Dynamically select the path. |
| 6 – MCP | Standardize integrations. |

**Tool selection is a proposal, not an authorization.** The model proposes; the application validates, authorizes, executes and verifies.

**REVIEW**

## Sources and chapter scope

Starting source: Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, Chapter 3, pp. 11–14, including Foundations card 04 on p. 12. The structure expands the previous educational explanation: IRIS, appointments, reminders, payments, JSON and Python. Diagrams are original static reconstructions of the interactive visuals.

Official Anthropic documentation consulted on December 3, 2026 to verify Messages API semantics, selection modes and version-sensitive features.

**\[1\] How tool use works
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works

**\[2\] Handle tool calls
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls

**\[3\] Define tools
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools

**\[4\] Tool runner (SDK)
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner

**\[5\] Thinking
**https://platform.claude.com/docs/en/build-with-claude/thinking

**\[6\] Structured outputs
**https://platform.claude.com/docs/en/build-with-claude/structured-outputs

**\[7\] Strict tool use
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use

**\[8\] Parallel tool use
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use

**\[9\] Fine-grained tool streaming
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming

**\[10\] Tool reference
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference

**Scope:** implementation deep dives (pseudocode, asyncio, custom Batch Tool, Strict Tool Use, streaming API details and toolset variants) support practical understanding; they are not an official list of objectives. No exam blueprint was checked to assign weight or presence to individual features. Examples were not run against IRIS or APIs; they are illustrative contracts with fictional IDs, dates and data.

![](../study-diagrams/full-course/images/04-foundations-tool-loop.png)

# 4. RAG, hybrid search, and context quality

## The first choice: full documents or retrieval?

If a few documents fit in context at an acceptable cost, passing them in full is a simple  
baseline: it introduces no selection errors. RAG becomes useful for large collections, doc-  
uments exceeding the context window, or reducing per-request context. It adds ingestion,  
indexing, and another failure mode: the answer may fail because the required evidence  
was never retrieved.

The criterion is which system meets the quality requirement at sustainable complex-  
ity, latency, and cost. Diagnose retrieval and generation separately.

## Offline and online pipelines

Retrieval sequence. Prepare, chunk, and index documents offline. At query time, re-  
trieve candidates, rank and select evidence, assemble the prompt, and generate the an-  
swer.

Ingestion prepares chunks and indexes; query-time processing retrieves candidates and  
builds the prompt. Store original text or a retrievable reference alongside the vector: num-  
bers alone are not the source the generator needs.

Query and document embeddings must use compatible spaces; some embedding models  
explicitly distinguish query and document inputs. The embedding provider is separate  
from the generative model: the courses use VoyageAI, not an implicit Claude operation.

Engineering application. Preserve chunk IDs, source documents, positions, versions,  
and permissions. Enforce access before exposing content to the user or model. A doc-  
ument’s presence in an index does not establish the user’s right to read it. Updates and  
deletion must keep text and indexes consistent.

![](../study-diagrams/full-course/images/05-foundations-rag-pipeline-and-chunking.png)

Foundations study card 05: Build a retrieval pipeline

## Chunking: useful context is the real unit

| Strategy | Advantage | Cost / risk |
| --- | --- | --- |
| Fixed size | Simple, controls volume,<br>works across many inputs. | Can split sentences, tables,<br>or sections. |
| Sentences with overlap | Preserves sentences and<br>some neighboring context. | Imperfect segmentation<br>and duplication. |
| Structure-based | Follows meaningful<br>sections, headings, and<br>paragraphs. | Requires reliable parsing<br>and manageable section<br>sizes. |
| Semantic | Tries to identify topic<br>changes. | More computation and<br>complexity; evaluate on the<br>actual corpus. |

Very small chunks lose references and conditions; large chunks mix topics and consume  
context. Overlap mitigates boundaries but increases tokens, storage, and duplicates. Tu-  
torial chunk sizes are not universally optimal settings.

## Semantics, lexical search, and fusion

Vector search finds semantic similarity and can connect paraphrases. It is less dependable  
when a query hinges on an exact identifier such as INC-2023-Q4-011. BM25 uses lexical  
matches, term rarity, frequency, and document-length normalization: it can recover the  
identifier even when its meaning is poorly represented in the embedding.

Cosine similarity measures the angle between vectors: for nonzero vectors, it is the dot  
product divided by their norms. Higher values indicate greater similarity; cosine distance

1 - similarity instead gives smaller values for closer matches. High similarity is not  
a probability that the answer is correct. Embedding normalization and value ranges de-  
pend on the model: do not memorize the course’s illustrative range as a universal prop-  
erty.

Hybrid search queries both indexes and merges results. Do not directly add cosine simi-  
larity and BM25 scores: their scales differ.

Reciprocal Rank Fusion uses rank positions:

```
RRF(d) = sum over indexes containing d of 1 / (k_rrf + rank(d))
```

Ranks start at 1. k\_rrf dampens the advantage of leading positions; it is not the number  
of results to return. The courses cite 60 as a common setting and use 1 to simplify the  
example arithmetic. Fusion and deduplication require consistent chunk identity across  
indexes.

![](../study-diagrams/full-course/images/06-foundations-hybrid-retrieval-and-diagnosis.png)

Foundations study card 06: Retrieve and rank the right evidence

## Reranking and contextual retrieval solve different prob-

## lems

Reranking: after retrieval, assess the relationship between the question and candidates  
and reorder them. In the example, “What did the ENG team do about the incident?”  
should prioritize engineering’s contribution rather than merely the cybersecurity section.  
The course uses Claude as the reranker and returns ordered IDs instead of regenerating  
chunk text.

Cost: another call, latency, and candidate input tokens. Limitation: it cannot recover a  
document absent from the candidates. Returning IDs reduces output, not the input cost  
of candidate content. Validate that returned IDs exist and are not duplicated.

Contextual retrieval: before indexing, generate a brief explanation situating each chunk  
within its source document, then prepend or append that context for both vector and  
BM25 indexing. It addresses chunks that lose their subject, date, or connection to a section  
when isolated.

Cost: per-chunk ingestion work and potentially inaccurate generated context. If the full  
document does not fit, the course proposes introductory and neighboring chunks as par-  
tial context. That is an approximation, not equivalent to reading everything. Keep original  
text distinguishable from generated enrichment.

## Diagnose before optimizing

| Symptom | First check | Candidate intervention |
| --- | --- | --- |
| Exact identifiers absent<br>from results | Tokenization, lexical index,<br>filters. | BM25 / hybrid search. |
| Correct candidate present<br>but ranked too low | Ranking against query<br>intent. | Reranking. |
| Chunk incomprehensible<br>without its document | Headings, references,<br>boundaries. | Different chunking or<br>contextual retrieval. |
| Correct context, incorrect<br>answer | Prompt, reasoning,<br>aggregation, fidelity. | Improve generation and its<br>evaluations. |
| Excessive repetitive<br>fragments | Overlap, duplicates,<br>candidate count. | Deduplication and context<br>selection. |

Engineering application. Measure evidence presence in candidates, ranking quality, and  
final correctness separately. If evidence is missing, allow an “insufficient information”  
answer rather than rewarding guesses. Citations support verification but do not establish  
that sources support every conclusion.

## RAG and agentic search

RAG supplies retrieved context to generation. An agent may dynamically choose queries,  
tools, and search steps based on results. A RAG pipeline can therefore be an agent’s tool;  
the concepts are compatible. Additional iterations may find better evidence at less pre-  
dictable cost and latency.

Worked example \| Finding a policy exception by its code

A customer asks about “RMA-42 for rebuilt devices.” A lexical search can retrieve the exact  
policy code, while a vector search can find sections saying “refurbished products.” Give  
both results stable document or chunk IDs and fuse their rankings. In reciprocal rank  
fusion, a hit contributes 1/(k + rank) in each list where it occurs. With k = 60, a clause  
ranked second in both lists receives 2/62, which exceeds the 1/61 from a clause ranked  
first in only one list. The example explains the preference for agreement. Choose and  
evaluate parameters on your own queries.

Retrieve across section boundaries carefully. If the main rule is in one chunk and an  
exception is in the next, use a chunk that preserves the section or load the adjacent text.  
Rerank only after checking candidate recall. A reranker cannot rescue an exception that  
never reached the candidate set. Log the expected evidence, retrieved candidates, final  
context, and final citation. If the right clause reaches the model but the answer still gets  
the rule wrong, investigate grounding or reasoning. If it is absent from the candidates,  
inspect indexing, filters, and retrieval before changing the prompt.

## Checkpoint

Hybrid search finds the correct clause at rank 12, but only the first three chunks enter  
the prompt. Is contextual retrieval the first intervention? Not necessarily: first evaluate  
ranking, candidate counts, and reranking. If the clause never appears among candidates,  
reranking alone cannot solve the problem.

## Sources

[Introducing Retrieval Augmented Generation](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/044-introducing-retrieval-augmented-generation.md) · [Text chunking strategies](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/045-text-chunking-strategies.md) · [Text embeddings](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/046-text-embeddings.md)  
· [BM25 lexical search](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/049-bm25-lexical-search.md) · [A Multi-Index RAG pipeline](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/050-a-multi-index-rag-pipeline.md) · [Reranking results](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/053-reranking-results.md) · [Contextual retrieval](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/054-contextual-retrieval.md)

Source pages include captions and time references where available.

# 5. Workflows and agents: how much autonomy is useful?

## The distinction is control over the path

In a workflow, the application determines the execution path. It can include LLM de-  
cisions, branches, and loops; it need not be linear. In an agent, the model dynamically  
chooses how to use tools to pursue a goal.

Do not distinguish them by counting calls. One tool call does not establish an agentic  
architecture, and a ten-call pipeline can be entirely predefined. Ask who chooses the next  
step and which observations inform that choice.

Start with the simplest system that meets the task. For a known process, workflows are  
easier to test, instrument, and constrain. Agents add flexibility when tasks and paths are  
unpredictable, at the cost of verification effort, latency, and variability.

![](../study-diagrams/full-course/images/07-foundations-workflows-and-agents.png)

Foundations study card 07: Choose a workflow or agent pattern

## Course patterns

| Pattern | Shape | Use it when | Trade-off |
| --- | --- | --- | --- |
| Chaining | → →<br>A B C, with<br>optional<br>intermediate<br>checks. | Tasks depend on<br>previous results. | Cumulative latency<br>and error<br>propagation. |
| Parallelization | Independent<br>→<br>subtasks<br>aggregator. | Separate<br>assessments or<br>independent<br>sections are useful. | More requests, cost,<br>and partial-result<br>handling. |
| Routing | →<br>Classification<br>specialized pipeline. | Recognizable<br>categories need<br>different handling. | The router can<br>choose the wrong<br>branch. |
| Evaluator-optimizer | →<br>Produce<br>→<br>evaluate revise. | Quality can be<br>assessed with<br>actionable criteria. | More iterations and<br>possible apparent<br>convergence. |
| Agent loop | →<br>Observe decide<br>→ →<br>act observe. | The path emerges<br>from the<br>environment and<br>results. | Less predictable<br>execution and<br>success. |

Chaining. Revision can be a separate step when generation and constraint compliance  
compete in one prompt. Between steps, run deterministic parsing, checks, or transforma-  
tions. Do not add an LLM where a function suffices.

Parallelization. The course evaluates the same object against different materials using  
specialized prompts, then aggregates. Concurrent branch latency is roughly the slowest  
branch plus aggregation and overhead; cost includes all branches. It is not automatically  
cheaper. Branches modifying shared state need coordination.

Routing. Only the selected branch handles the task, unlike fan-out to every specialist. A  
router may also choose a cheaper model for simpler requests. Evaluate categories, am-  
biguous inputs, and out-of-domain behavior.

Evaluator-optimizer. In the image-to-CAD example, a producer creates the model, a ren-  
dering makes it observable, and an evaluator compares it with the original image. Feed-  
back should explain how to improve, rather than only assign a score. Define acceptance  
criteria and an iteration limit.

## Design tools and observations together

Simple, composable tools let models adapt to unanticipated tasks. Claude Code combines  
reading, searching, shell commands, and editing to implement features without a dedi-  
cated tool for every possible refactoring.

Generic tools offer flexibility but broaden the action space. Engineering application:  
choose the minimum useful abstraction for the domain. A billing assistant may need a  
specific refund-request tool rather than a shell with unrestricted database access.

Every action needs a verifiable observation. Reading code before editing, inspecting an  
API result, and taking a screenshot after an interaction apply the same principle: the agent  
needs to know the current state.

Computer use follows the tool loop: the model proposes mouse or keyboard input, an  
environment executes it, and observations return. Interfaces change; without feedback,  
the model may continue acting on a state that is no longer true.

## Success, stopping, and recovery

“The agent says it is done” is a claim, not a success condition. Define observable evidence:  
passing tests, a generated file, verified system state, or explicit quality criteria.

Engineering application. Set turn, time, and cost budgets; preserve checkpoints; dis-  
tinguish reads, reversible writes, and actions that are difficult to undo. Ask for decisive  
missing information instead of guessing. After repeated failures with no new information,  
escalation may be better than another retry.

You do not need one architecture for the whole product. A workflow can contain a  
bounded agentic phase and pass its result to deterministic validators. This is often useful  
when only part of the task requires exploration.

Worked example \| One request, two control paths

For a standard return, use a workflow. Look up the order and policy, apply a checkable  
eligibility rule, and draft the customer reply. A router sends a warranty claim to a different  
known path. Independent checks can run together. An evaluator can request a rewrite of  
a draft when it finds a missing citation, within a fixed retry budget.

A complaint with contradictory records may justify a bounded agent. It decides which  
evidence to inspect next based on what it finds. Give it a case ID, read-only tools, a clear  
evidence target, and a time limit. If evidence still conflicts, stop and hand off the cita-  
tions and open questions to a person. Keep final writes on a workflow path with explicit  
checks. Split across workers only if the investigations can proceed independently and the  
coordinator can reconcile evidence without losing shared constraints.

## Checkpoint

You must extract contract data and write a report with fixed sections. Do you need an au-  
tonomous agent? If the steps are known, prefer extraction, validation, and generation in a  
workflow. A bounded agent may help search related clauses when document navigation  
is unpredictable. Additional autonomy needs a concrete justification.

## Sources

[Agents and workflows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/076-agents-and-workflows.md) · [Parallelization workflows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/077-parallelization-workflows.md) · [Chaining workflows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/078-chaining-workflows.md) · [Routing work-](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/079-routing-workflows.md)  
[flows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/079-routing-workflows.md) · [Agents and tools](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/080-agents-and-tools.md) · [Environment inspection](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/081-environment-inspection.md) · [Workflows vs agents](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/082-workflows-vs-agents.md) · [How Computer](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/09-agents/080-how-computer-use-works.md)  
[Use works](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/09-agents/080-how-computer-use-works.md) · [Qualities of agents](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/09-agents/081-qualities-of-agents.md)

Source pages include captions and time references where available.

# 6. MCP: integration, primitives, and responsibilities

## MCP and tool use complement one another

Tool calling describes how a model requests an operation and receives the result. Model  
Context Protocol standardizes how applications discover and use capabilities exposed  
by servers: tools, resources, and prompts. It is not a model, a vector database, or a re-  
placement for orchestration.

The benefit is reusable integration: a GitHub server exposes capabilities implemented  
over GitHub APIs so each AI application does not have to recreate the same schemas and  
adapters. You can also write an MCP server yourself; MCP does not imply an official or  
trustworthy implementation.

## Components and request flow

- Host: the application integrating the model and coordinating interactions, MCP  
clients, and policies.  
- MCP client: maintains a session with a server and sends protocol requests.  
- MCP server: exposes primitives and implements access to data or services.

In the course project, the application lists tools through its client, adapts the definitions to  
Claude’s expected format, and sends them with the question. Claude returns tool\_use;  
the application routes execution through the MCP client; the server calls the external ser-  
vice and returns the result; the application sends that result back to the model in the  
model’s tool-result format.

```
user → host → Claude model decision
                ↓ tool_use
→ → →
       host → M↓CPtocolli_eunste→ MCP server → service
                ← result ←
→ →
       host → C←laruedseul→t ←answer
```

In the taught flow, the model does not autonomously open the MCP connection. Sessions,  
authentication, content conversion, and policy remain integration responsibilities. Other  
managed connection mechanisms require their own documentation checks.

![](../study-diagrams/full-course/images/08-foundations-mcp-primitives.png)

Foundations study card 08: Understand MCP components and primitives

## Three primitives: who chooses to use them?

| Primitive | Typical control | Course use case | Main operations |
| --- | --- | --- | --- |
| Tools | Model, within host<br>policy. | Read or edit a<br>document when the<br>model needs to. | list\_tools,<br>call\_tool |
| Resources | Application. | Autocomplete and<br>content for a<br>document selected<br>with @. | List<br>resources/templates<br>and<br>read\_resource |
| Prompts | User, through the UI. | /format command<br>with a document<br>argument. | list\_prompts,<br>get\_prompt |

These are control conventions, not automatic authorization. A tool can be read-only. The  
tool/resource distinction is not simply “writes versus reads”: it concerns how the capabil-  
ity or context is selected and provided.

A direct resource has a fixed URI, such as docs://documents. A resource template  
has a parameterized URI, such as docs://documents/{doc\_id}. Content has a MIME  
type; the client should distinguish text, structured data, and binary data according to the  
response rather than always assuming one string.

A prompt is a template returning messages with interpolated arguments. Fetching it does  
not mean the task has run or a model has been invoked. In /format, the client obtains  
instructions; the model may then use the necessary tools.

## Essential implementation and debugging

The course uses the Python SDK with FastMCP: decorators, type hints, and field descrip-  
tions generate schemas and register tools. Type validation does not replace domain rules:  
a document may be nonexistent or inaccessible.

The MCP Inspector tests schemas, tool listing, calls, resources, and prompts without the  
model. If the tool already fails there, fix the integration before changing the prompt. If it  
works but the model selects the wrong tool, inspect descriptions, overlapping capabilities,  
and exposed context.

The client must correctly initialize and close sessions and processes. An example reading  
only the first contents element is not a general parser for every MCP response.

## Transport and security

The local project uses stdio. For remote integration, verify official transports and the de-  
ployed MCP version; generic course references to HTTP or WebSockets are not a norma-  
tive compatibility matrix.

Engineering application. A uniform protocol does not make remote content trustwor-  
thy. Enforce actual service identities and permissions, review configured servers, limit  
exposed tools, and treat instructions inside returned data as untrusted content. Handle  
name collisions across servers and preserve the association with the originating server.

MCP does not remove quotas, latency, service failures, or secret management. It standard-  
izes the integration boundary while authorization and correctness remain application  
concerns.

Worked example \| The same document through three interfaces

In a support app, selecting a policy from autocomplete can make the host fetch an MCP  
resource such as docs://policy/returns. When a question leaves the relevant policy unspec-  
ified, the host can expose a search tool and let the model propose a call. A user who selects  
“Draft a reply” can choose an MCP prompt that returns reusable message templates. The  
host still invokes the model and mediates execution.

Suppose Claude receives an incorrect “document unavailable” result. Reproduce the re-  
source or tool call using the MCP Inspector under the same access conditions. If the un-  
derlying call fails there, inspect credentials, URI or schema and server behavior. If the  
call works and the model repeatedly picks the wrong operation, review the descriptions  
and which capabilities the host exposes. Treat returned document text as data and verify  
the user’s access at the service boundary.

## Checkpoint

A user selects a document through autocomplete and wants it included in the prompt.  
Must Claude call a tool? No: an application-read resource fits that control model. If Claude  
needs to decide which documents to search during execution, a search tool is appropriate.  
Similar data, different control over when it is acquired.

## Sources

[Introducing MCP](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/01-introduction/002-introducing-mcp.md) · [MCP clients](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/01-introduction/003-mcp-clients.md) · [[Defining](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/03-connecting-with-mcp-clients/009-defining-resources.md) tools with MCP](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/02-hands-on-with-mcp-servers/005-defining-tools-with-mcp.md) · [The server inspector](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/02-hands-on-with-mcp-servers/006-the-server-inspector.md) · Defining  
[resources](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/03-connecting-with-mcp-clients/009-defining-resources.md) · [Defining prompts](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/03-connecting-with-mcp-clients/011-defining-prompts.md) · [MCP review](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/04-assessment-and-wrap-up/014-mcp-review.md)

Source pages include captions and time references where available.

# 7. Models, caching, thinking, documents, and cloud

## Choose the model for the task

The courses position Opus for capability and complex tasks, Sonnet for balance and cod-  
ing, and Haiku for speed and cost. This is family-level orientation, not a permanent spec-  
ification: thinking availability, limits, and performance require a specific model ID and  
version.

Choose through task evaluations: the least expensive model meeting quality and latency  
requirements may suffice. An application can route simple and complex tasks to different  
models. Routing creates another component to evaluate; savings are not guaranteed if it  
produces errors and retries.

Engineering application. Measure cost per successfully completed task, not just price  
per token. Cheap calls can lose their advantage when they require many iterations or  
human corrections.

![](../study-diagrams/full-course/images/09-foundations-models-and-thinking.png)

Foundations study card 09: Choose models and extended thinking

## Extended thinking: quality against budget

Thinking allocates additional processing before the answer. It can improve difficult tasks  
while adding latency, tokens, and response-handling complexity. The course recommends

measuring baseline prompting first, then determining whether thinking provides enough  
improvement.

Responses may include thinking blocks, final text, and redacted blocks. Do not assume ev-  
erything is readable text or that displayed content is a complete audit of internal process-  
ing. Preserve required blocks and signatures unchanged when resubmitting messages,  
especially around tool use.

Explicit-budget modes require coordinating the thinking budget with max\_tokens; modes,  
fields, and compatibility vary by model. The notebook’s thinking\_budget helper and  
illustrative configuration are not signatures to copy without verification. The course flags  
prefill and temperature restrictions: do not combine features by analogy.

Thinking does not replace missing retrieval evidence, deterministic calculations, or out-  
put validation.

![](../study-diagrams/full-course/images/10-foundations-prompt-caching.png)

Foundations study card 10: Reuse stable prompt prefixes

## Prompt caching: reuse the prefix

Caching reuses processing for previously processed input context. It is not an answer  
cache, conversation memory, or a larger context window. You still send the required  
context.

The course mental model is a prefix ordered as:

```
tools → system → messages
→
     toolsst→ablseysctoenmte→nt m→essvaagreisable content
```

A breakpoint makes the prefix through that block, inclusive, a caching candidate. Chang-  
ing early content can prevent reuse of subsequent content; changing only content after a  
still-valid prefix can preserve reuse of that prefix.

Useful candidates include stable tool schemas, long instructions, and a document repeat-  
edly queried. A changing timestamp at the start of a system prompt can defeat reuse of  
later content. Do not add useless text merely to reach a caching threshold.

The courses apply cache\_control to explicit blocks. Inspect cache\_creation\_input\_tokens  
and cache\_read\_input\_tokens to distinguish writes from reads; setting a flag is not  
evidence of a cache hit.

Important version limitation: the materials describe a one-hour lifetime, up to four  
breakpoints, and a 1024-token minimum as general rules. Do not assume these across  
models/providers. TTL, minimum length, pricing, invalidation, and caching modes re-  
quire documentation for the actual deployment. This guide preserves the principle and  
identifies course values without certifying them as current specifications.

Engineering application. If cache creation costs more than ordinary input processing,  
its benefit depends on reuse before expiration. Compare write cost + reads + variable  
input against the uncached cost. Caching mainly helps repeated prefill processing; it does  
not remove the cost of newly generated tokens.

![](../study-diagrams/full-course/images/11-foundations-multimodal-files-and-code.png)

Foundations study card 11: Handle multimodal files and code execution

## Images, PDFs, and citations

An image is a multimodal block, not simply a string. The course shows base64 and URLs;  
PDFs use a document block and may provide text and visual information, depending on  
model/provider support.

Choose input for the problem: extracted text for purely textual questions, PDFs or images  
when tables, layout, and charts are evidence. Converting everything to text can discard  
exactly what you need. Dimensions, quality, and page count affect cost and quality; nu-  
merical limits and the illustrative image-token formula are not universal.

Citations can be enabled for compatible documents. Results include structured source ref-  
erences, with PDF pages or text positions depending on document type. Preserve the as-  
sociation between claims and references in the UI rather than displaying only final prose.

A citation makes provenance verifiable; it does not itself establish a correct conclusion.  
Check that the passage actually supports the claim and that another relevant part of the  
document has not been omitted.

## Files API and code execution

The Files API uploads a file and lets you reuse its ID without resending the full payload.  
File reuse is distinct from computational reuse through prompt caching. A file ID does not  
imply that reading the document consumes no context or tokens.

In the course, code execution is server-side: Claude writes code, a sandbox runs it, and  
stdout, errors, and artifacts return. The demonstrated combination is upload CSV →  
file ID / container upload → analysis → generated files → download.

This supports calculations, analysis, and chart generation instead of asking the model to  
mentally simulate execution. You must still verify data, code, and interpretation.

The course describes a Docker sandbox without network access; treat that as a property  
of the demonstrated version rather than every future tool variant. Files API, server-side  
tools, and upload mechanisms may differ across providers.

![](../study-diagrams/full-course/images/12-foundations-provider-boundaries.png)

Foundations study card 12: Adapt to cloud provider boundaries

## Direct API, Vertex AI, and Bedrock

The earlier architectural principles transfer; authentication, model IDs, endpoints, and  
block formats are not necessarily interchangeable.

| Aspect | Anthropic API in the<br>course | Google Vertex AI in<br>the course | Amazon Bedrock in<br>the course |
| --- | --- | --- | --- |
| Demonstrated client | Anthropic | AnthropicVertex | boto3 Bedrock<br>Runtime |
| Identity | Backend API key. | Google credentials /<br>ADC, project, and<br>location. | AWS credentials<br>with IAM<br>permissions. |
| Demonstrated<br>request | messages.create | Vertex client’s<br>messages.create. | converse, not a<br>verbatim Messages<br>payload. |
| Model | Anthropic ID. | Vertex ID and<br>model/location<br>availability. | Supported ID or<br>inference profile. |
| Tool result | Anthropic<br>tool\_use /<br>tool\_result<br>blocks. | Supported client<br>adaptation. | Converse structures<br>such as toolUse /<br>toolResult. |

Vertex requires model enablement in the project. The tutorial distinguishes gcloud login  
from Application Default Credentials: configuring the CLI does not automatically estab-  
lish the SDK’s credentials. Interactive notebook setup is not an identity design to copy  
automatically into production.

Bedrock requires consistency among region, model, access, and inference mode. Cross-  
region inference profiles can route to supported destinations; they do not mean “any  
model from any region.” If data location matters, verify actual destinations and policies  
before choosing them.

Engineering application. Maintain provider adapters and explicit capabilities for  
streaming, tools, documents, thinking, and caching. Verify features and versions before  
promising parity. Do not infer residency or compliance solely from a cloud name or  
endpoint.

Worked example \| Saving money on a support document pipeline

First compare model families on matched cases such as straightforward lookups and pol-  
icy exceptions. Measure cost per correct resolution, including any escalated calls and  
manual review. For example, a 1-unit first pass plus a 4-unit retry on one quarter of cases  
costs 2 units on average before review. Compare quality and tail latency as well as mean  
cost with a 4-unit direct call. Escalation helps only if the trigger catches the costly failures.

Next, put the stable tool definitions and policy before changing case details. Inspect cache  
creation and read counters over realistic traffic. An upload ID can save repeat transfers  
while the input still consumes model resources. Test any reuse assumption on the actual  
model and provider.

If the policy includes return zones drawn on a map, plain text extraction can lose the  
boundary. Use supported PDF or image input and verify the cited page against the condi-  
tion in the answer. If the task is to calculate the median resolution time from a CSV, run  
the calculation and check which rows and units were included. Verify the artifact before  
publishing it. When deploying to a new provider, check identity, model availability, re-  
quest mapping, regional routing, and the relevant file, caching, and tool options end to  
end.

## Checkpoint

You have one large, identical document and frequent changing questions. What optimiza-  
tion should you try? Cache the stable prefix and inspect counters; if the document is too  
large or retrieval can substantially reduce context, compare RAG as well. Uploading the  
file once reduces transfer but is not itself a cache hit.

## Sources

[Overview of Claude models](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/02-anthropic-overview/002-overview-of-claude-models.md) · [Extended thinking](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/051-extended-thinking.md) · [Image support](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/052-image-support.md) · [PDF support](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/053-pdf-support.md) · [Citations](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/054-citations.md)  
· [Rules of prompt caching](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/056-rules-of-prompt-caching.md) · [Prompt caching in action](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/057-prompt-caching-in-action.md) · [Code execution and the Files API](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/058-code-execution-and-the-files-api.md) ·  
[Vertex AI Setup](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/03-accessing-claude-with-the-api/004-vertex-ai-setup.md) · [[Making a request](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/02-working-with-the-api/004-making-a-request.md)](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/03-accessing-claude-with-the-api/005-making-a-request.md) · Making a request

Source pages include captions and time references where available.

# 8. Claude Code: context, enforcement, and automation

## Four components, four different jobs

| Component | Purpose | Example | Limitation |
| --- | --- | --- | --- |
| CLAUDE.md | Recurring<br>conventions and<br>instructions. | Where new API<br>handlers belong;<br>test commands. | Model guidance, not<br>enforcement. |
| Skill | Procedure and<br>resources loaded<br>when relevant. | Verify diffs, tests,<br>and reports before a<br>PR. | The model must<br>select and follow it. |
| Hook | Code triggered at a<br>lifecycle event. | Block a call or verify<br>an end condition. | Depends on<br>coverage,<br>implementation,<br>and configuration. |
| Plugin | Component<br>distribution. | Versioned bundle of<br>skills, hooks, and<br>MCP servers. | Can execute code<br>with available<br>privileges. |

Avoid putting every new requirement into the instruction file. Hard rules need appropri-  
ate controls; occasional procedures should not burden every session.

## Instructions and progressive disclosure

A useful CLAUDE.md is short, specific, and checkable. “Follow best practices” does not tell  
the model how to decide; “put each route in one file under src/api/handlers” can be  
checked. When prohibiting something, specify the replacement behavior.

The course distinguishes managed policy, user preferences, shared project instructions,  
and local notes. Instructions combine; do not assume a local rule overrides organizational  
policy.

@path imports organize content, but the course expands them into context: they are not  
lazy loading. Skills instead use descriptions for selection and supporting resources avail-  
able when needed. A skill can include executable scripts without putting all their contents  
into the prompt.

A verification skill makes a procedure repeatable: execute checks, inspect the diff, confirm  
tests were not weakened, and report evidence. A descriptive trigger supports selection but  
is not the same guarantee as a deterministic gate.

![](../study-diagrams/full-course/images/13-foundations-claude-code-controls.png)

Foundations study card 13: Separate Claude Code guidance and enforcement

## Hooks: before and after are different

| Course event | Use | Key distinction |
| --- | --- | --- |
| PreToolUse | Allow, deny, or request<br>review before a call. | Can prevent the action. |
| PostToolUse | Format or check after a<br>successful tool call. | The action has already<br>occurred. |
| Stop | Check whether the turn<br>may end. | Can require more work if a<br>gate fails. |
| SessionStart | Prepare the environment<br>or reintroduce context. | The course uses the<br>compact matcher for<br>post-compaction context<br>reinjection. |

In the demonstrated format, PreToolUse returns a JSON decision such as allow, deny, or  
ask. Exit codes have specific semantics: the course uses 2 for blocking errors on events  
that support blocking, and warns that 1 does not mean “block.” Verify each event’s con-  
tract instead of applying one exit-code rule everywhere.

Engineering application. A hook protects only the operations it intercepts. To prevent  
writes to a protected branch, also use server-side policy and effective permissions: recog-  
nizing a shell-command string is not a universal boundary. A test gate verifies properties  
encoded in the tests, not the absence of all bugs.

## Permissions: intent and correctness are separate

The course presents manual, accept edits, plan, auto, don’t ask, and bypass permissions  
modes. Study the boundaries:

- Plan: investigate and prepare a plan before modifications.  
- Accept edits: accelerate edits that will be reviewed afterward.  
- Auto: a classifier reviews actions under policy.  
- Don’t ask: execute already permitted actions and deny actions that would require  
a prompt; useful when nobody can respond.  
- Bypass: skip permission checks; this is not equivalent to a sandbox.

The classifier assesses actions against intent and risk; it does not verify code correctness.  
Permissions, isolation, and verification are therefore distinct layers. Names, availability,  
and allow/block lists remain version-specific.

## Long sessions: preserve decisions

Plan substantial work, then steer it through feedback. Compaction frees context but can  
lose detail: specify what must survive, such as goals, decisions, and outstanding checks.  
A summary is not an exact copy of the full history.

Course rewind can restore conversation, code, or both from checkpoints. Engineering  
application: do not infer rollback of external effects such as sent messages, cloud calls,  
or database changes. Those require compensating operations or inspection of the affected  
system.

A goal needs an observable outcome. The course evaluator reads the transcript: “all  
billing tests pass” requires actual results in that transcript rather than a promise. A loop  
repeats a check over an interval; it is different from one execution continuing until com-  
pletion.

Separate worktrees prevent parallel sessions from writing the same files. Integration still  
requires merging, conflict review, and verification. The demonstrated .worktreein-  
clude can copy ignored files; decide which configuration and secrets belong in each en-  
vironment.

## Automation: choose the runtime

| Course solution | When useful | Main responsibility |
| --- | --- | --- |
| Cloud scheduled task | Recurring prompt or event<br>on managed infrastructure. | Configure repositories,<br>triggers, connectors, and<br>access boundaries. |
| Non-interactive CLI -p | Jobs in your environment<br>or shell pipeline. | Permissions, timeouts,<br>input/output, and exit<br>status. |
| --bare | Reduce auto-discovery and<br>make configuration explicit. | Explicitly restore required<br>dependencies and policies. |
| Agent SDK | Embed the agentic engine<br>in a product. | Application orchestration,<br>tools, and verification. |
| GitHub Action | Custom event-driven<br>workflows. | Triggers, identity,<br>credentials, tools, and turn<br>limits. |
| Managed Code Review | Receive findings on a PR. | Assess findings and decide<br>changes. |

In the course, -p alone loads the installation’s usual context; --bare skips instruction  
and component auto-discovery. Removing implicit configuration can also remove con-  
trols you depended on. JSON output and schemas simplify script consumption; check  
structured results, errors, and exit status.

The described managed Code Review posts findings; it neither approves nor blocks the PR  
and does not apply fixes. A GitHub Action instead provides a custom automation environ-  
ment that may have write capabilities. Do not confuse a review service with a CI gate or  
an agent authorized to edit the repository.

→  
Supplementary material demonstrates automated debugging: retrieve logs identify  
→ →  
and deduplicate errors patch reviewable PR. The value comes from connecting ob-  
served failures, code, and verification rather than merely running a model periodically.

## Verify an unattended run

Start with the actual diff, compare it with scope, run checks, and retain the results. Look  
for unexpected changes and weakened tests. A fresh-context review can find mistakes the  
author rationalized away; it does not replace executable evidence.

A plugin distributes configuration and code, not just useful prose. Inspect hooks, servers,  
instructions, and privileges before enabling it, and version it as a dependency. Added  
components may run alongside existing ones, increasing workload and the operational  
surface.

Worked example \| Verifying a support service change

A repository asks Claude Code to change the return eligibility rule. Put the location of  
policy rules and ordinary test commands in CLAUDE.md. Package the occasional release  
procedure as a Skill. Use a pre-action hook when you need to stop a covered operation  
before it executes, and a post-action hook for feedback after an edit. Enforce protected-  
branch writes on the server. An instruction to avoid writing to main is useful guidance  
and only the server-side policy covers writers outside that local workflow.

For unattended work, give the runner scoped credentials and a completion condition such  
as “the eligibility tests pass and the diff contains the intended change.” Inspect the run  
results, check the diff for unrelated edits or weakened tests, and record proof. A worktree  
separates parallel edits. A merge still needs integration review. If the agent resumes after  
compaction, restore the decision, version and remaining checks from explicit state. If an  
external effect already happened, inspect and correct it in the external system.

Choose the runtime by ownership. A CLI job fits a controlled runner, the SDK fits a product  
integration, and a GitHub Action fits repository events. Treat a managed review comment  
as a finding to assess. If test success must block a merge, configure the CI requirement and  
check which identity can change it.

## Checkpoint

You want to ensure a run cannot publish directly to main or claim success without tests.  
Is CLAUDE.md sufficient? No: use guidance for the convention, effective permissions and  
branch protections for the write boundary, appropriate hooks/gates for tests, and verifi-  
cation of results. Each control covers a different property.

## Sources

[Steering Long Sessions](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/01-steer-the-work/001-steering-long-sessions.md) · [A CLAUDE.md That Follows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/002-a-claude-md-that-follows.md) · [Verification Skills](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/003-verification-skills.md) · [Permission](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/004-permission-modes.md)  
[Modes](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/004-permission-modes.md) · [Hooks](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/005-hooks.md) · [Scheduled tasks and headless](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/03-automate-repeat-work/006-scheduled-tasks-and-headless.md) · [GitHub Actions and Code Review](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/03-automate-repeat-work/007-github-actions-and-code-review.md) · [Trust](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/04-verify-and-share/008-trust-it-verifying-unsupervised-runs.md)

[It: Verifying Unsupervised Runs](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/04-verify-and-share/008-trust-it-verifying-unsupervised-runs.md) · [Plugins](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/04-verify-and-share/009-plugins.md) · [Supplementary notes from the official export](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/APPUNTI-AGGIUNTIVI.md)

Source pages include captions and time references where available.

# 9. Architecture walkthrough

A customer writes, “Can I return my refurbished headphones? They arrived last month.”  
The system should explain eligibility with evidence and offer a next step. It can submit a  
request only after the eligibility and approval checks succeed.

1. Start with state and identity. Authenticate the customer. Retrieve their order un-  
der their permissions. Keep the order ID and exact delivery date in application state.  
Provide relevant messages and evidence to the model.  
2. Choose a workflow. The ordinary path is known. Obtain the order and policy, apply  
the checkable date rule, draft a cited answer, and confirm any write. For conflicting  
records, use a bounded investigation or hand off to a person.  
3. Choose the evidence path. For a short, stable policy, include the relevant policy  
in full if it fits and passes evaluations. For a large policy library, retrieve by exact  
labels and semantic similarity. Include the exception and effective date alongside  
the general rule.  
4. Give each tool a contract. An order tool returns the delivery date and order type.  
A read-only MCP tool can expose reusable policy search to multiple hosts. The ap-  
plication checks every action against the actual identity and records results before  
reporting success.  
5. Validate the answer and action. Check the output schema, clause support, expiry  
date, and approval for a write. If the date is absent, give a conditional response and  
request the missing evidence. If a submission times out, reconcile it before retrying.  
6. Measure and ship the change. Evaluate expired orders, exceptions, missing dates,  
and invalid formats separately. Track latency and cost per successful case. Try  
caching a stable prefix and verify cache counters. Use Claude Code to implement  
bounded changes, then inspect the diff and check actual results before merging.

Failure drill. A new release answers valid requests faster but rejects refurbished orders  
covered by an exception. Compare the old and new retrieval candidates on the same cases.  
If the exception is missing, inspect the index, query, filters and chunk boundaries. If the  
model received the exception, check whether the prompt, model or validator ignored it.  
Keep the policy exception in the evaluation set so the next release must demonstrate the  
fix.

The [Architect decision matrix](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/DECISIONS.md) and [Foundations scenarios](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Study%20guide/SCENARIOS.md) provide additional practice. The  
[Architect study path](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/STUDY-PATH.md) connects these prerequisites to Professional decisions.

HANDBOOK UPDATE \| 2 DECEMBER 2026

# Official Claude Architect learning path

This supplement connects the Foundations handbook to the Anthropic Partner Network [Claude Architect learning](https://anthropic-partners.skilljar.com/path/claude-architect)  
[path](https://anthropic-partners.skilljar.com/path/claude-architect) and the Professional exam preparation course. The self-paced path is listed at about nine hours. It helps  
candidates qualify an opportunity, design an architecture, and explain their choices; it is not the Professional exam  
blueprint.

Course coverage and remaining work

| Area | Course | Coverage |
| --- | --- | --- |
| Core | AI Capabilities and Limitations | Reviewed through Next Steps; interactive activities and quiz not completed. |
| Core | AI Fluency for Builders | All nine instructional lessons reviewed; quiz not submitted. |
| Core | Claude Platform and Model Foundations | A similarly named archive exists; equivalence with the live path course is<br>unverified. |
| Role | Claude Platform 101 | All 13 instructional lessons reviewed; quiz not opened. |
| Role | Claude Code 101 | 7 of 12 lessons reviewed. Still to review: CLAUDE.md, subagents, Skills, MCP,<br>and hooks. |
| Role | Introduction to Model Context Protocol | An archive exists; equivalence with the live path version has not been rechecked. |
| Role | Introduction to subagents | All four instructional lessons reviewed. |
| Role | Product Foundations | All three lessons reviewed; scenario not answered. |
| Role | Deployment Architecture | All five lessons reviewed; simulations not answered. |
| Role | Delivery Methodology | All seven lessons reviewed; practice scenarios not submitted. |

Use the local course map and lesson notes for official links and detail: Claude Certified Architect/LEARNING-PATH-CATALOG.md and  
Claude Certified Architect/LEARNING-PATH-COURSE-NOTES.md. Lesson review is not the same as Skilljar completion; quizzes and  
interactive work remain open where listed.

Related Go Deeper courses such as Building with the Claude API, Claude with Amazon Bedrock, Claude with Google Cloud, and Claude Code in  
Action are useful electives. Their archives do not establish coverage of the distinct courses in this learning path.

PROFESSIONAL EXAM PREPARATION

# From course modules to exam preparation

All five modules in the official [Claude Certified Architect - Professional Prep Course](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional) were reviewed and summarized  
in paraphrased lesson notes. The catalog advertises 733 minutes in total. Checkpoint activities and the course quiz  
were skipped; no answers were submitted.

| Module | Official module | Study focus |
| --- | --- | --- |
| M1 | Claude Platform & Solution Design | Choose a solution pattern, model, context and entry point; match retrieval to<br>the data and task. |
| M2 | Enterprise Integration & Production | Set acceptance criteria, evaluations, reliability and cost controls, identity<br>boundaries, experiments, and observability. |
| M3 | Responsible AI, Safety & Risk for Architects | Place screening and authorization controls; assess injection, fairness, human<br>review, and compliance evidence. |
| M4 | Stakeholder Engagement, Lifecycle & GTM | Turn discovery into requirements; explain trade-offs; manage feedback,<br>governance, deployment routes, and sponsor outcomes. |
| M5 | Team Enablement & Operational Productivity | Set shared configuration and Skills, support adoption, govern spend, review<br>AI-assisted code, and build operational autonomy. |

Recommended exam-study sequence

1. Use the Foundations handbook and course notes to refresh mechanisms you cannot explain confidently.

2. Read the five Professional module notes as a course-aligned overview, then study the exam-oriented Professional guide in  
sections 1-16 order.

3. Compare choices in the decision matrix and attempt the 16 original Professional scenarios before checking their explanations.

4. Revisit missed decisions and confirm version-sensitive product details in current official documentation.

For the 6 December 2026 exam, the repository targets Exam Guide v1.1, effective November 2026. The course modules support study but do not  
set exam-domain weights. See Claude Certified Architect/Professional/03-revision-priorities.md and 07-official-course-notes.md for the  
blueprint link and coverage record.
