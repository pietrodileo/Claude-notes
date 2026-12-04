# 38/40 · Chapter 09 · TOOLS, BUSINESS RULES AND APPROVED ACTIONS

Target image filename: images/ch09-02-tools-business-rules-and-approved-actions.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels and central order/policy/eligibility/confirmation/write flow. Put an approval gate before create_return. Lower three-layer output checklist.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 09 RECAP | 02/04
TOOLS, BUSINESS RULES AND APPROVED ACTIONS

1 · REAL TOOLS AND RESULTS
get_order retrieves order data. search_policy retrieves evidence. check_eligibility computes rules. create_return writes. Expose only the capabilities needed for the current stage.
2 · PRESERVE THE LOOP
Claude proposes tool_use. The runtime validates, executes and returns tool_result with the matching ID. Iterate all blocks and retain relevant call/result pairs.
3 · REUSE THROUGH MCP
Several hosts can share a Policy MCP Server. The host/client manages protocol exchange; the backend still enforces identity and access.
4 · COMPUTE AND APPROVE
Apply the verified policy deterministically. Ask for the required user confirmation before creating the return. Report success only after the service confirms creation.
OUTPUT CHECKS
Syntax → Parseable JSON.
Structure → Required fields and types.
Semantics → Values match evidence and business rules.
HANDBOOK EXAMPLE
For the stated fictional assumptions: delivery 2026-11-10, 60-day window, inclusive deadline 2027-01-09.
REMEMBER
A valid schema or persuasive explanation does not authorize a write or verify a date.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 7076–7283.
Place this image in the Chapter 9 recap group, in position 2/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
### Tool Use (chapters 3 and 6)

| Tool | Function | Effect |
| --- | --- | --- |
| get_order | Retrieve order data | Read |
| search_policy | Find clauses | Read |
| check_eligibility | Check eligibility | Calculation |
| create_return | Create return request | Write |

Not all tools must be exposed to the model: the workflow can call functions directly. Each tool has a name, description and schema consistent with implementation. The description explains when to use it, what it returns and its constraints.

### Message 1 – Application → Claude

```
{
  "system": "You are a support assistant. Do not invent order data.",
  "messages": [{"role": "user",
    "content": "Can I return order ORD-789?"}],
  "tools": [{
    "name": "get_order",
    "description": "Retrieve an order accessible to the authenticated user.",
    "input_schema": {
      "type": "object",
      "properties": {"order_id": {"type": "string"}},
      "required": ["order_id"]
    }
  }]
}
```

Illustrative Messages API fragment: model, max_tokens and other irrelevant fields are omitted; it is not a complete executable request.

FOUNDATIONS / 09 • DECISION 4

## 9. The Tool Loop: messages and runtime

### Message 2 – Claude → Application

```
{
  "role": "assistant",
  "content": [{
    "type": "tool_use",
    "id": "toolu_001",
    "name": "get_order",
    "input": {"order_id": "ORD-789"}
  }],
  "stop_reason": "tool_use"
}
```

Claude has not retrieved the order yet; it proposes a function with arguments. The application preserves the assistant message (the content blocks, not response metadata such as stop_reason in history) and validates the operation.

```
# Pseudocode
authorize_order(authenticated_user, "ORD-789")
result = get_order("ORD-789")
```

### Message 3 – Application → Claude

```
{
  "role": "user",
  "content": [{
    "type": "tool_result",
    "tool_use_id": "toolu_001",
    "content": "{\"order_id\":\"ORD-789\",\"condition\":\"refurbished\",\"order_date\":\"2026-11-05\",\"delivery_date\":\"2026-11-10\"}"
  }]
}
```

The content field contains the following JSON serialized as a string (reformatted here for readability):

```
{
  "order_id": "ORD-789",
  "condition": "refurbished",
  "order_date": "2026-11-05",
  "delivery_date": "2026-11-10"
}
```

The result is linked to the call ID. The backend resends the necessary history, including the call and result, and Claude may request search_policy or the workflow may retrieve it directly. Do not use a fixed content index: iterate blocks and return a result for each tool_use.

```
{
  "role": "user",
  "content": [{"type": "tool_result", "tool_use_id": "toolu_001",
               "content": "{\"status\":\"not_found\"}", "is_error": true}]
}
```

The error example (chapter 3) shows that a real failure must be returned as such. If a decisive field is missing, the model must not invent it; without a confirmed result, do not report success.

