# 02/40 · Chapter 01 · PROMPT CACHING REUSES PREFIX COMPUTATION

Target image filename: images/ch01-02-prompt-caching-reuses-prefix-computation.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four numbered panels above a wide two-request diagram. Draw document stacks, chip, clock and changing question cards. Shade stable prefix sage and variable suffix dusty blue.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 01 RECAP | 02/07
PROMPT CACHING REUSES PREFIX COMPUTATION

1 · PREFILL AND DECODE
Prefill processes input and builds intermediate representations. Decode generates new tokens. Prompt Caching reuses compatible prefix computation; it does not reuse a completed answer.
2 · KEEP THE PREFIX STABLE
Logical order: tools → system → messages. A breakpoint covers its block and preceding content. Put changing timestamps and questions after stable instructions and documentation.
3 · SEND THE CONTENT AGAIN
The backend still sends the cached content. No cache_id replaces the document. Cached tokens still occupy the Context Window.
4 · INSPECT USAGE
Check input_tokens, cache_creation_input_tokens, cache_read_input_tokens and output_tokens. Setting cache_control alone does not demonstrate a hit.
HANDBOOK EXAMPLE
Reuse the same 20,000-token HL7 manual for questions about OBR.21, ORC.2 and MDM^T02. The first request writes; later compatible requests may read.
DIAGRAM LABELS
Stable manual | Question 1 | Question 2 | Cache write | Cache read
REMEMBER
Caching changes processing and billing, not the evidence supplied to the model.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 310–424.
Place this image in the Chapter 1 recap group, in position 2/7, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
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

</source-material>
