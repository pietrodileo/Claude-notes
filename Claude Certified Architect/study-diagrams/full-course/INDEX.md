# Claude Certified Architect — illustrated study cards

**Prompt plan: 29 cards across Foundations and Professional. Images not generated yet.** The deck uses the Associate Foundations illustrated-card style and consolidates the current unified Architect study guide by concept.

- [Visual specification](STYLE-GUIDE.md)
- [Generation prompts and source maps](generation-prompts.md)
- [Unified Architect guide](../../README.md)
- [Official domain map and priorities](../../Professional/03-revision-priorities.md)
- [Transcript coverage and source gaps](../../SOURCES.md)

## Scope and order

The deck has one system map, twelve concise Foundations prerequisite cards, and sixteen deeper Professional decision cards. Foundations cards explain the mechanism; related Professional cards add system-level selection criteria, controls, trade-offs, and operational failure modes. A small amount of terminology repeats so each image can be studied on its own; explanations are not duplicated wholesale.

| Page | Layer | Study card | Primary coverage | Status |
| --- | --- | --- | --- | --- |
| 01/29 | Map | Architecture decisions through a system lifecycle | D1–D7 | Prompt ready; image pending |
| 02/29 | Foundations | API state, message blocks, and budgets | API, context, output | Prompt ready; image pending |
| 03/29 | Foundations | Specify prompts and evaluate behavior | Prompting, datasets, graders | Prompt ready; image pending |
| 04/29 | Foundations | Execute the complete tool loop | Tool schemas, dispatch, results, errors | Prompt ready; image pending |
| 05/29 | Foundations | Build a retrieval pipeline | Full context, ingestion, chunking, indexes | Prompt ready; image pending |
| 06/29 | Foundations | Retrieve and rank the right evidence | Semantic + lexical search, RRF, reranking | Prompt ready; image pending |
| 07/29 | Foundations | Choose a workflow or agent pattern | Chaining, parallelization, routing, agent loop | Prompt ready; image pending |
| 08/29 | Foundations | Understand MCP components and primitives | Host, client, server, tools, resources, prompts | Prompt ready; image pending |
| 09/29 | Foundations | Choose models and extended thinking | Capability, quality, latency, cost | Prompt ready; image pending |
| 10/29 | Foundations | Reuse stable prompt prefixes | Prompt caching mechanism and limits | Prompt ready; image pending |
| 11/29 | Foundations | Handle multimodal files and code execution | Images, PDFs, citations, Files API, sandbox | Prompt ready; image pending |
| 12/29 | Foundations | Adapt to cloud provider boundaries | Anthropic API, Vertex AI, Bedrock | Prompt ready; image pending |
| 13/29 | Foundations | Separate Claude Code guidance and enforcement | `CLAUDE.md`, Skills, hooks, permissions, automation | Prompt ready; image pending |
| 14/29 | Professional | Define value and hard constraints first | Guide §1 · D1 | Prompt ready; image pending |
| 15/29 | Professional | Bound workflow and agent autonomy | Guide §2 · D1 | Prompt ready; image pending |
| 16/29 | Professional | Split multi-agent work only when it pays | Guide §3 · D1 | Prompt ready; image pending |
| 17/29 | Professional | Select models and enforce output contracts | Guide §4 · D2, D4 | Prompt ready; image pending |
| 18/29 | Professional | Engineer context and disclose resources progressively | Guide §5 · D2, D3 | Prompt ready; image pending |
| 19/29 | Professional | Make prompt caching economical | Guide §6 · D2, D4 | Prompt ready; image pending |
| 20/29 | Professional | Choose API, MCP, or A2A task delegation | Guide §7 · D3 | Prompt ready; image pending |
| 21/29 | Professional | Enforce identity and least privilege | Guide §8 · D3, D5 | Prompt ready; image pending |
| 22/29 | Professional | Design retrieval around data and evidence | Guide §9 · D3 | Prompt ready; image pending |
| 23/29 | Professional | Turn evaluations into release gates | Guide §10 · D4, D5 | Prompt ready; image pending |
| 24/29 | Professional | Trace quality and diagnose failures | Guide §11 · D3, D4 | Prompt ready; image pending |
| 25/29 | Professional | Prove optimization before rollout | Guide §12 · D4 | Prompt ready; image pending |
| 26/29 | Professional | Contain injection and review high-impact actions | Guide §13 · D5 | Prompt ready; image pending |
| 27/29 | Professional | Trace data boundaries and compliance scope | Guide §14 · D5 | Prompt ready; image pending |
| 28/29 | Professional | Communicate SLAs, risks, and handoff evidence | Guide §15 · D6 | Prompt ready; image pending |
| 29/29 | Professional | Configure Claude Code for teams | Guide §16 · D7, D5 | Prompt ready; image pending |

