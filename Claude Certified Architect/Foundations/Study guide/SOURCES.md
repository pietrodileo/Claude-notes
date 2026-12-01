# Sources, coverage, and limitations

[← Guide](README.md)

## Source material

Prepared on **1 December 2026** using revision `797c563abed5509adf34546b43c5ab8dbc482df2` of `pietrodileo/Claude-notes`. Technical course extractions report acquisition on 29 November 2026; shared courses retain their earlier dates.

The analysis uses archived indexes, textual summaries, official notes, and relevant transcripts. This is a thematic synthesis, not a complete translation or rewrite of every exercise. Curriculum mapping does not certify audio review or visual coverage of the videos.

The [curriculum register](COVERAGE.csv) maps all **285 technical curriculum entries** to a chapter or a justified exclusion for introductions, surveys, quizzes, and wrap-ups. It maps sources, not 285 distinct concepts. The `mapping` field distinguishes consolidated topics, condensed setup, exercises, and unavailable assessments.

| Material | Treatment |
| --- | --- |
| [Building with the Claude API](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/README.md) | Common foundation for API, prompts, evaluation, tools, retrieval, features, and workflows. |
| [Claude on Google Cloud](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/README.md) | Shared topics consolidated; retains Vertex setup, batch tool, tool-based extraction, reranking, and contextual retrieval. |
| [Claude with Amazon Bedrock](../Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/README.md) | Shared topics consolidated; highlights Converse, regions/inference profiles, computer use, and agent observation. |
| [Introduction to MCP](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/README.md) | Main MCP chapter source; repeated cloud-course versions consolidated. |
| [Claude Code in Action](../Corso%20preparatorio/Claude%20Code%20in%20Action/README.md) | Nine textual lessons synthesized into context, procedures, permissions, hooks, and automation. |
| [AI Fluency](../AI%20Fluency%20-%20Framework%20%26%20Foundations/README.md) | 4D and feedback refresher in chapter 2; general fundamentals remain prerequisites. |
| [Claude 101](../Claude%20101/README.md) | Orientation and terminology; interface tutorials and product overviews are not repeated. |
| [Supplementary API notes](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/APPUNTI-AGGIUNTIVI.md) | Supporting material, separate from the observed curriculum. |

Each chapter links the lessons supporting its concepts. Source pages preserve original links, SRT files, and available timestamps. No timestamp is invented for a reformulated passage combining several sources.

## Inherited gaps

See [EXTRACTION.md](../Corso%20preparatorio/EXTRACTION.md) for details and [video-audit.json](../Corso%20preparatorio/video-audit.json) for original coverage. Of 244 listed technical videos, 241 have integrated captions. Missing transcripts:

- Google Cloud, *Exercise on prompting*: textual summary available.
- Bedrock, *Handling tool use responses*: textual summary available.
- Bedrock, *Introducing Retrieval Augmented Generation*: textual summary available.

Shared topics can also be explained using other course versions, but that does not reconstruct missing speech. Captions may contain errors and do not describe everything on screen. Attachments marked as unavailable in the extraction do not become available through this synthesis.

Curriculum quiz entries are assessment access pages: questions after Start, answers, and feedback were not extracted. The [guide scenarios](SCENARIOS.md) are new instructional exercises. Claude 101 video gaps remain documented in its [video index](../Claude%20101/video/README.md).

## Editorial corrections to remember

| Source wording or example | Treatment in this guide |
| --- | --- |
| Temperature 0 as total determinism. | Reduces variability; does not guarantee absolute determinism or correctness. |
| `content[0].text` / fixed block indexes. | Tutorial shortcut; generally inspect types and preserve blocks. |
| Tool choice as a complete reliability guarantee. | Separates tool selection, schema compliance, and semantic truth. |
| Batch tool described as simultaneous execution. | Demonstrated code is synchronous: grouping and concurrency differ. |
| `arguments` declared as an object, then passed to `json.loads`. | Type inconsistency identified, not copied as working code. |
| One-hour cache TTL and 1024-token minimum as general rules. | Course values requiring model/provider verification. |
| Notebook wrappers mistaken for public API parameters. | Thinking/fine-grained parameters identified as example-specific. |
| No reasoning as a family-wide Haiku attribute. | Capabilities depend on version rather than a universal absence. |
| Universal embedding ranges and normalization. | Model-dependent; preserves the concepts of embedding spaces and similarity. |
| Code/UI work always having low error costs. | Risk depends on access, privileges, and environment. |
| Hooks or tests as total guarantees. | Controls cover only the properties and execution paths they actually check. |

These distinctions prevent memorizing simplifications as invariants. **The complete current product documentation has not been independently verified**: check prices, quotas, versions, MCP transports, plan availability, and CLI flags before implementing a production system.

“Engineering application” sections add reasoning such as idempotency, separate verification datasets, access controls, and budgets. They are not source quotations and do not imply the exam requires that particular formulation.

## Exam scope and Professional integration

The repository contains prep courses. This guide does not introduce an independently verified official exam blueprint or assign exam percentages. Priorities are editorial and tailored to an experienced reader.

This Foundations synthesis retains its own source coverage. The [Professional layer](../../Professional/README.md) now adds one processed full-course transcript; the [shared source register](../../SOURCES.md) distinguishes that completed work from the pending playlist. Use the [topic map](../../README.md#topic-map) for prerequisites and extensions. The Foundations material does not acquire Professional blueprint coverage merely through consolidation.

## Attribution

Course sources belong to their respective rights holders; reformulation does not assign them a new license. The adapted AI Fluency refresher in chapter 2 credits Rick Dakan, Joseph Feller, and Anthropic, copyright 2025, and is subject to [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), matching the cited original material. New examples and scenarios are explicitly instructional.
