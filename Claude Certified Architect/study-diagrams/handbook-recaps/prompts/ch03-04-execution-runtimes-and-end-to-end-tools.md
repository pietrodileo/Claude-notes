# 15/40 · Chapter 03 · EXECUTION RUNTIMES AND END-TO-END TOOLS

Target image filename: images/ch03-04-execution-runtimes-and-end-to-end-tools.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels comparing streaming, client/server execution, computer use and deterministic computation. Bottom visit-rescheduling sequence with confirmation gate before write.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 03 RECAP | 04/04
EXECUTION RUNTIMES AND END-TO-END TOOLS

1 · STREAM TOOL INPUT CAREFULLY
Fine-grained Tool Streaming delivers argument fragments progressively. Buffer and validate complete input before execution. Handle interrupted or invalid JSON.
2 · IDENTIFY WHO EXECUTES
Client tools run in the application's environment. Server tools run in the provider environment under the relevant tool contract. Both require correct handling of returned blocks.
3 · DISTINGUISH CAPABILITIES
Computer Use interacts with interfaces. Web Search retrieves external information. Code Execution runs calculations or transformations in its supported environment. Check availability and limits.
4 · CALCULATE DETERMINISTICALLY
Use real tools for arithmetic and authoritative data. A model's description of a calculation is not evidence that a program ran.
HANDBOOK EXAMPLE
Reschedule a visit: identify the patient → Retrieve the current visit → Find availability → Confirm the change → Execute the authorized update → Report the confirmed result.
RETURN EXAMPLE
Order data and business rules determine eligibility; the model can explain the decision.
REMEMBER
Bound iterations, preserve history, validate actions and report unresolved failures accurately.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 2856–3072.
Place this image in the Chapter 3 recap group, in position 4/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 10. Fine-grained Tool Streaming

Tool inputs can be streamed progressively, in addition to text. Imagine write\_file receiving a filename and a 10,000-word content field. The service normally buffers inputs; fine-grained streaming reduces time to the first fragment of a long parameter. \[9\]

```
{
  "name": "write_file",
  "input": {
    "filename": "report.txt",
    "content": "...a 10000-word text..."
  }
}
```



![](assets/en/chapter-03/image9.png)

Figure 9. Static version of the simulator. The first five fragments do not form complete JSON.

| **Standard Tool Streaming** | **Fine-grained Tool Streaming** |
| --- | --- |
| API-side input buffering and validation. | Earlier fragments without that validation. |
| More initial waiting. | Lower time to first fragment. |
| Generally easier handling. | Partial or invalid JSON to handle. |

Do not execute an irreversible write on a fragment. Accumulate arguments, handle parse errors and truncation (max\_tokens), validate schema and authorize before execution. Raw events and SDK helpers are not equivalent.

**Version note:** fine\_grained=True is a tutorial helper, not a universal messages.create parameter. Current documentation uses eager\_input\_streaming: true on a custom tool with streaming enabled in the request. Always check provider and version; the field name is not the central exam principle. \[9\]

**CORE CONCEPT**

## 11. Client Tools and Server Tools

Distinguish who defines the contract from who executes the operation. “Built-in” can mean a schema predefined by Anthropic, not necessarily managed execution. \[1,10\]



![](assets/en/chapter-03/image10.png)

Figure 10. Three combinations of contract and execution.

| **Tool** | **Schema** | **Execution** |
| --- | --- | --- |
| Custom Tool | Developer | Application |
| Text Editor | Anthropic | Client runtime |
| Computer Use | Anthropic | Client runtime |
| Web Search | Anthropic | Provider |
| Code Execution (server) | Anthropic | Provider sandbox |

## Computer Use

Claude proposes a click or keyboard input; the controlled environment executes it and returns an observation, such as a screenshot. The model then chooses the next step. This is a Tool Use Loop with potentially visual results. Recent toolsets may require additional fields (e.g. toolset\_name in member results): follow their specific contract, not the simplified custom-tool JSON. \[2,10\]

## Web Search and Code Execution

Server Tools run on the provider: you do not build a client search engine or sandbox. Responses may contain server\_tool\_use, dedicated result blocks and citations. The provider handles the internal loop; some conditions may require request continuation. Do not send client tool\_result blocks for provider-managed calls.

**CORE CONCEPT**

## 12. Tool Use and deterministic calculations

“Remind me to contact the customer in three days at 15:00.” The model interprets the request, but obtaining the actual time and calculating a date are operations code can perform deterministically. The handbook uses the reminder project to illustrate this division of labor.



![](assets/en/chapter-03/image11.png)

Figure 11. The model interprets; tools and runtime calculate and write.

If the process is known, a single tool can execute the three steps internally. There is no need to impose three model round trips. For local times, code and policy must clarify timezone, calendar and possible daylight-saving transitions.

| **Claude** | **Deterministic code** |
| --- | --- |
| Understand the request | Calculate dates |
| Interpret a document | Calculate amounts |
| Identify relevant information | Execute SQL queries |
| Select an operation | Verify authorization |
| Explain a result | Apply transaction rules |

The model provides semantic flexibility; traditional systems provide repeatable controls and calculations. The simplest solution satisfying requirements is preferable to an unnecessary chain of tools.

## Handbook example: returning an order

