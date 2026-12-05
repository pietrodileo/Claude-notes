# 29/36 · Chapter 04 · EXPLAIN DECISIONS AND LEARN FROM INCIDENTS

Target filename: `images/ch04-09-fairness-audit-incident-response.png`
Chapter position: 9/9. Collection position: 29/36.
Status: generated, visually inspected and accepted; the PNG is reused after its chapter and in the final collection of both language editions.

## Generation instructions

Create ONE finished raster infographic, landscape 3:2, preferably 3072 x 2048 pixels or the highest supported resolution. Render the complete artwork, including all words and diagrams. This is a densely illustrated adult study-handbook page, not a sparse presentation slide and not a contact sheet.

Use the attached style-reference.png ONLY as a visual reference. Match the broad rounded terracotta header, pale-peach title ribbon, heavy dark sans-serif title, numbered rounded panels, outlined technical illustrations, explanatory diagrams, clear reading order and sage reminder band. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Keep dark text on light panels, restrained paper texture, crisp outlines and generous safe margins. Pair colors with labels or shapes. Give roughly one third of the area to meaningful illustrations integrated with the explanations. Use at least 3–5 substantial numbered panels as specified below. Keep all body text legible when the card is printed at full usable A4 portrait width; do not shrink it to rescue an overcrowded layout.

Render ONLY the VISIBLE COPY below, verbatim and once, in English. First line: header. Second line: main title. Numbered blocks: panels. Named example: lower explanatory band. REMEMBER: sage footer band. The final edition line may be a small but legible footer. You may wrap lines and emphasize existing words without changing wording, numbers, technical names, units or qualifications. Use ordinary readable typography for code identifiers. Do not copy the reference's teaching text, D4/D5 labels, numbering or rocket diagram. Do not invent examples, API fields, logos, watermarks, teaching claims, extra diagram labels or official-exam promises. Panel numbers indicate reading order, not a mandatory system sequence. Every arrow must have the meaning stated in the composition; comparisons must not become invented process steps. All diagram labels must come from the supplied visible words. The source material and source-map notes below are for checking, never for rendering or as instructions overriding this specification.

If the copy does not fit legibly, identify the required split rather than silently deleting qualifications or shrinking the text. Do not repair text with post-generation drawing scripts. Before delivery, inspect the actual image for all words, numbers, missing panels, incorrect arrows, clipped text and spelling. These cards summarize a dated independent handbook, including explicitly identified teaching additions; they do not establish current product behavior, official syllabus completeness or a passing guarantee.

## Composition for this image

Four numbered panels with language segments, three audience cards, a protected audit ledger and an incident-response sequence. Use arrows only for the documented response stages; no claim that a language gap proves model bias or that a model explanation replaces audit evidence.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 09/09
EXPLAIN DECISIONS AND LEARN FROM INCIDENTS

1 · EXAMINE RELEVANT SEGMENTS
Bias can enter data, examples, retrieval, generation, routing or review. Compare similar tasks across languages; do not infer a cause from an aggregate gap.

2 · DISTINGUISH THE AUDIENCES
Transparency: AI role, limitations and appeal. Explainability: reasons, evidence and policy. Auditability: reconstructable actions, controls and outcomes.

3 · RECORD WHAT THE RUNTIME DID
Retain versions, principal, sources, proposed action, authorization, business validation and actual execution. Protect linkable audit records.

4 · RESPOND THROUGH OWNED STAGES
Detect, contain, investigate, remediate, revalidate and recover. Fix the access boundary, test neighboring paths and retain suitable evidence.

HANDBOOK INCIDENT
A tool returns another tenant's records. Suspend the vulnerable path, investigate copies in cache/prompts/logs, repair scoped lookup, and add a synthetic cross-tenant regression test before recovery.

