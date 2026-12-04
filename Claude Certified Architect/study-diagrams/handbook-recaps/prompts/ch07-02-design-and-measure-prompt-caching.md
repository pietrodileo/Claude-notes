# 29/40 · Chapter 07 · DESIGN AND MEASURE PROMPT CACHING

Target image filename: images/ch07-02-design-and-measure-prompt-caching.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels and wide stable-prefix strip with separate tools, system, document and customer suffix. Lower TTL timeline and usage counters.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 07 RECAP | 02/04
DESIGN AND MEASURE PROMPT CACHING

1 · REUSE PREFILL
Prompt Caching reuses stable prefix computation. The request still supplies content; cached tokens still count toward context. Decode generates each new answer.
2 · ORDER THE PREFIX
tools → system → messages.
Place stable instructions and documents before changing questions, timestamps and customer data. A breakpoint covers the prefix through its block.
3 · CHOOSE CACHE MANAGEMENT
Explicit breakpoints suit stable documents. Multiple breakpoints accommodate different update rates. Compatible automatic caching follows growing input. Check TTL, minimum sizes and cache invalidation.
4 · MEASURE HITS AND COST
Inspect cache_creation_input_tokens and cache_read_input_tokens. A cache_control setting alone proves neither reuse nor savings. Reads refresh TTL under the documented contract.
COMPARE MECHANISMS
RAG selects evidence and can reduce input size.
Caching reuses computation for repeated input.
They can work together.
COST CHECK
Include writes, reads, variable input, output and expiry. Static simulator results are illustrative, not current price promises.
REMEMBER
Changing content before the breakpoint can invalidate the reusable prefix.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 5546–5820.
Place this image in the Chapter 7 recap group, in position 2/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 3 · Prompt Caching: the mechanism

The Messages API is stateless with respect to the conversation: the backend must build and resend the required context. Imagine a 40,000-token technical manual queried five times. Without caching, its input processing is repeated for each request even if only the question changes.

![](assets/en/chapter-07/figure-06.png)

### Prefill and Decode

Prefill is the processing of input. Decode is the generation of new output tokens. Prompt Caching reduces repeated prefill work on a previously seen prefix. The variable part is still processed and a new response is generated.

Technical extension · not an exam priority. The mental model is a Transformer KV cache: Key and Value representations calculated for Attention can be reused to avoid repeated processing. This is a technical analogy, not a specification of Anthropic’s proprietary architecture. The provider documents reuse of prefix processing, not a particular physical representation.

### Numerical example

```
System prompt:       2,000 tokens
Technical manual:   50,000 tokens
User question:          50 tokens
Total input:        52,050 tokens
```

Even on a cache hit, prefix tokens count toward the Context Window. Caching can reduce cost and latency; it does not enlarge the window, implicitly preserve chat history or cache responses. The backend still sends the context, or the file references supported by the API.

Key principle. Do not confuse computational reuse with conversation memory or file upload. [S1]

CHAPTER 7 / FOUNDATIONS

## 3.1 · Why is it a stable prefix?

A prefix is the sequence starting at the beginning of the input. “Stable” means that sequence stays identical across requests. It does not mean it must be a System Prompt or can never change in the future.

![](assets/en/chapter-07/figure-07.png)

![](assets/en/chapter-07/figure-08.png)

Why not retrieve the identical fragments in the middle of the prompt? In an autoregressive Transformer, token representations also depend on earlier tokens. Consider two sentences:

```
The Java language is interesting.
The Java island is interesting.
```

The same final portion is interpreted in two different contexts. In general, you cannot reuse its computation while ignoring the preceding context. The analogy explains why caching is cumulative: an earlier change can invalidate everything after it.

### Logical order in the Messages API

![](assets/en/chapter-07/figure-09.png)

Tool definitions, long instructions, few-shot examples and repeated documents are natural candidates. Timestamps and case-specific data tend to vary. If tools change, even an identical system prompt may no longer have the same prefix.

Key principle. A common prefix does not automatically imply a hit: an actual cache write, a discoverable breakpoint, a valid lifetime and model/provider requirements are needed.

CHAPTER 7 / FOUNDATIONS

## 3.2 · Explicit Cache Breakpoint

A breakpoint is not a virtual divider. It is a real API instruction: by putting cache_control on a block, the developer requests caching of the prefix ending at that block, including the block itself. It is not a cache of only the marked block.