## Coverage against the official Professional blueprint

The official reference is **Exam Guide v1.1, effective November 2026**. Its verified domain weights are shown here only to identify coverage: D1 Solution Design & Architecture 17%; D2 Claude Models, Prompting & Context Engineering 13%; D3 Integration 19%; D4 Evaluation, Testing & Optimization 16%; D5 Governance, Safety & Risk Management 14%; D6 Stakeholder Communication & Lifecycle Management 14%; D7 Developer Productivity & Operational Enablement 7%. These are domain weights, not a prediction of which individual topics or questions will appear.

| Domain | Cards | Included decisions |
| --- | --- | --- |
| D1 | 01, 14–16 | Requirements, architecture patterns, durable orchestration, delegation and agent decomposition |
| D2 | 02–03, 09–10, 17–19 | Context, model/thinking choice, prompt design, output format, caching |
| D3 | 04–08, 11–12, 18, 20–22, 24 | Tool and MCP integration, provider boundaries, authorization, retrieval, context loading, traceable operations |
| D4 | 03, 09, 17, 19, 23–25 | Grading, output contracts, model choices, evaluation gates, observability and optimization |
| D5 | 13, 21, 23, 26–27, 29 | Permissions, identity, injection, review, data handling and operational controls |
| D6 | 14, 28 | Value framing, SLIs/SLOs/SLAs, escalation, lifecycle and evidence handoff |
| D7 | 13, 29 | Claude Code configuration, automation, verification and team controls |

The map uses the official domain names and percentages without asserting official objective numbers beyond those in the guide. It does not claim that each card is an exam question or that the deck predicts question frequency.

## Source coverage and limits

- Foundations cards 02–13 derive from the eight chapters in [`Foundations/Study guide`](../../Foundations/Study%20guide/README.md), which consolidate archived technical lessons. Their examples and caveats are linked in each prompt.
- Professional cards 14–29 derive from the 16 concepts in [`Professional/01-guide.md`](../../Professional/01-guide.md), their section timestamps, and version-qualified official references where relevant. V1 is an apparently complete user-supplied transcript with ASR suspected; it was not checked against audio. Timestamp positions were checked against the text only.
- The second supplied transcript, T2, includes 18 teaching segments and five practice sessions but ends before the announced 50-question mock. Its title, author, date, ASR origin, and timestamp alignment remain unverified. It has no usable timecodes in the archived text, so prompts cite guide sections rather than invented T2 timestamps.
- The separate Professional playlist remains unprocessed. This is complete coverage of the **current unified study guide**, not a claim that every video in that playlist has been transcribed or integrated. Revisit the card map after playlist transcription.
- Several Foundations technical transcripts are unavailable; the repository source register identifies them. Cards do not reconstruct those missing sections.

Source provenance and version limits are recorded in [the unified source register](../../SOURCES.md) and [Professional source register](../../Professional/05-sources-and-gaps.md). The images are study aids, not official Anthropic materials, legal/compliance advice, or real exam questions.