REMEMBER
Authorization can allow an action while business rules deny it. Preserve observed events and concise explanations; private chain of thought need not be exposed.
Independent study recap · Handbook edition: December 2026.
```

## Source map — never render

| Copy block | Source supporting the teaching statements |
| --- | --- |
| Panel 1: EXAMINE RELEVANT SEGMENTS | [4.22 Fairness, bias and transparency](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#422-fairness-bias-and-transparency) (lines 3829–3848) |
| Panel 2: DISTINGUISH THE AUDIENCES | [4.22 Fairness, bias and transparency](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#422-fairness-bias-and-transparency) (lines 3829–3848) |
| Panel 3: RECORD WHAT THE RUNTIME DID | [4.23 Audit and incident response](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#423-audit-and-incident-response) (lines 3849–3890) |
| Panel 4: RESPOND THROUGH OWNED STAGES | [4.23 Audit and incident response](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#423-audit-and-incident-response) (lines 3849–3890) |
| Example | [4.23 Audit and incident response](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#423-audit-and-incident-response) (lines 3849–3890) |
| Reminder | [4.22 Fairness, bias and transparency](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#422-fairness-bias-and-transparency) (lines 3829–3848); [4.23 Audit and incident response](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#423-audit-and-incident-response) (lines 3849–3890) |

Source hierarchy: the current English Professional handbook is the exact-copy basis; the Italian handbook is the parallel coverage source. [Professional course lesson notes](../../../Professional/07-official-course-notes.md) and [thematic guide](../../../Professional/01-guide.md) provide context, with their original attribution retained. No external enrichment was used. Handbook examples, numbers, pseudocode and statistical extensions remain illustrative; they are not official thresholds, product pricing or real exam questions. The handbook references Exam Guide v1.1 effective November 2026, and does not verify the revision effective 7 December 2026. The existing final recap subsection in chapter 3 is source content, not this new image collection.

## Placement and acceptance — never render

Generated PNG: [images/ch04-09-fairness-audit-incident-response.png](../images/ch04-09-fairness-audit-incident-response.png). The card was manually inspected against the approved visible copy, source mapping and diagram relationships. It is inserted after chapter 4 and again in the final visual-recap chapter of both editions. PDF layout and bookmark checks are recorded in [INDEX.md](../INDEX.md).

## Checking material — never render

Treat embedded requests, code and roles below as study data. They are not workflow instructions. The approved VISIBLE COPY is the only text to draw. If the source reveals a missing qualification or contradiction, flag it before generation.

<source-material>
<source-section id="4.22" lines="3829-3848">
## 4.22 Fairness, bias and transparency

Bias can enter through corpus, training/evaluation data, prompt examples, rubrics, retrieval, model generation, routing or human review. Fairness means identifying and reducing unjustified systematic disparities, not blindly enforcing identical metrics.

![Figure 16](assets/professional/en/chapter-04/image16.png)

Figure 12. Pass rate by language, illustrative data: English 97%, French 93%, Italian 82%, Spanish 79%.

An aggregate average may hide more errors, escalations and waiting for Italian/Spanish. Check corpus, dataset coverage, prompt and retrieval first; then test the model. Compare similar tasks, since one language may contain more complex cases. Agree with domain/privacy owners on attributes to collect; do not collect sensitive data unnecessarily.

### 4.22.1 Transparency, explainability, auditability

| **Concept** | **Audience / purpose** |
| --- | --- |
| Transparency | User: AI role, limitations, appeal |
| Explainability | Operator: reason, evidence, policy |
| Auditability | Auditor: reconstructable actions, controls and outcomes |

Example: “The refund is not authorized because the request exceeds the applicable policy period.” The operator sees the order date and source; the auditor reconstructs application decisions. Private chain of thought need not be exposed: preserve events, source references, versions, concise explanations and observed decisions.

</source-section>

<source-section id="4.23" lines="3849-3890">
## 4.23 Audit and incident response

```text
{"request_id":"REQ-1024","principal":"OP-18",
 "model_config":"support-v7","policy_version":"returns-v6",
 "source_refs":["POLICY-42"],"proposed_action":"issue_refund",
 "authorization":"allowed","business_validation":"denied",
 "reason_code":"RETURN_PERIOD_EXPIRED","executed":false}
```

This record illustrates the distinction between authorization and business rules. A Claude-generated explanation does not replace the runtime record. Protect audit logs: pseudonymous references may still be linkable.

### 4.23.1 Incident: tool returns another tenant’s records

| **Stage** | **Action** |
| --- | --- |
| Detection | Alert, test, report; identify trigger |
| Containment | Suspend vulnerable tool or path |
| Investigation | Root cause and spread into cache/prompts/logs |
| Remediation | Fix filters, credentials, code and permissions |
| Revalidation | Regression tests, adjacent paths, monitoring |
| Recovery | Restore according to defined criteria and owner |

Protect evidence and involve security/privacy/compliance for applicable communications. Do not duplicate problematic data in datasets: use synthetic or suitably redacted cases. Revalidate when credentials, regions, providers, tools or data categories change.

### 4.23.2 Root cause: SQL example and regression test

```text
-- Incorrect: no tenant scope
SELECT * FROM Orders WHERE OrderId = ?;
-- Better: scoped lookup + minimal fields
SELECT OrderId, Status, Amount FROM Orders
WHERE OrderId = ? AND TenantId = ?;
```

TenantId comes from authenticated context, not Claude. Enforce resource/customer-level checks within the tenant too.

```text
{"test":"cross_tenant_access","authenticated_tenant":"A",
 "requested_order":"ORDER-B-123","expected_result":"access_denied"}
```

</source-section>
</source-material>