```
{
  "model": "MODEL_ID",
  "max_tokens": 1024,
  "system": [
    {"type": "text", "text": "You are an IRIS technical assistant."},
    {"type": "text", "text": "Full contents of the manual...",
     "cache_control": {"type": "ephemeral"}}
  ],
  "messages": [
    {"role": "user", "content": "How does a Business Process work?"}
  ]
}
```

![](assets/en/chapter-07/figure-10.png)

Second request: resend the same payload, replacing only the user message, for example “How does a Business Operation work?”. If the prefix is available, the provider recognizes the match and reuses its processing. It does not return a cache_id to store; matching is automatic.

```
response = client.messages.create(
    model=MODEL_ID, max_tokens=1024,
    system=[{"type":"text", "text":DOCUMENTATION,
             "cache_control":{"type":"ephemeral"}}],
    messages=[{"role":"user", "content":question}]
)
```

The snippet uses a documentation variable: the tiny placeholder text in the JSON would not meet the minimum cacheable length. Check the threshold for the chosen model; do not add irrelevant text just to exceed it. [S1]

CHAPTER 7 / FOUNDATIONS

## 3.3 · Multiple breakpoints and Automatic Caching

If parts of the context change at different frequencies, you can mark multiple prefixes. For example, tools and system rarely change, but a document is updated more often. Keep one breakpoint on system and another at the end of the document.

![](assets/en/chapter-07/figure-11.png)

```
"system": [
  {"type":"text", "text":"STABLE_INSTRUCTIONS",
   "cache_control":{"type":"ephemeral"}},
  {"type":"text", "text":"DOCUMENT_VERSION_2",
   "cache_control":{"type":"ephemeral"}}
]
```

### Automatic Caching

A top-level cache_control enables automatic placement of the breakpoint on the last eligible block. This is useful for an append-only conversation, where prior history stays identical and new messages are appended. You need not move the breakpoint manually every turn.

```
{
  "model":"MODEL_ID", "max_tokens":1024,
  "cache_control":{"type":"ephemeral"},
  "system":"You are an IRIS assistant.",
  "messages":[{"role":"user","content":"Explain Business Processes."}]
}
```

![](assets/en/chapter-07/figure-12.png)

Technical extension · not an exam priority. For independent questions about a stable document, prefer an explicit breakpoint before the question. Documentation describes up to four breakpoints and limited backward lookup (20 positions); automatic caching uses a slot. Amazon Bedrock bedrock-runtime requires explicit breakpoints. Always check model and platform. [S1]

CHAPTER 7 / FOUNDATIONS

## 3.4 · Ephemeral and Time To Live

Ephemeral means temporary. In the documented Prompt Caching contract the type is ephemeral: there are no persistent or permanent alternatives. Duration is configured using ttl. The developer selects a supported value; the provider defines default, validity, prices and expiration.

| Configuration | TTL |
| --- | --- |
| {"type":"ephemeral"} | 5 minutes (default) |
| {"type":"ephemeral","ttl":"5m"} | 5 minutes |
| {"type":"ephemeral","ttl":"1h"} | 1 hour |

You cannot choose arbitrary durations such as 30 seconds or 25 minutes. If you do not want explicit caching, omit the field; some managed features may have their own behavior. Do not confuse TTL with a compliance guarantee about data retention or deletion.

### TTL refreshes on reuse

![](assets/en/chapter-07/figure-13.png)

| Time | Event | Expiration |
| --- | --- | --- |
| 10:00 | Write | 10:05 |
| 10:03 | Hit + refresh | 10:08 |
| 10:07 | Hit + refresh | 10:12 |
| 10:15 | Miss: a new write is needed | Expired |

Refresh does not incur a separate charge beyond the normal read cost. The lifetime starts at the beginning of the request that writes or reads the cache, not at the end of the response. A four-minute generation already consumes four minutes of a five-minute window.

If traffic arrives every 30 seconds, five minutes may suffice. If an agent calls the model every 10–15 minutes, an hour may avoid repeated writes. The choice depends on the distribution of intervals, cost and supported features. [S1, S4]

CHAPTER 7 / FOUNDATIONS

## 3.5 · System and User Prompt: where to put the time?

System/User and stable/variable are independent classifications. Role indicates the function and authority of content; stability indicates how often it changes. Caching depends on position relative to the breakpoint. If the breakpoint is at the end of a stable system prompt, the user prompt can change freely, including time and session ID.

```
"system": [
  {"type":"text", "text":"Instructions and technical manual...",
   "cache_control":{"type":"ephemeral"}}
],
"messages": [
  {"role":"user", "content":"Time: 10:00. Analyze order 123."}
]
```

