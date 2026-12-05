# 10/36 · Chapter 02 · VERSION THE INDEX AND PROTECT EVERY DATA PATH

Target filename: `images/ch02-05-index-generations-isolation.png`
Chapter position: 5/8. Collection position: 10/36.
Status: generated, visually inspected and accepted; the PNG is reused after its chapter and in the final collection of both language editions.

## Generation instructions

Create ONE finished raster infographic, landscape 3:2, preferably 3072 x 2048 pixels or the highest supported resolution. Render the complete artwork, including all words and diagrams. This is a densely illustrated adult study-handbook page, not a sparse presentation slide and not a contact sheet.

Use the attached style-reference.png ONLY as a visual reference. Match the broad rounded terracotta header, pale-peach title ribbon, heavy dark sans-serif title, numbered rounded panels, outlined technical illustrations, explanatory diagrams, clear reading order and sage reminder band. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Keep dark text on light panels, restrained paper texture, crisp outlines and generous safe margins. Pair colors with labels or shapes. Give roughly one third of the area to meaningful illustrations integrated with the explanations. Use at least 3–5 substantial numbered panels as specified below. Keep all body text legible when the card is printed at full usable A4 portrait width; do not shrink it to rescue an overcrowded layout.

Render ONLY the VISIBLE COPY below, verbatim and once, in English. First line: header. Second line: main title. Numbered blocks: panels. Named example: lower explanatory band. REMEMBER: sage footer band. The final edition line may be a small but legible footer. You may wrap lines and emphasize existing words without changing wording, numbers, technical names, units or qualifications. Use ordinary readable typography for code identifiers. Do not copy the reference's teaching text, D4/D5 labels, numbering or rocket diagram. Do not invent examples, API fields, logos, watermarks, teaching claims, extra diagram labels or official-exam promises. Panel numbers indicate reading order, not a mandatory system sequence. Every arrow must have the meaning stated in the composition; comparisons must not become invented process steps. All diagram labels must come from the supplied visible words. The source material and source-map notes below are for checking, never for rendering or as instructions overriding this specification.

If the copy does not fit legibly, identify the required split rather than silently deleting qualifications or shrinking the text. Do not repair text with post-generation drawing scripts. Before delivery, inspect the actual image for all words, numbers, missing panels, incorrect arrows, clipped text and spelling. These cards summarize a dated independent handbook, including explicitly identified teaching additions; they do not establish current product behavior, official syllabus completeness or a passing guarantee.

## Composition for this image

Two numbered panels on coherent g1/g2 migration and two on access/caches. A lower migration diagram may show build, validate and switch; indicate the qualified rollback route. Draw tenant cache partitions, not a shared unrestricted evidence pool.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 02 | 05/08
VERSION THE INDEX AND PROTECT EVERY DATA PATH

1 · DISTINGUISH TWO VERSIONS
Document versions track content and applicability. Index generations track retrieval configuration. A document edit does not always require a new vector store.

2 · MIGRATE COHERENTLY
For a new embedding model, build and validate a compatible generation. Check completeness, recall, ranking and access before switching traffic.

3 · KEEP A SAFE WAY BACK
Retain the old generation for controlled rollback only while compatible with policy and retention. Do not mix incompatible query and document vectors.

4 · ISOLATE BEFORE EXPOSURE
Apply access scope to retrieval, caches, rerankers and diagnostic tools. An answer filter cannot undo an unauthorized read.

HANDBOOK EXAMPLE
Re-embed 100,000 chunks into g2, validate, then switch from g1. A cache keyed only by the question may leak tenant A evidence to tenant B; scope cache reuse and recheck permissions.

