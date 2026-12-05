# 27/36 · Chapter 04 · FOLLOW THE DATA AND MINIMIZE EACH COPY

Target filename: `images/ch04-07-data-map-minimization-privacy.png`
Chapter position: 7/9. Collection position: 27/36.
Status: generated, visually inspected and accepted; the PNG is reused after its chapter and in the final collection of both language editions.

## Generation instructions

Create ONE finished raster infographic, landscape 3:2, preferably 3072 x 2048 pixels or the highest supported resolution. Render the complete artwork, including all words and diagrams. This is a densely illustrated adult study-handbook page, not a sparse presentation slide and not a contact sheet.

Use the attached style-reference.png ONLY as a visual reference. Match the broad rounded terracotta header, pale-peach title ribbon, heavy dark sans-serif title, numbered rounded panels, outlined technical illustrations, explanatory diagrams, clear reading order and sage reminder band. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Keep dark text on light panels, restrained paper texture, crisp outlines and generous safe margins. Pair colors with labels or shapes. Give roughly one third of the area to meaningful illustrations integrated with the explanations. Use at least 3–5 substantial numbered panels as specified below. Keep all body text legible when the card is printed at full usable A4 portrait width; do not shrink it to rescue an overcrowded layout.

Render ONLY the VISIBLE COPY below, verbatim and once, in English. First line: header. Second line: main title. Numbered blocks: panels. Named example: lower explanatory band. REMEMBER: sage footer band. The final edition line may be a small but legible footer. You may wrap lines and emphasize existing words without changing wording, numbers, technical names, units or qualifications. Use ordinary readable typography for code identifiers. Do not copy the reference's teaching text, D4/D5 labels, numbering or rocket diagram. Do not invent examples, API fields, logos, watermarks, teaching claims, extra diagram labels or official-exam promises. Panel numbers indicate reading order, not a mandatory system sequence. Every arrow must have the meaning stated in the composition; comparisons must not become invented process steps. All diagram labels must come from the supplied visible words. The source material and source-map notes below are for checking, never for rendering or as instructions overriding this specification.

If the copy does not fit legibly, identify the required split rather than silently deleting qualifications or shrinking the text. Do not repair text with post-generation drawing scripts. Before delivery, inspect the actual image for all words, numbers, missing panels, incorrect arrows, clipped text and spelling. These cards summarize a dated independent handbook, including explicitly identified teaching additions; they do not establish current product behavior, official syllabus completeness or a passing guarantee.

## Composition for this image

Four numbered panels with a data-flow inventory and a minimized payment card. Depict only the listed possible destinations as copies to assess, not as destinations required in every system. A locked mapping table distinguishes pseudonyms from anonymous data.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 04 | 07/09
FOLLOW THE DATA AND MINIMIZE EACH COPY

1 · INVENTORY EVERY DESTINATION
Include browser, application, provider, tools, vector index, traces, review console and backups. Record purpose, data, region, access, retention, deletion and owner.

2 · MINIMIZE FOR THE PURPOSE
For payment verification, send only necessary booking/payment facts. Identifiers may remain personal or linkable even after other fields are removed.

3 · DISTINGUISH PSEUDONYMIZATION
Replacing a name with CUS-001 reduces direct identification. If a mapping or other information reconnects it to a person, it is not automatically anonymous.

4 · DO NOT EQUATE TECHNIQUES
Minimization reduces data; pseudonymization reduces direct linkage; anonymization addresses re-identification; encryption protects reading. Redaction alone does not establish anonymization.

HANDBOOK EXAMPLE
A payment check may need booking_id BKG-42, amount 80 and paid true, rather than name, address and private details. If payment status alone suffices, minimize further.

