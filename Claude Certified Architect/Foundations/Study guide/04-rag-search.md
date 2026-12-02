# 4. RAG, hybrid search, and context quality

[← Architect guide](../../README.md) · [Decision matrix](../../DECISIONS.md) · [Sources](../../SOURCES.md)

[← Guide](README.md) · [Next: workflows and agents →](05-workflows-agents.md)


**Illustrated study cards:**

![Foundations study card 05: Build a retrieval pipeline](../../study-diagrams/full-course/images/05-foundations-rag-pipeline-and-chunking.png)

![Foundations study card 06: Retrieve and rank the right evidence](../../study-diagrams/full-course/images/06-foundations-hybrid-retrieval-and-diagnosis.png)

## The first choice: full documents or retrieval?

If a few documents fit in context at an acceptable cost, passing them in full is a simple baseline: it introduces no selection errors. RAG becomes useful for large collections, documents exceeding the context window, or reducing per-request context. It adds ingestion, indexing, and another failure mode: the answer may fail because the required evidence was never retrieved.

The criterion is **which system meets the quality requirement at sustainable complexity, latency, and cost**. Diagnose retrieval and generation separately.

## Offline and online pipelines

```mermaid
flowchart LR
    D[Documents] --> C[Parsing and chunking]
    C --> V[Embeddings and vector index]
    C --> B[BM25 index]
    Q[Query] --> E[Query embedding]
    E --> V
    Q --> B
    V --> F[Rank fusion]
    B --> F
    F --> R[Optional reranking]
    R --> P[Selected context + question]
    P --> A[Answer and references]
```

Ingestion prepares chunks and indexes; query-time processing retrieves candidates and builds the prompt. Store original text or a retrievable reference alongside the vector: numbers alone are not the source the generator needs.

Query and document embeddings must use compatible spaces; some embedding models explicitly distinguish `query` and `document` inputs. The embedding provider is separate from the generative model: the courses use VoyageAI, not an implicit Claude operation.

**Engineering application.** Preserve chunk IDs, source documents, positions, versions, and permissions. Enforce access before exposing content to the user or model. A document's presence in an index does not establish the user's right to read it. Updates and deletion must keep text and indexes consistent.

## Chunking: useful context is the real unit

| Strategy | Advantage | Cost / risk |
| --- | --- | --- |
| Fixed size | Simple, controls volume, works across many inputs. | Can split sentences, tables, or sections. |
| Sentences with overlap | Preserves sentences and some neighboring context. | Imperfect segmentation and duplication. |
| Structure-based | Follows meaningful sections, headings, and paragraphs. | Requires reliable parsing and manageable section sizes. |
| Semantic | Tries to identify topic changes. | More computation and complexity; evaluate on the actual corpus. |

Very small chunks lose references and conditions; large chunks mix topics and consume context. Overlap mitigates boundaries but increases tokens, storage, and duplicates. Tutorial chunk sizes are not universally optimal settings.

## Semantics, lexical search, and fusion

Vector search finds semantic similarity and can connect paraphrases. It is less dependable when a query hinges on an exact identifier such as `INC-2023-Q4-011`. BM25 uses lexical matches, term rarity, frequency, and document-length normalization: it can recover the identifier even when its meaning is poorly represented in the embedding.

Cosine similarity measures the angle between vectors: for nonzero vectors, it is the dot product divided by their norms. Higher values indicate greater similarity; cosine distance `1 - similarity` instead gives smaller values for closer matches. High similarity is not a probability that the answer is correct. Embedding normalization and value ranges depend on the model: do not memorize the course's illustrative range as a universal property.

Hybrid search queries both indexes and merges results. Do not directly add cosine similarity and BM25 scores: their scales differ.

**Reciprocal Rank Fusion** uses rank positions:

```text
RRF(d) = sum over indexes containing d of 1 / (k_rrf + rank(d))
```

Ranks start at 1. `k_rrf` dampens the advantage of leading positions; it is not the number of results to return. The courses cite 60 as a common setting and use 1 to simplify the example arithmetic. Fusion and deduplication require consistent chunk identity across indexes.

## Reranking and contextual retrieval solve different problems

**Reranking:** after retrieval, assess the relationship between the question and candidates and reorder them. In the example, “What did the ENG team do about the incident?” should prioritize engineering's contribution rather than merely the cybersecurity section. The course uses Claude as the reranker and returns ordered IDs instead of regenerating chunk text.

Cost: another call, latency, and candidate input tokens. Limitation: it cannot recover a document absent from the candidates. Returning IDs reduces output, not the input cost of candidate content. Validate that returned IDs exist and are not duplicated.

**Contextual retrieval:** before indexing, generate a brief explanation situating each chunk within its source document, then prepend or append that context for both vector and BM25 indexing. It addresses chunks that lose their subject, date, or connection to a section when isolated.

Cost: per-chunk ingestion work and potentially inaccurate generated context. If the full document does not fit, the course proposes introductory and neighboring chunks as partial context. That is an approximation, not equivalent to reading everything. Keep original text distinguishable from generated enrichment.

## Diagnose before optimizing

| Symptom | First check | Candidate intervention |
| --- | --- | --- |
| Exact identifiers absent from results | Tokenization, lexical index, filters. | BM25 / hybrid search. |
| Correct candidate present but ranked too low | Ranking against query intent. | Reranking. |
| Chunk incomprehensible without its document | Headings, references, boundaries. | Different chunking or contextual retrieval. |
| Correct context, incorrect answer | Prompt, reasoning, aggregation, fidelity. | Improve generation and its evaluations. |
| Excessive repetitive fragments | Overlap, duplicates, candidate count. | Deduplication and context selection. |

**Engineering application.** Measure evidence presence in candidates, ranking quality, and final correctness separately. If evidence is missing, allow an “insufficient information” answer rather than rewarding guesses. Citations support verification but do not establish that sources support every conclusion.

## RAG and agentic search

RAG supplies retrieved context to generation. An agent may dynamically choose queries, tools, and search steps based on results. A RAG pipeline can therefore be an agent's tool; the concepts are compatible. Additional iterations may find better evidence at less predictable cost and latency.

## Checkpoint

Hybrid search finds the correct clause at rank 12, but only the first three chunks enter the prompt. Is contextual retrieval the first intervention? Not necessarily: first evaluate ranking, candidate counts, and reranking. If the clause never appears among candidates, reranking alone cannot solve the problem.

## Sources

- [Introducing Retrieval Augmented Generation](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/044-introducing-retrieval-augmented-generation.md)
- [Text chunking strategies](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/045-text-chunking-strategies.md)
- [Text embeddings](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/046-text-embeddings.md)
- [BM25 lexical search](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/049-bm25-lexical-search.md)
- [A Multi-Index RAG pipeline](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/050-a-multi-index-rag-pipeline.md)
- [Reranking results](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/053-reranking-results.md)
- [Contextual retrieval](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/054-contextual-retrieval.md)

Source pages include captions and time references where available.

## Professional extension

[RAG structured data and full context](../../Professional/01-guide.md#9-rag-structured-data-and-full-context) · [Observability and diagnosis](../../Professional/01-guide.md#11-observability-and-diagnosis). Read these sections for the additional architectural conditions and version clarifications; the prerequisite mechanics above are not repeated there.
