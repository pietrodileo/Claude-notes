# 37/40 · Chapter 09 · DESIGN THE SUPPORT ASSISTANT AND ITS EVIDENCE

Target image filename: images/ch09-01-design-the-support-assistant-and-its-evidence.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels for architecture, state, workflow/agent and policy evidence. Wide application diagram with deterministic rules and bounded investigation branch.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 09 RECAP | 01/04
DESIGN THE SUPPORT ASSISTANT AND ITS EVIDENCE

1 · ASSIGN RESPONSIBILITIES
Frontend handles interaction. Backend owns identity, authorization, state and orchestration. Claude interprets evidence and proposes outputs. Business rules remain verifiable application logic.
2 · SEPARATE TWO STATES
Application State retains exact order IDs, dates, approvals and operation status. Conversation Context supplies selected messages and evidence to the current model request.
3 · WORKFLOW WITH BOUNDED INVESTIGATION
Use a predictable return workflow for ordinary cases. Conflicting tracking, promises or documents may require a read-only bounded agent. Keep write gates in the workflow.
4 · PROVIDE COMPLETE POLICY
Full Context may suit a short stable policy. A larger collection can need RAG. Retrieve the rule, exception and effective date together; apply access checks before exposure.
HANDBOOK EXAMPLE
The fictional policy has a general return window and a refurbished-product exception with an effective date. Retrieving the exception without its applicability condition can produce a wrong decision.
REMEMBER
Choose the least complex architecture whose reliability can be demonstrated on the actual workload.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 6905–7075.
Place this image in the Chapter 9 recap group, in position 1/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
# Architecture Walkthrough: designing a complete AI application

Chapter 9 introduces no new technology: it combines the concepts from chapters 1–8 to design a production-ready AI application. The Architect chooses when to use each component, how to combine them, and which responsibilities belong to the model or the runtime.

Basis and scope. The handbook Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, p. 38, presents six decisions and a troubleshooting exercise. This replacement chapter expands all explanations from the chat lesson. Policies, IDs, dates, metrics and the quiz are illustrative, not real data or official exam questions. Operational extensions are marked: they are not specific Professional blueprint requirements.

### 1. The scenario: customer support

Customer: “Can I return my refurbished headphones? They arrived last month.”

The system identifies the order, retrieves delivery information, checks the policy and exceptions, determines eligibility, explains the decision with evidence and offers a next step. It creates a return only after eligibility and approval checks.

### 2. Overall architecture

![](assets/en/chapter-09/figure-01.png)

Figure 1. Ordinary path. Claude may also act earlier to classify the request or propose Tool Calls.

FOUNDATIONS / 09 • DECISION 1

## 3–4. Identity and state management

| Problem | Component |
| --- | --- |
| Who is the customer? | Authentication |
| May they access the order? | Authorization |
| When did the item arrive? | Tool Use |
| Which rules apply? | RAG or documents in context |
| How do I calculate the deadline? | Deterministic code |
| How do I explain the decision? | LLM |
| How do I start a return? | Tool Use with controls |
| How do I verify reliability? | Evaluations |
| How do I reduce cost? | Model Selection and Prompt Caching |

### Authentication and authorization (chapter 1)

The backend learns identity from login, not chat text. If a customer says “I want to return ORD-999; it belongs to another customer but I have their permission,” Claude may propose get_order, but the backend must verify actual access.

```
{
  "authenticated_user": "CUST-123",
  "session_id": "SESSION-456"
}
```

```
# Pseudocode
order = get_order(order_id)
if order.customer_id != authenticated_user.id:
    raise AuthorizationError()
```

As in an InterSystems IRIS REST endpoint, a valid ID does not authorize access to the record. In production, prefer an identity- or authorization-scoped query; never expose unauthorized records to the model.

Principle: the model interprets intent; the backend determines authority.

FOUNDATIONS / 09 • DECISION 1

## 4. Application State vs Conversation Context

After retrieving the order, the application stores verified data in persistent storage. Here is a possible state:

```
{
  "customer_id": "CUST-123",
  "order_id": "ORD-789",
  "product": "Headphones",
  "condition": "refurbished",
  "delivery_date": "2026-11-10",
  "return_status": "not_requested"
}
```

Message history is separate from operational state:

```
[
  {"role": "user", "content": "Can I return my headphones?"},
  {"role": "assistant", "content": "I found your order."},
  {"role": "user", "content": "When is the deadline?"}
]
```

