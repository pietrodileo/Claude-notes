# Claude Certified Architect — study guide

[← Repository index](../README.md) · [Decision matrix](DECISIONS.md) · [Sources and transcripts](SOURCES.md)

One English study guide for experienced software and AI engineers: Foundations supplies the mechanisms; Professional adds architectural choices, operational constraints, and system-design reasoning. Use the topic map to read both layers in context instead of repeating whole courses. The original source lessons and transcripts are archived alongside the guide.

Browse or download [all 29 illustrated study cards](study-diagrams/full-course/GALLERY.md), or open the [card index and coverage map](study-diagrams/full-course/INDEX.md).

Download the updated Foundations handbooks with the Architect learning-path and Professional-course supplement: [English PDF](output/pdf/Architect-Foundations-Study-Handbook-updated.pdf) and [Italian PDF](output/pdf/Architect-Foundations-Study-Handbook-IT-aggiornato.pdf).

The handbooks have editable Markdown sources in [English](handbooks/Architect-Foundations-Study-Handbook-EN.md) and [Italian](handbooks/Architect-Foundations-Study-Handbook-IT.md). Chapters 1–3 contain the complete replacement explanations in their respective languages, including examples, tables, and figures. The Italian [PDF build script](handbooks/build_handbook_it.py) is also available.

For the **6 December 2026 Professional exam**, use **Exam Guide v1.1 effective November 2026**. The revision effective 7 December is excluded. Foundations preparation courses are prerequisites, not evidence of Professional exam weights; see the [verified blueprint and priority list](Professional/03-revision-priorities.md).

## Start here

Follow the [recommended study path](STUDY-PATH.md); it is the single step-by-step order for the material. In brief: confirm scope and priorities → check Foundations gaps → read Professional sections 1–16 → consolidate with the decision matrix → practise scenarios and repair misses.

For the separate Anthropic Partner Network [Claude Architect learning path](LEARNING-PATH-CATALOG.md), see its course map and extraction gaps. Several courses overlap with this exam material, while others are distinct prerequisites or optional courses.

Use the topic map below as a cross-reference between prerequisite mechanics and Professional decisions, not as a second reading order.

## Topic map

Each row names one study topic. The Foundations link is the prerequisite explanation; the Professional link identifies what to add, qualify, or apply. This table is navigation, not a second summary of the chapters.