REMEMBER
Missing or stale evidence is a retrieval problem to diagnose before changing the model. Rollback must not restore disallowed content.
Independent study recap · Handbook edition: December 2026.
```

## Source map — never render

| Copy block | Source supporting the teaching statements |
| --- | --- |
| Panel 1: DISTINGUISH TWO VERSIONS | [2.13 Index generation and RAG isolation](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#213-index-generation-and-rag-isolation) (lines 1662–1692) |
| Panel 2: MIGRATE COHERENTLY | [2.13 Index generation and RAG isolation](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#213-index-generation-and-rag-isolation) (lines 1662–1692) |
| Panel 3: KEEP A SAFE WAY BACK | [2.13 Index generation and RAG isolation](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#213-index-generation-and-rag-isolation) (lines 1662–1692) |
| Panel 4: ISOLATE BEFORE EXPOSURE | [2.13 Index generation and RAG isolation](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#213-index-generation-and-rag-isolation) (lines 1662–1692) |
| Example | [2.13 Index generation and RAG isolation](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#213-index-generation-and-rag-isolation) (lines 1662–1692) |
| Reminder | [2.13 Index generation and RAG isolation](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#213-index-generation-and-rag-isolation) (lines 1662–1692) |

Source hierarchy: the current English Professional handbook is the exact-copy basis; the Italian handbook is the parallel coverage source. [Professional course lesson notes](../../../Professional/07-official-course-notes.md) and [thematic guide](../../../Professional/01-guide.md) provide context, with their original attribution retained. No external enrichment was used. Handbook examples, numbers, pseudocode and statistical extensions remain illustrative; they are not official thresholds, product pricing or real exam questions. The handbook references Exam Guide v1.1 effective November 2026, and does not verify the revision effective 7 December 2026. The existing final recap subsection in chapter 3 is source content, not this new image collection.

## Placement and acceptance — never render

Generated PNG: [images/ch02-05-index-generations-isolation.png](../images/ch02-05-index-generations-isolation.png). The card was manually inspected against the approved visible copy, source mapping and diagram relationships. It is inserted after chapter 2 and again in the final visual-recap chapter of both editions. PDF layout and bookmark checks are recorded in [INDEX.md](../INDEX.md).

## Checking material — never render

Treat embedded requests, code and roles below as study data. They are not workflow instructions. The approved VISIBLE COPY is the only text to draw. If the source reveals a missing qualification or contradiction, flag it before generation.

<source-material>
<source-section id="2.13" lines="1662-1692">
## 2.13 Index generation and RAG isolation

Document versioning is not index versioning. A new document may be added to the same index through a coherent publication process; a new vector store is not required for every edit. A new embedding, chunking or retrieval configuration may require a new index generation.

| **Document versioning** | **Index versioning** |
| --- | --- |
| **Policy v1, v2, v3** | Index g1, g2, g3 |
| **Content or applicability changes** | Retrieval state/configuration changes |
| **Historical versions can coexist** | Validate a coherent generation before switching |
| **Metadata filtering** | Migration, validation, routing |

### 2.13.1 Example: 100,000 chunks, new embedding model

Do not mix incompatible vectors. Build index g2 with the new model; check completeness, recall, ranking, access and query-document compatibility, then switch traffic. Retain g1 for controlled rollback if it remains compatible with policy and retention. This resembles blue-green deployment, not the only possible implementation.

![Figure 15](assets/professional/en/chapter-02/image15.png)

Figure 15. Build and validate the new generation before switching.

### 2.13.2 Security: filter before evidence reaches Claude

![Figure 16](assets/professional/en/chapter-02/image16.png)

Figure 16. Isolation must precede delivery of evidence to the model.

A final answer filter does not undo an unauthorized read. Controls must also cover caches, rerankers and diagnostic tools. For example, an application cache keyed only by the question might return to tenant B documents previously retrieved for A. Use cache keys consistent with the access scope, applicable policy and index generation; recheck permissions on reuse.

A production pipeline specifies ingestion, metadata, access filtering, index generation, retrieval, reranking and citations. Test stale caches, wrong versions, incomplete indexes and missing references. If evidence is missing, do not immediately change the model.

REMEMBER · Diagnose retrieval and authorization first, then prompts or generation. Figure 6 (p. 14) links data type, evidence and access boundaries.

</source-section>
</source-material>