FOUNDATIONS / 09 • DECISION 4

## 10. Where does MCP fit?

The company has a Customer Support Assistant, Sales Assistant, Internal Compliance Assistant and Claude Code for developers. All need to consult the same policies. Rather than implementing the same integration multiple times, an MCP Server can expose reusable capabilities.

![](assets/en/chapter-09/figure-06.png)

Figure 6. Multiple hosts, each with its own MCP Client, can use the same Policy MCP Server.

```
@mcp.tool()
def search_policy(query: str):
    return policy_retriever.search(query)
```

Illustrative MCP tool fragment (FastMCP style). Internally the server may use IRIS Vector Search, a BM25 index or another service. It is not a complete implementation: authentication, sessions, filters and validation are still required.

| Component | Responsibility |
| --- | --- |
| Tool Use | Claude requests an operation |
| MCP | Standardizes exposure and integration |
| RAG | Retrieves relevant evidence |
| Backend | Authorization, state, orchestration |

Flow: the host discovers tools through the MCP Client, adapts definitions for Claude, receives tool_use, invokes the server through the client, receives the result and returns it to the model as tool_result. MCP is not RAG, is not an agent and does not automatically authorize an operation.

Principle: Tool Use, MCP, RAG and backend are complementary components, not alternatives.

FOUNDATIONS / 09 • DECISION 5

## 11. Business Rules and deterministic calculation

We have the verified delivery date and know the order was placed on November 5, 2026, so the illustrative policy version applies. The product is refurbished: a 60-day return window.

```
{
  "delivery_date": "2026-11-10",
  "condition": "refurbished",
  "return_window_days": 60
}
```

```
from datetime import date, timedelta
```

```
delivery_date = date(2026, 11, 10)
deadline = delivery_date + timedelta(days=60)
print(deadline)
# 2027-01-09
```

Assume 60 calendar days added to delivery, with an inclusive deadline and no additional conditions. The backend applies a formalized business rule. Claude can explain the result, but need not regenerate a critical calculation when a function is sufficient.

![](assets/en/chapter-09/figure-07.png)

Figure 7. Static version of the chat simulation, using the initial values on December 3, 2026.

| Product | Elapsed days | Window | Deadline | Result |
| --- | --- | --- | --- | --- |
| Refurbished | 23 | 60 | 2027-01-09 | Eligible |
| New | 23 | 30 | 2026-12-10 | Eligible |
| New (40 days) | 40 | 30 | 2026-12-10 | Expired |
| Refurbished (40 days) | 40 | 60 | 2027-01-09 | Eligible |

The last two rows assume a request 40 days after the same delivery. Missing or invalid dates, or requests preceding delivery, do not produce a valid decision. Interactive controls are replaced with static examples.

FOUNDATIONS / 09 • DECISION 5

## 12–13. Structured Outputs and approval

```
{
  "order_id": "ORD-789",
  "eligible": true,
  "deadline": "2027-01-09",
  "policy_clause": "RETURN-3.2-CLAUSE-2",
  "requires_confirmation": true,
  "customer_message": "You can return the headphones by January 9, 2027."
}
```

| Level | Check |
| --- | --- |
| Syntactic | Valid JSON? |
| Structural | Fields and types conform to schema? |
| Semantic | Values match verified evidence? |

```
{"eligible": true, "deadline": "2027-03-15"}
```

The latter JSON is syntactically valid (and may satisfy a simplified schema), but the date is wrong. Structured Outputs, in supported modes, guarantee schema conformance, not truth. Compare critical fields with the Business Rules Engine or insert them directly without regenerating them.

### Human-in-the-loop: information vs action

Customer: Can I return my refurbished headphones? Assistant: Yes. The policy allows 60 days; you can request a return by January 9, 2027. Would you like me to start the process? Customer: Yes, proceed. Backend: identity verified; order authorized; eligibility verified; confirmation acquired. Assistant: Your return request was created successfully. ID RET-456.

The final response is appropriate only after actual confirmation from the service. A System Prompt rule (“Never create a return without confirmation”) guides behavior but does not guarantee enforcement.

```
# Pseudocodice / Pseudocode
def create_return(order_id, user):
    verify_authorization(order_id, user)
    verify_eligibility(order_id)
    verify_approval(order_id, user)
    return return_service.create(order_id)
```

FOUNDATIONS / 09 • DECISION 5

</source-material>
