# 18/40 · Chapter 04 · RAG, AGENTIC SEARCH AND EVIDENCE METRICS

Target image filename: images/ch04-03-rag-agentic-search-and-evidence-metrics.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Three upper panels compare fixed RAG, agentic iteration and failure diagnosis. Lower illustrated relevance grid and formula table use the exact chapter example.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 04 RECAP | 03/04
RAG, AGENTIC SEARCH AND EVIDENCE METRICS

1 · CONTEXTUALIZATION VS RERANKING
Contextual Retrieval enriches chunks before indexing. Reranking evaluates retrieved candidates against the current query. Neither replaces access control or source quality.
2 · RAG VS AGENTIC SEARCH
A fixed RAG pipeline retrieves and answers. Agentic Search can choose searches, inspect observations and revise the investigation. Bound iterations, costs and permissions.
3 · DIAGNOSE BY STAGE
Evidence absent from candidates → Retrieval.
Evidence present but excluded → Ranking or selection.
Evidence supplied but misused → Generation or validation.
METRIC EXAMPLE
Relevant chunks: A, B, C, D.
Retrieved: A, X, B, Y, C.
Precision@5 = 3/5 = 60%.
Recall@5 = 3/4 = 75%.
MRR measures how early the first relevant result appears, averaged across queries.
Faithfulness checks whether claims follow supplied context; outdated context can still produce a faithful but incorrect answer.
REMEMBER
Precision, Recall and Accuracy measure different properties. Evaluate final answers separately from retrieval decisions.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 3457–3570.
Place this image in the Chapter 4 recap group, in position 3/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 10. Contextual Retrieval vs Reranking

| Aspect | Contextual Retrieval | Reranking |
| --- | --- | --- |
| When | Ingestion time | Query time |
| Input | Document + chunk | Query + candidates |
| Operation | Enrich chunks | Reorder candidates |
| Problem | Loss of context | Poor ranking relevance |
| Cost | During indexing | Each search that uses it |
| Changes index | Yes | Not required |
| Can improve retrieval of previously missing chunks? | Yes, after reindexing | No, if absent from its candidates |

Figure 02 shows the timing distinction: Contextual Retrieval precedes indexing; Reranking follows search. Both can coexist. Retrieval finds candidates; Fusion combines rankings; Deduplication removes repeated occurrences; Reranking improves ordering; Context Selection chooses evidence; Generation answers.

## 11. RAG and Agentic Search

Traditional RAG can be a fixed workflow: the backend executes retrieval, reranking and generation in a predetermined order. With Agentic Search, the model decides which queries and tools to use, observes results and may search again. The distinction is who controls the path, not how many calls occur.

![](assets/en/chapter-04/rId71.png)

Traditional workflow and agentic search

Building on the Tool Use material in Chapter 3, we could declare:

```
{
  "name": "search_documents",
  "description": "Search authorized technical documentation using Hybrid Search.",
  "input_schema": {
    "type": "object",
    "properties": {"query": {"type": "string"}},
    "required": ["query"]
  }
}
```

Example conversation (illustrative trace; sources and outcomes are simulated):

| Message | Content |
| --- | --- |
| User | How is OBR.21 handled when it is absent from ORM^O01 but arrives in MDM^T02? |
| Assistant · tool_use 1 | search_documents("Fenix OBR.21 missing ORM^O01") |
| Tool result 1 | Absence of OBR.21 in the initial message must not block the flow. |
| Assistant · tool_use 2 | search_documents("Fenix MDM^T02 OBR.21 acquisition") |
| Tool result 2 | The Accession Number can be acquired from a later MDM^T02. If unavailable, the viewer uses the legacy ORC.2 reference. |
| Assistant · final | The flow continues even if OBR.21 is absent from the initial message. It can be acquired later via MDM^T02. If it is never received, use the ORC.2 fallback. |

The first result was insufficient; Claude decided to search again. To make the API contract explicit, here are the blocks for the first call/result pair (other response fields omitted):