| Topic | Foundations mechanism | Professional extension |
| --- | --- | --- |
| Requirements, decomposition, and autonomy | [Workflows and agents](Foundations/Study%20guide/05-workflows-agents.md) | [Value and constraints](Professional/01-guide.md#1-requirements-and-business-value-before-patterns), [workflow versus agent](Professional/01-guide.md#2-augmented-llms-workflows-and-agents), [multi-agent split criteria](Professional/01-guide.md#3-when-to-split-work-across-agents) |
| State and context | [Messages, history, and budgets](Foundations/Study%20guide/01-api-context-output.md) | [Context selection and progressive disclosure](Professional/01-guide.md#5-context-engineering-and-progressive-disclosure) |
| Models, prompts, and output contracts | [Prompting](Foundations/Study%20guide/02-prompt-evaluation.md), [structured data](Foundations/Study%20guide/01-api-context-output.md#structured-data-three-separate-levels), [model and thinking choices](Foundations/Study%20guide/07-performance-cloud.md) | [Model selection and supported schema constraints](Professional/01-guide.md#4-model-selection-prompting-and-output-format) |
| Caching and processing economics | [Prefix caching](Foundations/Study%20guide/07-performance-cloud.md#prompt-caching-reuse-the-prefix) | [Cache conditions](Professional/01-guide.md#6-prompt-caching), [routing, batching, and latency](Professional/01-guide.md#12-optimisation-and-experimental-comparison) |
| Tool execution and integrations | [Tool-loop contract](Foundations/Study%20guide/03-tool-use.md), [MCP primitives](Foundations/Study%20guide/06-mcp.md) | [API, MCP, and agent delegation](Professional/01-guide.md#7-apis-mcp-and-delegation-to-other-agents), [identity and authorisation](Professional/01-guide.md#8-least-privilege-identity-and-authorised-actions) |
| Retrieval and data shape | [Chunking, hybrid search, fusion, and reranking](Foundations/Study%20guide/04-rag-search.md) | [Full context, RAG, structured queries, and index lifecycle](Professional/01-guide.md#9-rag-structured-data-and-full-context) |
| Quality and experimentation | [Evaluation loop and graders](Foundations/Study%20guide/02-prompt-evaluation.md) | [Release gates](Professional/01-guide.md#10-evals-as-release-criteria), [controlled comparison](Professional/01-guide.md#12-optimisation-and-experimental-comparison) |
| Observability and incidents | [Retrieval diagnosis](Foundations/Study%20guide/04-rag-search.md#diagnose-before-optimizing), [run verification](Foundations/Study%20guide/08-claude-code.md#verify-an-unattended-run) | [Stage-level signals, quality monitoring, and regression diagnosis](Professional/01-guide.md#11-observability-and-diagnosis) |
| Safety and review | [Tool authority and errors](Foundations/Study%20guide/03-tool-use.md#useful-errors-and-authority), [enforcement](Foundations/Study%20guide/08-claude-code.md) | [Injection, least privilege, approval, and human review](Professional/01-guide.md#13-safety-prompt-injection-and-human-review) |
| Deployment and compliance | [Provider differences](Foundations/Study%20guide/07-performance-cloud.md#direct-api-vertex-ai-and-bedrock) | [Data flows, feature eligibility, ZDR, and agreements](Professional/01-guide.md#14-compliance-and-data-boundaries) |
| Stakeholders and lifecycle | Use the technical evidence from the preceding topics | [SLIs, SLOs, SLAs, decisions, escalation, and handoff](Professional/01-guide.md#15-slas-decisions-and-handoff) |
| Claude Code for teams | [Instructions, skills, hooks, permissions, and worktrees](Foundations/Study%20guide/08-claude-code.md) | [Shared configuration and managed controls](Professional/01-guide.md#16-claude-code-for-teams) |

## Complete chapter indexes

- [Step-by-step study path](STUDY-PATH.md) — the recommended learning and practice order.
- [Illustrated study-card gallery](study-diagrams/full-course/GALLERY.md) — preview and download all 29 generated cards; [card index and blueprint coverage](study-diagrams/full-course/INDEX.md), visual specification, and source maps.
- [Foundations: eight chapters, coverage, and 16 scenarios](Foundations/Study%20guide/README.md)
- [Professional: 16 concepts, priorities, 16 scenarios, and official Skilljar lesson notes](Professional/README.md)
- [One decision matrix across both layers](DECISIONS.md)
- [Source register, transcript locations, and known gaps](SOURCES.md)
- [Official Claude Architect path: course map and extraction gaps](LEARNING-PATH-CATALOG.md)
- [Official Claude Architect path: paraphrased lesson notes](LEARNING-PATH-COURSE-NOTES.md)

## Reading conventions

Foundations uses **Engineering application** for added design guidance. Professional uses **Clarification** for corrections and qualifications and **Additional explanation** for added reasoning. Original examples are instructional. These labels preserve the provenance of the imported guides.

For current product behaviour, follow the version-qualified official references linked in the Professional guide; historical source recipes remain visible in Foundations with their limitations. In particular, prefill and forced-tool extraction are not a complete comparison with supported structured outputs; instructions, hooks, and settings do not guarantee arbitrary semantic properties. This is a distinction between the evidence behind the layers, not a blanket claim that every Professional statement is more current.

## Pending playlist

The separate [YouTube playlist](https://www.youtube.com/playlist?list=PLPsBalbS2-zs) has **not** been transcribed or integrated. The Professional guide now uses two supplied transcript files; the second video’s title, author, date, and timestamps remain unverified. Playlist discovery, metadata verification, and transcription remain future work; no missing video content has been reconstructed.
