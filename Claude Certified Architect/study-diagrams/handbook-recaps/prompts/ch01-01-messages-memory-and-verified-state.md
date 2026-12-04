# 01/40 · Chapter 01 · MESSAGES, MEMORY AND VERIFIED STATE

Target image filename: images/ch01-01-messages-memory-and-verified-state.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four upper panels with API envelope, database, summary document and locked state. Below, show stored history branching to summary plus recent messages, then to the next request. Keep verified application state in a separate locked database.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 01 RECAP | 01/07
MESSAGES, MEMORY AND VERIFIED STATE

1 · THE MESSAGES CONTRACT
Send model, max_tokens, system and messages. The backend protects credentials, authenticates the user and chooses accessible data. Instructions guide behavior; backend checks enforce policy.
2 · STATELESS CONVERSATION
The standard API needs the relevant earlier messages again. Store complete content blocks, including tool calls and results. A message ID is not a tool-call ID.
3 · CONTEXT MANAGEMENT
History preserves turns. A Context Window limits the current request. Summaries and compaction reduce history, with possible information loss. Keep recent messages and required tool pairs intact.
4 · VERIFIED STATE
Store exact IDs, permissions, dates and operation status outside model summaries. Send a manual summary as delimited conversation data.
DEEP DIVE
Native compaction and Message Threads are version-dependent alternatives. Preserve required signed blocks. Server-side thread state and Prompt Caching solve different problems.
FLOW
Full history → Summary + Recent messages → Next request
REMEMBER
A remembered claim still needs verified identity, evidence and authorization.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 38–309.
Place this image in the Chapter 1 recap group, in position 1/7, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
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

</source-material>
