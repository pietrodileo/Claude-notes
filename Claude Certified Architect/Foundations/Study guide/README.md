# Architect Foundations — fast study guide

[← Unified Architect guide](../../README.md) · [Source courses](../README.md)

Concise notes for experienced software and AI engineers consolidating Foundations prerequisites before studying Professional. The unit of study is the **technical decision**, rather than the video: overlapping explanations across the API, Google Cloud, and Bedrock courses are consolidated.

## How to use this guide

Read a chapter, close it, and answer its checkpoint question. If you can explain the choice, an alternative, and its limitations, move on. Open the linked transcript when you need clarification or want to reconstruct a demonstration.

| Order | Notes | Learning outcome |
| --- | --- | --- |
| 1 | [API, context, and output](01-api-context-output.md) | Handle messages, budgets, streaming, and structured data without corrupting state. |
| 2 | [Prompt engineering and evaluation](02-prompt-evaluation.md) | Measure improvements and choose the right grader. |
| 3 | [Tool use](03-tool-use.md) | Design and execute a reliable tool loop. |
| 4 | [RAG and search](04-rag-search.md) | Diagnose retrieval failures and choose the right intervention. |
| 5 | [Workflows and agents](05-workflows-agents.md) | Decide where autonomy is useful and where an explicit path is preferable. |
| 6 | [MCP](06-mcp.md) | Distinguish the protocol, tool calling, tools, resources, and prompts. |
| 7 | [Performance, multimodality, and cloud](07-performance-cloud.md) | Choose models, caching, thinking, document formats, and providers. |
| 8 | [Claude Code](08-claude-code.md) | Separate instructions, procedures, enforcement, and verification. |
| Review | [Decision matrix](../../DECISIONS.md) | Compare alternatives based on symptoms and requirements. |
| Practice | [Scenarios and solutions](SCENARIOS.md) | Justify decisions instead of merely recognizing keywords. |
| Provenance | [Sources, coverage, and limitations](SOURCES.md) | Understand the evidence behind the notes and the remaining gaps. |

## Priorities for an experienced SWE / AI engineer

**Essential:** the tool-loop contract; syntactic validity versus semantic correctness; evaluation; hybrid retrieval and RRF; workflows versus agents; MCP primitives; caching as prefix reuse; instructions versus enforcement in Claude Code.

**Deeper review:** reranking and contextual retrieval; thinking and multimodal blocks; native API versus Bedrock Converse; automation and verification of unattended runs.

**Quick refresher:** tokenization, chat interfaces, creating keys, notebook setup, and product overviews. Skip these tutorials if you already understand their principles. Recheck numerical product limits against the version you use.

These priorities reflect technical dependencies and your experience; **they are not official exam weights**. Prep courses are not an exam blueprint. These chapters establish the prerequisite layer; use the [shared topic index](../../README.md#topic-map) to continue into the Professional material without rereading fundamentals. Use these priorities during the Foundations check in the [canonical study path](../../STUDY-PATH.md), rather than as another sequence.

## Place in the full study path

Follow the [canonical step-by-step route](../../STUDY-PATH.md). This guide is the prerequisite reference for that route, not a competing schedule: use the chapter table above to repair mechanisms that are still unclear. If several are unfamiliar, read chapters 1–8 in order; otherwise skip to the linked Foundations refreshers in the Professional guide.

The Foundation scenarios are optional checks for prerequisite understanding. They are original exercises, not exam questions.

## Editorial conventions

The explanations reformulate sources archived in the repository; new examples are instructional. **Engineering application** sections extend the courses with practical design guidance. They are not quotations or claims about exam requirements. Version limitations are explicit when a course recipe is not universal.

Original transcripts remain available. The guide removes repetition across courses while retaining the references needed to verify a claim. Study content, scenarios, solutions, and terminology are in English to match the exam language.
