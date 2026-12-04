# 03/40 · Chapter 01 · CACHE LIFETIME, COST AND CONTEXT STRATEGY

Target image filename: images/ch01-03-cache-lifetime-cost-and-context-strategy.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four compact comparison panels and a central timeline with write, hit, refresh and expiry. Add four illustrated technique tiles across the bottom.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 01 RECAP | 03/07
CACHE LIFETIME, COST AND CONTEXT STRATEGY

1 · SELECT BREAKPOINTS
Explicit breakpoints suit stable documents. Automatic caching can follow growing history. Multiple breakpoints support components with different change rates, subject to compatibility.
2 · LIFETIME AND MISSES
A cache read refreshes TTL. A changed prefix, expiry, minimum-size rule or concurrent first request can cause a miss. Check ordering, tools, images and configuration.
3 · MEASURE REAL ECONOMICS
Writes can cost more than standard input; reads can cost less. Savings depend on reuse, hit rate, TTL and actual pricing. A single request can cost more.
4 · SOURCE-EDITION LIMITS
The chapter describes 5-minute and 1-hour TTLs, up to four breakpoints and a 20-block lookback. Verify platform and version before implementation.
CHOOSE THE MECHANISM
Summary: reduce history.
RAG: select evidence.
Prompt Caching: reuse prefix computation.
Files API: reuse uploaded bytes through file IDs.
REMEMBER
Combine these mechanisms when appropriate. File reuse alone does not reduce context tokens or establish a cache hit.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 425–556.
Place this image in the Chapter 1 recap group, in position 3/7, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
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

</source-material>