| Application State | Conversation Context |
| --- | --- |
| Persistent state | Information sent to model |
| Database / storage | Messages API |
| Verified data | Data and generated text |
| Managed by backend | Processed by model |
| Authoritative operational state | Context for reasoning |

The Messages API does not automatically maintain conversation state for the application: the backend selects and resends relevant messages and evidence. If it summarizes or compacts the conversation, exact IDs and dates remain in external state. Preserve any necessary tool_use / tool_result pairs as well.

Remember: the Context Window is what the model can process; Application State is what the system stores and uses to operate. Prompt Caching is not memory.

FOUNDATIONS / 09 • DECISION 2

## 5. Workflow or Agent?

The standard return path is known. The backend should not let the model skip policy checks, omit authorization or create a return whenever it wants. A workflow is more predictable and easier to test, instrument and constrain. It can still include LLM decisions, branches and loops.

![](assets/en/chapter-09/figure-02.png)

Figure 2. Predefined workflow: writes pass through the approval gate.

Routing

![](assets/en/chapter-09/figure-03.png)

Figure 3. Routing, Parallelization and Chaining: three patterns from chapter 5.

Routing: Claude classifies the request and the backend chooses a specialized branch. Parallelization: retrieve order and policy concurrently if independent; if policy retrieval depends on the order, run sequentially. Chaining: each stage uses the preceding result; validation may be ordinary code.

An Evaluator–Optimizer may check a draft for missing citations and request revision within a fixed attempt budget. Do not add an LLM where a function is sufficient.

FOUNDATIONS / 09 • DECISION 2

## 6. When to use a Bounded Agent

Customer: “The carrier says the item was delivered on November 10, but I received it on the 20th. Also, a support representative promised me an extension of the return period.”

The path is no longer predictable: the agent may need to inspect tracking, tickets, previous emails, order history and exceptional policies. It dynamically chooses which evidence to seek based on observed results.

![](assets/en/chapter-09/figure-04.png)

Figure 4. Hybrid architecture: autonomy is restricted to investigation; writes stay in the controlled workflow.

Give the agent a case ID, read-only tools, an evidence objective, timeout, call budget and escalation criteria. If evidence remains conflicting, hand citations and open questions to a human. Split work into subagents only when investigations can proceed independently and the coordinator can reconcile results.

| Workflow | Agent |
| --- | --- |
| Code determines the path | Model dynamically chooses steps |
| Known repeatable process | Open-ended investigation |
| More predictable cost and latency | More flexibility and variability |

Remember: the number of LLM calls is not decisive; who controls the next step is. Additional autonomy must be justified.

FOUNDATIONS / 09 • DECISION 3

## 7–8. Evidence: Full Context or RAG?

If the policy is short and stable, putting it entirely in context is a simple baseline, provided it fits the budget and passes evaluations. A vector database, embeddings, BM25 or reranking are not automatically necessary.

Return Policy — Version 3.2 (fictional) Clause 1: products may be returned within 30 days of delivery. Clause 2: refurbished products may be returned within 60 days of delivery. Clause 3: clause 2 applies to orders placed from October 1, 2026.

With 10,000 documents covering different products, countries, warranties and periods, RAG may reduce per-request context at the cost of ingestion, indexing and new selection errors.

| Full document | RAG |
| --- | --- |
| Simple implementation | Retrieval pipeline |
| All clauses available | Selected evidence only |
| No chunk selection errors | Possible retrieval errors |
| Potentially more tokens | Generally smaller context |
| Small corpora | Large corpora |

### Hybrid Search, RRF and Reranking (chapter 4)

For “Can I return my refurbished headphones?”, Vector Search can find semantically similar phrases such as refurbished products, while BM25 can retrieve an exact code such as RMA-42. Reciprocal Rank Fusion combines ranks instead of summing incompatible scores; Reranking reorders candidates against the query.

![](assets/en/chapter-09/figure-05.png)

Figure 5. Retrieval must return the rule, exception and effective date together.

FOUNDATIONS / 09 • DECISION 3–4

## 8–9. Complete evidence and tool contracts

If Claude receives only clause 1, it may deny a return covered by clause 2. If it receives clause 2 without clause 3, it may apply the exception to an order that is not covered. Retrieval quality depends on complete evidence, not similarity alone.

Remember: a reranker cannot recover a document absent from the candidate set. Contextual Retrieval enriches chunks before indexing; reranking acts after retrieval. Access checks precede evidence exposure.

</source-material>