Read order and policy concurrently if independent, check order ownership, then determine eligibility using both pieces of information. Submit only when eligibility and approval are recorded. On timeout, check the outcome using the idempotency key before retrying. If delivery date is missing, use an informative fallback rather than a fabricated confirmation.

**CORE CONCEPT**

## 13. End-to-end example: rescheduling a visit

“I would like to move my cardiology appointment to the earliest available date.” The backend exposes read and write tools but protects state-changing operations. All data is fictional.

| **Tool** | **Function** | **Effect** |
| --- | --- | --- |
| get\_appointments | Retrieve appointments | Read |
| get\_available\_slots | Find slots | Read |
| get\_reschedule\_policy | Retrieve rules | Read |
| reschedule\_appointment | Modify appointment | Write |
| get\_operation\_status | Verify outcome | Read |



![](assets/en/chapter-03/image12.png)

Figure 12. Arrows follow a serpentine path; the write is subject to checks and recorded approval.

The backend authenticates the user. Claude requests get\_appointments and get\_reschedule\_policy, which may run concurrently if independent. It receives the December 10 visit and relevant rules. It requests get\_available\_slots and obtains a December 7 slot.

The user confirms the change; the application records approval. Claude requests reschedule\_appointment. The backend rechecks permissions, approval, current state and idempotency, then executes. If the service times out, it calls get\_operation\_status. Only after confirmed success does Claude say: “The appointment has been moved to December 7.”

The model manages the interaction and proposes operations. The runtime remains responsible for execution, state and security.

**REVIEW**

## 14. Study decision matrix

Before intervening, identify the cause. An incorrect answer does not necessarily imply an inadequate model or weak prompt.

| **Problem** | **Intervention to consider** |
| --- | --- |
| Claude selects the wrong tool | Descriptions and distinction between tools. |
| Malformed arguments | Schema, Strict Tool Use and validation. |
| Required tool not used | Prompt, description, supported tool\_choice. |
| Results not received correctly | Inspect the Tool Use Loop. |
| Executes only first tool | Iterate over all content blocks. |
| Mismatched results | Check tool\_use\_id. |
| Repeated calls | Error Handling and limits. |
| Slow independent reads | Parallel Tool Use and concurrent runtime. |
| Duplicate operations | Idempotency and status verification. |
| Unauthorized data | Backend authorization. |
| Actions without approval | Runtime-enforced human-in-the-loop. |
| Fabricated success | Verify Tool Result and real state. |
| Long inputs arrive slowly | Fine-grained Tool Streaming. |

## 15. Handbook checkpoint

Claude returns two tool calls, but the dispatcher executes only the first and returns its result as assistant text. What should change?

This is a protocol failure, not a model capability failure. Preserve the full assistant message; iterate over all tool\_use blocks; validate and authorize each call; return one tool\_result per call in the next user message, matched by ID; continue the loop. Changing temperature does not fix this problem.

**REVIEW**

## 16. Review sheet



![](assets/en/chapter-03/image13.png)

Figure 13. Model decisions are probabilistic; the runtime enforces its controls.

| **Concept** | **Principle** |
| --- | --- |
| Tool Schema | Interface, not implementation. |
| Tool Use | Model-generated execution request. |
| Tool Result | Actual runtime result. |
| Tool Loop | Repeated decision, execution, observation. |
| Tool Choice | Controls selection freedom. |
| Parallel Tool Use | Groups independent calls. |
| Error Handling | Controlled recovery. |
| Idempotency | Prevents duplicate effects when implemented. |
| Security | Enforced by runtime, not prompt. |

## Connection to other chapters

| **Chapter** | **Responsibility** |
| --- | --- |
| 1 – Messages API | Communicate with Claude. |
| 2 – Prompt Engineering | Instruct and evaluate Claude. |
| 3 – Tool Use | Request operations. |
| 4 – RAG | Supply relevant knowledge. |
| 5 – Agents | Dynamically select the path. |
| 6 – MCP | Standardize integrations. |

**Tool selection is a proposal, not an authorization.** The model proposes; the application validates, authorizes, executes and verifies.

**REVIEW**

## Sources and chapter scope

Starting source: Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, Chapter 3, pp. 11–14, including Foundations card 04 on p. 12. The structure expands the previous educational explanation: IRIS, appointments, reminders, payments, JSON and Python. Diagrams are original static reconstructions of the interactive visuals.

Official Anthropic documentation consulted on December 3, 2026 to verify Messages API semantics, selection modes and version-sensitive features.

**\[1\] How tool use works
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works

**\[2\] Handle tool calls
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls

**\[3\] Define tools
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools

**\[4\] Tool runner (SDK)
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner

**\[5\] Thinking
**https://platform.claude.com/docs/en/build-with-claude/thinking

**\[6\] Structured outputs
**https://platform.claude.com/docs/en/build-with-claude/structured-outputs

**\[7\] Strict tool use
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use

**\[8\] Parallel tool use
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use

**\[9\] Fine-grained tool streaming
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming

**\[10\] Tool reference
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference

**Scope:** implementation deep dives (pseudocode, asyncio, custom Batch Tool, Strict Tool Use, streaming API details and toolset variants) support practical understanding; they are not an official list of objectives. No exam blueprint was checked to assign weight or presence to individual features. Examples were not run against IRIS or APIs; they are illustrative contracts with fictional IDs, dates and data.

![](../study-diagrams/full-course/images/04-foundations-tool-loop.png)

</source-material>
