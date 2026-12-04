# 27/40 · Chapter 06 · MCP IN THE COMPLETE APPLICATION

Target image filename: images/ch06-04-mcp-in-the-complete-application.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four upper panels for integration reuse, retrieval, tool use and agents. Lower scenario decision table and diagnostic path. Use one shared server connected to several hosts.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 06 RECAP | 04/04
MCP IN THE COMPLETE APPLICATION

1 · COMPLEMENTARY COMPONENTS
MCP standardizes integration. Tool Use requests operations. RAG retrieves evidence. An agent chooses actions dynamically. These mechanisms can be combined.
2 · REUSE ACROSS HOSTS
Several AI applications can access the same enterprise capability through their own clients and a shared MCP server. Each host retains its context and policy responsibilities.
3 · MATCH THE SCENARIO
Document selected through the interface → Resource.
Independent evidence search → Tool.
Standard ticket-review procedure → Prompt.
Production queries without modification → Read-only service privileges.
4 · DIAGNOSE THE FAILURE
Check transport and initialization, then discovery, tool arguments, authorization and actual backend behavior. Inspect evidence before replacing the model.
INTEGRATION LABELS
Support host | Sales host | Compliance host | MCP server | Enterprise service
REVIEW CHECK
Account for version-sensitive protocol features and distinguish teaching fragments from a complete secure implementation.
REMEMBER
MCP makes capabilities reusable. Reliability still depends on correct contracts, explicit routing, trusted authorization and useful error handling throughout the application.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 5227–5360.
Place this image in the Chapter 6 recap group, in position 4/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 14. MCP, RAG, Tool Use, and agents

| Concept | Problem addressed |
| --- | --- |
| RAG | Retrieve relevant information |
| Tool Use | Allow the model to request operations |
| MCP | Standardize access to external capabilities |
| Workflow | Coordinate predefined steps |
| Agent | Dynamically select steps |
| Prompt Engineering | Guide model behavior |

Example: “Analyze error #5002.” Claude can decide to read errors and logs from IRIS, search similar Jira incidents, and consult technical documentation through RAG. The model uses Tool Use to request operations; the host invokes capabilities through MCP.

![](assets/en/chapter-06/image14.png)

Figure 14 — Agent Loop, Tool Use, MCP, and RAG can coexist in the same architecture.

```
search_technical_documentation(query)
```

The tool may internally implement Embedding Search, BM25, RRF, and Reranking. Claude does not need to know these implementation details. If evidence is missing, diagnose retrieval; if the tool fails, diagnose the server; if the model ignores correct results, analyze prompting and generation.

Not every process needs an autonomous agent. Use a controlled workflow for a standard return; reserve a bounded Agent Loop for investigations whose path depends on observations.

## 15. Practice scenarios

Original revision scenarios, not official exam questions. Before reading the solution, identify who controls context acquisition or execution, what the decisive constraint is, and which component must enforce it.

#### 1. A user selects a document through autocomplete and wants it included in the context.

Answer: MCP Resource — The document is already identified; the application reads it without delegating the selection to the model.

#### 2. Claude must independently select which documents to search during an investigation.

Answer: MCP Tool — The model dynamically chooses which search to perform based on results.

#### 3. A company wants a standardized ticket-review procedure.

Answer: MCP Prompt — A reusable template provides consistent instructions when the user selects the procedure.

#### 4. An MCP tool always returns an error. The team proposes a more powerful model.

Answer: MCP Inspector — First isolate the failure and verify the tool independently of the model.

#### 5. An agent must query the production database without being able to modify it.

Answer: Read-only credentials and application controls — The prompt is not a deterministic guarantee; actual privileges must prevent writes.

#### 6. Three AI applications must use the same enterprise integration.

Answer: Reusable MCP server — Centralize the implementation and expose capabilities through a common contract.

#### 7. Two MCP servers expose a tool with the same name.

Answer: Explicit tool-to-server mapping — The host avoids routing ambiguity, especially across environments with different privileges.

## 16. Revision and key principles

| Scenario keyword | Concept to consider |
| --- | --- |
| Reusable integration | MCP |
| Discover available capabilities | Tool Discovery |
| Model decides when to execute | MCP Tools |
| Application provides context | MCP Resources |
| Parameterized URI | Resource Template |
| User selects reusable instructions | MCP Prompts |
| Debug without the model | MCP Inspector |
| Local subprocess | stdio |
| Remote integration | Supported network transport |
| Prevent unauthorized actions | Authorization / Least Privilege |
| Malicious instructions in retrieved data | Prompt Injection |
| Multiple connected servers | Host with multiple clients |

### Five principles to remember

#### MCP and Tool Use are complementary.

Tool Use connects the model to the runtime; MCP standardizes the application-to-server connection.

#### Claude is not the MCP client.

In the course flow, the host manages connections, requests, and result conversion.

#### Primitives differ by control.

Tools: model; Resources: application; Prompts: user. These are conventions.

#### MCP does not guarantee security.

Authorization, validation, isolation, and secret management remain architecture responsibilities.

#### Diagnose before changing the model.

Use Inspector to test the server independently of Claude.

## 17. Glossary, versions, and sources

TECHNICAL REFERENCE  /  SYNTAX IS NOT FUNDAMENTAL

| JSON-RPC method | Typical SDK method (v1) |
| --- | --- |
| tools/list | list_tools() |
| tools/call | call_tool() |
| resources/list | list_resources() |
| resources/templates/list | list_resource_templates() |
| resources/read | read_resource() |
| prompts/list | list_prompts() |
| prompts/get | get_prompt() |

MCP methods are not the tool_use and tool_result blocks of the Messages API. SDK API details must be checked against the installed version.

### Sources and scope

[1] Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, Chapter 6, pp. 23–26, including the infographic on p. 24. Basis for the chapter and teaching principles, expanded with the IRIS examples, messages, diagrams, and scenarios from the chat explanation.

[2] MCP specification, revision 2025-11-25: Lifecycle
https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle

[3] MCP specification, revision 2026-07-28
https://modelcontextprotocol.io/specification/2026-07-28

[4] Official Python SDK v1 documentation
https://py.sdk.modelcontextprotocol.io/v1/

[5] Python SDK: What’s new in v2
https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/whats-new.md

Sources [2–5] were consulted on December 3, 2026 to distinguish the course flow from newer revisions. Diagrams are original static reconstructions of the chat explanation; the Inspector view is an illustrative layout, not a real screenshot. Payloads are simplified and examples have not been executed. “Remember” guidance reflects teaching priorities, not certified blueprint weights.

In summary: MCP’s value is decoupling AI applications from external systems through a reusable contract. Probabilistic model decisions do not replace deterministic runtime guarantees.

CAPITOLO 07 / CHAPTER 07

</source-material>