Next request: “Time: 10:03. Analyze order 456.” The cached prefix is unchanged. If the time needs system-level authority because it is an application-provided fact, keep it in a separate system block after the breakpoint.

```
"system": [
  {"type":"text", "text":"Instructions and technical manual...",
   "cache_control":{"type":"ephemeral"}},
  {"type":"text", "text":"Current time: 10:03"}
]
```

### A User Prompt can also be stable

```
"messages": [{"role":"user", "content":[
  {"type":"text", "text":"Contents of the 100-page document...",
   "cache_control":{"type":"ephemeral"}},
  {"type":"text", "text":"Summarize chapter 7."}
]}]
```

If the first part of the message contains the same document and the second contains a different question, you can cache the document even though it is in messages. Keep the blocks genuinely separate. A timestamp inside the same marked string changes the entire block.

Key principle. Do not promote untrusted data to system merely for cost convenience. Content authority and caching are separate decisions.

CHAPTER 7 / FOUNDATIONS

## 3.6 · Cache Hit, Miss and static simulator

The figures below reproduce the meaningful states of the interactive simulator. Assume one breakpoint, independent requests, unchanged configuration and a still-valid cache. Green denotes a reusable prefix, red a change before or at the breakpoint, and orange an uncached variable block.

![](assets/en/chapter-07/figure-14.png)

![](assets/en/chapter-07/figure-15.png)

| Time position | BP after manual | BP after query |
| --- | --- | --- |
| Start of system | Miss | Miss |
| End of system, after manual | Possible hit | Miss |
| User prompt | Possible hit | Miss |

Avoid: Time: 10:00 | Instructions | Manual | Query. Prefer: Instructions | Manual | BP | Time: 10:00 | Query. “Possible hit” is not a guarantee: check counters, minimum lengths and TTL.

CHAPTER 7 / FOUNDATIONS

## 3.7 · Verify caching and estimate costs

Setting cache_control does not prove that a cache was used. Read the usage field, distinguishing ordinary input, cache write, cache read and output tokens. Schematic example: a 52,000-token prefix and questions of 50 and 60 tokens.

```
// Request 1: cache creation
{"usage": {
  "input_tokens": 50,
  "cache_creation_input_tokens": 52000,
  "cache_read_input_tokens": 0,
  "output_tokens": 300
}}
// Request 2: cache hit
{"usage": {
  "input_tokens": 60,
  "cache_creation_input_tokens": 0,
  "cache_read_input_tokens": 52000,
  "output_tokens": 250
}}
```

Total input is the sum of the three input counters, not just input_tokens. A partial hit can show both read and write counts. The provider may provide creation counters split by TTL. If there is no hit, check content preceding the breakpoint, block order, model/provider, minimum length and expiration.

| Operation | Example multiplier |
| --- | --- |
| Standard input | 1× |
| 5m TTL write | 1.25× |
| 1h TTL write | 2× |
| Read (example for many models) | 0.10× |

Actual read price depends on the model (some have lower multipliers). The cost model here uses 0.10× to keep examples comparable. Do not treat one model’s price as a general rule. [S1, S4]

Key principle. If the cache is short-lived and often recreated, it may cost more than standard input. Even with a cache hit, you still pay for generated output.

CHAPTER 7 / FOUNDATIONS

## 3.8 · Cost simulator and comparison with RAG

For a prefix of P tokens and N requests, with one write at 1.25× and all later reads at 0.1×, the equivalent input cost is P × [1.25 + 0.1 × (N − 1)]. Without caching it is P × N.

![](assets/en/chapter-07/figure-16.png)

| Requests | Without cache | With cache | Savings |
| --- | --- | --- | --- |
| 1 | 50,000 | 62,500 | −25% |
| 2 | 100,000 | 67,500 | 32.5% |
| 10 | 500,000 | 107,500 | 78.5% |
| 50 | 2,500,000 | 307,500 | 87.7% |

These are costs in standard-input-equivalent units, not the number of tokens occupying context. They exclude variable input, output, failed reads and additional writes.

![](assets/en/chapter-07/figure-17.png)

| Concept | Function |
| --- | --- |
| Context Window | How much context the model can handle |
| Prompt Caching | Reduces repeated prefill cost |
| RAG | Selects relevant evidence |
| Conversation History | State persisted by the backend |

Combine them: stable tools + system + few-shot examples → breakpoint → retrieved RAG chunks → question. For a small stable corpus, a cached full document is a simple baseline; for thousands of manuals, retrieval and caching can coexist.

CHAPTER 7 / FOUNDATIONS

</source-material>