```
[
  {"role":"assistant","content":[{
    "type":"tool_use","id":"toolu_example1",
    "name":"search_documents",
    "input":{"query":"Fenix OBR.21 missing ORM^O01"}
  }]},
  {"role":"user","content":[{
    "type":"tool_result","tool_use_id":"toolu_example1",
    "content":"Absence of OBR.21 must not block the flow."
  }]}
]
```

The application authorizes and executes the tool, preserves the message structure and links each result to the call ID. The tool can internally implement Hybrid Search, RRF and Reranking. RAG and Agentic Search are not incompatible alternatives: a RAG pipeline can be one of an agent’s capabilities. Extra iterations increase flexibility, but also latency, cost and variability; set budgets and stopping conditions.

## 12. Evaluation and diagnosis

Suppose final answer accuracy is 70% on a dataset. The number alone cannot locate the bottleneck. Record expected evidence, retrieved candidates, order, final context, answer and citations; evaluate retrieval and generation separately.

![](assets/en/chapter-04/rId75.png)

Decision tree for diagnosing RAG errors

If evidence is absent from candidates, inspect the query, indexes, filters, tokenization and chunking. If present but missing from the prompt, inspect ranking, top-k and selection. If context is incomplete, retrieve exceptions, adjacent passages and correct versions. If it is complete and the answer is wrong, investigate the prompt, model, reasoning, aggregation or validator. Allow an “insufficient information” outcome rather than encouraging guesses. A citation does not guarantee that the claim is supported.

### 12.1 Precision@K, Recall@K, MRR and Faithfulness

Further study — formal metrics. Separate diagnosis is central to the handbook; these formulas and additional metrics are not presented as verified exam requirements.

For one query, we know the four relevant chunks are A, B, C and D. Retrieval returns [A, X, B, Y, C]. Three of five are relevant, but D is missing.

![](assets/en/chapter-04/rId78.png)

Precision@5 and Recall@5 on five results

- Precision@5 = 3/5 = 60%: how many retrieved results are relevant.

- Recall@5 = 3/4 = 75%: how many existing relevant results were retrieved.

- MRR (Mean Reciprocal Rank) = average over queries of the reciprocal of the first relevant result’s rank (0 if absent). Measures how early at least one piece of good evidence appears, not whether all evidence is present.

- Faithfulness: evaluates whether generated claims are supported by the supplied context. An output may faithfully represent an outdated document and still be factually wrong.

### 12.2 Precision, Recall and Accuracy are not synonyms

Consider 20 chunks: 8 relevant and 12 irrelevant. We retrieve 6 chunks, of which 5 are relevant and 1 is irrelevant. Treat selection as binary classification (retrieved/not retrieved), with known relevance. We obtain:

|  | Relevant | Irrelevant |
| --- | --- | --- |
| Retrieved | TP = 5 | FP = 1 |
| Not retrieved | FN = 3 | TN = 11 |

![](assets/en/chapter-04/rId82.png)

Visual confusion matrix with 20 chunks and metrics

Precision = TP / (TP + FP) = 5/6 = 83.3%. Of everything I retrieved, how much is right? Penalizes false positives.

Recall (sensitivity) = TP / (TP + FN) = 5/8 = 62.5%. Of everything I should have retrieved, how much did I retrieve? Penalizes false negatives. It is not Accuracy.

Accuracy = (TP + TN) / (TP + TN + FP + FN) = 16/20 = 80%. Across all items, how many inclusion or exclusion decisions are correct? It also accounts for true negatives. Do not confuse it with final answer accuracy, measured on a separate dataset of questions and correctness criteria.

Why can Accuracy mislead in retrieval? Among 1,000 documents, only 10 are relevant. A system that retrieves nothing has TP=0, FP=0, FN=10, TN=990: Recall=0%, Accuracy=99%, Precision undefined (0/0, sometimes reported as zero by convention). It is useless despite high Accuracy. True negatives dominate the metric. Precision and Recall are more informative.

</source-material>