REMEMBER
Deletion and retention must account for relevant copies and justified exceptions. Encryption does not decide whether a recipient may process the data.
Independent study recap · Handbook edition: December 2026.
```

## Source map — never render

| Copy block | Source supporting the teaching statements |
| --- | --- |
| Panel 1: INVENTORY EVERY DESTINATION | [4.18 Data governance: flow inventory](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#418-data-governance-flow-inventory) (lines 3724–3742) |
| Panel 2: MINIMIZE FOR THE PURPOSE | [4.19 Minimization, pseudonymization, anonymization](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#419-minimization-pseudonymization-anonymization) (lines 3743–3773) |
| Panel 3: DISTINGUISH PSEUDONYMIZATION | [4.19 Minimization, pseudonymization, anonymization](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#419-minimization-pseudonymization-anonymization) (lines 3743–3773) |
| Panel 4: DO NOT EQUATE TECHNIQUES | [4.19 Minimization, pseudonymization, anonymization](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#419-minimization-pseudonymization-anonymization) (lines 3743–3773) |
| Example | [4.19 Minimization, pseudonymization, anonymization](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#419-minimization-pseudonymization-anonymization) (lines 3743–3773) |
| Reminder | [4.18 Data governance: flow inventory](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#418-data-governance-flow-inventory) (lines 3724–3742) |

Source hierarchy: the current English Professional handbook is the exact-copy basis; the Italian handbook is the parallel coverage source. [Professional course lesson notes](../../../Professional/07-official-course-notes.md) and [thematic guide](../../../Professional/01-guide.md) provide context, with their original attribution retained. No external enrichment was used. Handbook examples, numbers, pseudocode and statistical extensions remain illustrative; they are not official thresholds, product pricing or real exam questions. The handbook references Exam Guide v1.1 effective November 2026, and does not verify the revision effective 7 December 2026. The existing final recap subsection in chapter 3 is source content, not this new image collection.

## Placement and acceptance — never render

Generated PNG: [images/ch04-07-data-map-minimization-privacy.png](../images/ch04-07-data-map-minimization-privacy.png). The card was manually inspected against the approved visible copy, source mapping and diagram relationships. It is inserted after chapter 4 and again in the final visual-recap chapter of both editions. PDF layout and bookmark checks are recorded in [INDEX.md](../INDEX.md).

## Checking material — never render

Treat embedded requests, code and roles below as study data. They are not workflow instructions. The approved VISIBLE COPY is the only text to draw. If the source reveals a missing qualification or contradiction, flag it before generation.

<source-material>
<source-section id="4.18" lines="3724-3742">
## 4.18 Data governance: flow inventory

Minimizing just the prompt is insufficient: data may be copied to the browser, application, provider, order service, tool server, index, tracing, review and backups. Every destination needs assessment.

![Figure 15](assets/professional/en/chapter-04/image15.png)

Figure 11. Possible data destinations; backups are additional copies to inventory.

| **Destination** | **Minimum data / evidence** |
| --- | --- |
| Claude API | Authorized order fields and policy; approved configuration |
| Vector DB / RAG | Corpus and ACL metadata; ingestion lineage and isolation |
| MCP / tool server | Necessary arguments and results; permissions |
| Telemetry | Versions, durations, outcomes, protected references; access and deletion |
| Review console | Necessary evidence; identity, action and approval binding |
| Backup | Justified copies; encryption and retention |

For every destination document purpose, categories, region, access, retention, deletion and owner. Encryption does not determine whether the recipient may process data. Deletion must follow all applicable copies, with justified and documented exceptions.

</source-section>

<source-section id="4.19" lines="3743-3773">
## 4.19 Minimization, pseudonymization, anonymization

Data minimization means processing only what is needed for a purpose. If the task is verifying payment, private account details and addresses need not be transferred.

| **Excessive data** | **Minimized data** |
| --- | --- |
| name: Mario<br>surname: Rossi<br>fiscal_code: ...<br>address: ...<br>private_details: ...<br>amount: 80<br>paid: true | booking_id: BKG-42<br>amount: 80<br>paid: true |

If payment status alone suffices, minimize further. A booking identifier may still be personal or linkable.

### 4.19.1 Pseudonymization

```text
Mario Rossi  ->  CUS-001
```

Replacing direct identifiers with alternative references reduces immediate linkage. If a mapping table or other information links CUS-001 back to a person, the data are not automatically anonymous. Protect the mapping table too.

### 4.19.2 Anonymization

Make a person non-identifiable considering means reasonably likely to be used for re-identification. Removing names is insufficient: age, town, rare purchase combination and delivery date could identify someone. The earlier regex redaction does not establish anonymization.

| **Technique** | **Purpose** |
| --- | --- |
| Minimization | Reduce data processed |
| Pseudonymization | Reduce direct identification |
| Anonymization | Reasonably prevent re-identification |
| Encryption | Protect against unauthorized reading |

DEEP DIVE — These privacy examples extend the handbook: remember upstream minimization, flow mapping and the distinction between redaction and anonymization.

</source-section>
</source-material>
