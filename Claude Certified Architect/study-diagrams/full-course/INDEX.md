# Claude Certified Architect — illustrated study cards

[Open the visual gallery to preview or download all 29 cards](GALLERY.md) · [Follow the step-by-step study path](../../STUDY-PATH.md).

**Complete: all 29 study-card images are generated and visually checked.** The deck uses the Associate Foundations illustrated-card style and consolidates the current unified Architect study guide by concept.

- [Visual specification](STYLE-GUIDE.md)
- [Generation prompts and source maps](generation-prompts.md)
- [Unified Architect guide](../../README.md)
- [Official domain map and priorities](../../Professional/03-revision-priorities.md)
- [Transcript coverage and source gaps](../../SOURCES.md)

## Scope and order

The deck has one system map, twelve concise Foundations prerequisite cards, and sixteen deeper Professional decision cards. Its image order is for browsing by layer; follow the [study path](../../STUDY-PATH.md) for the learning and practice sequence. Foundations cards explain the mechanism; related Professional cards add system-level selection criteria, controls, trade-offs, and operational failure modes. A small amount of terminology repeats so each image can be studied on its own; explanations are not duplicated wholesale.

| Page | Layer | Study card | Primary coverage | Status |
| --- | --- | --- | --- | --- |
| 01/29 | Map | Architecture decisions through a system lifecycle | D1–D7 | [View PNG](images/01-architect-study-map.png) · generated and visually checked |
| 02/29 | Foundations | API state, message blocks, and budgets | API, context, output | [View PNG](images/02-foundations-api-state-and-budgets.png) · generated and visually checked |
| 03/29 | Foundations | Specify prompts and evaluate behavior | Prompting, datasets, graders | [View PNG](images/03-foundations-prompting-and-evaluation.png) · generated and visually checked |
| 04/29 | Foundations | Execute the complete tool loop | Tool schemas, dispatch, results, errors | [View PNG](images/04-foundations-tool-loop.png) · generated and visually checked |
| 05/29 | Foundations | Build a retrieval pipeline | Full context, ingestion, chunking, indexes | [View PNG](images/05-foundations-rag-pipeline-and-chunking.png) · generated and visually checked |
| 06/29 | Foundations | Retrieve and rank the right evidence | Semantic + lexical search, RRF, reranking | [View PNG](images/06-foundations-hybrid-retrieval-and-diagnosis.png) · generated and visually checked |
| 07/29 | Foundations | Choose a workflow or agent pattern | Chaining, parallelization, routing, agent loop | [View PNG](images/07-foundations-workflows-and-agents.png) · generated and visually checked |
| 08/29 | Foundations | Understand MCP components and primitives | Host, client, server, tools, resources, prompts | [View PNG](images/08-foundations-mcp-primitives.png) · generated and visually checked |
| 09/29 | Foundations | Choose models and extended thinking | Capability, quality, latency, cost | [View PNG](images/09-foundations-models-and-thinking.png) · generated and visually checked |
| 10/29 | Foundations | Reuse stable prompt prefixes | Prompt caching mechanism and limits | [View PNG](images/10-foundations-prompt-caching.png) · generated and visually checked |
| 11/29 | Foundations | Handle multimodal files and code execution | Images, PDFs, citations, Files API, sandbox | [View PNG](images/11-foundations-multimodal-files-and-code.png) · generated and visually checked |
| 12/29 | Foundations | Adapt to cloud provider boundaries | Anthropic API, Vertex AI, Bedrock | [View PNG](images/12-foundations-provider-boundaries.png) · generated and visually checked |
| 13/29 | Foundations | Separate Claude Code guidance and enforcement | `CLAUDE.md`, Skills, hooks, permissions, automation | [View PNG](images/13-foundations-claude-code-controls.png) · generated and visually checked |
| 14/29 | Professional | Define value and hard constraints first | Guide §1 · D1 | [View PNG](images/14-professional-requirements-and-value.png) · generated and visually checked |
| 15/29 | Professional | Bound workflow and agent autonomy | Guide §2 · D1 | [View PNG](images/15-professional-workflow-agent-choice.png) · generated and visually checked |
| 16/29 | Professional | Split multi-agent work only when it pays | Guide §3 · D1 | [View PNG](images/16-professional-multiagent-decomposition.png) · generated and visually checked |
| 17/29 | Professional | Select models and enforce output contracts | Guide §4 · D2, D4 | [View PNG](images/17-professional-model-routing-output-contracts.png) · generated and visually checked |
| 18/29 | Professional | Engineer context and disclose resources progressively | Guide §5 · D2, D3 | [View PNG](images/18-professional-context-engineering.png) · generated and visually checked |
| 19/29 | Professional | Make prompt caching economical | Guide §6 · D2, D4 | [View PNG](images/19-professional-prompt-caching-economics.png) · generated and visually checked |
| 20/29 | Professional | Choose API, MCP, or A2A task delegation | Guide §7 · D3 | [View PNG](images/20-professional-api-mcp-a2a-delegation.png) · generated and visually checked |
| 21/29 | Professional | Enforce identity and least privilege | Guide §8 · D3, D5 | [View PNG](images/21-professional-identity-least-privilege.png) · generated and visually checked |
| 22/29 | Professional | Design retrieval around data and evidence | Guide §9 · D3 | [View PNG](images/22-professional-rag-data-and-evidence.png) · generated and visually checked |
| 23/29 | Professional | Turn evaluations into release gates | Guide §10 · D4, D5 | [View PNG](images/23-professional-evals-release-gates.png) · generated and visually checked |
| 24/29 | Professional | Trace quality and diagnose failures | Guide §11 · D3, D4 | [View PNG](images/24-professional-observability-diagnosis.png) · generated and visually checked |
| 25/29 | Professional | Prove optimization before rollout | Guide §12 · D4 | [View PNG](images/25-professional-optimization-experiments.png) · generated and visually checked |
| 26/29 | Professional | Contain injection and review high-impact actions | Guide §13 · D5 | [View PNG](images/26-professional-safety-human-review.png) · generated and visually checked |
| 27/29 | Professional | Trace data boundaries and compliance scope | Guide §14 · D5 | [View PNG](images/27-professional-compliance-data-boundaries.png) · generated and visually checked |
| 28/29 | Professional | Communicate SLAs, risks, and handoff evidence | Guide §15 · D6 | [View PNG](images/28-professional-slas-handoff.png) · generated and visually checked |
| 29/29 | Professional | Configure Claude Code for teams | Guide §16 · D7, D5 | [View PNG](images/29-professional-claude-code-teams.png) · generated and visually checked |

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

