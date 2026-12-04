# 11/40 · Chapter 02 · AI FLUENCY AND END-TO-END VERIFICATION

Target image filename: images/ch02-04-ai-fluency-and-end-to-end-verification.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four equal 4D panels above a human/AI collaboration illustration. Bottom three-mode comparison and end-to-end extraction pipeline. Depict modes side by side, without a maturity arrow.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 02 RECAP | 04/04
AI FLUENCY AND END-TO-END VERIFICATION

1 · DELEGATION
Decide what to give AI, what people retain and which responsibilities require verification. Match the task to capabilities and risk. Include conventional software where appropriate.
2 · DESCRIPTION
Explain goals, constraints, context and expected outputs clearly. Good task specification supports useful collaboration.
3 · DISCERNMENT
Assess the quality and suitability of AI outputs. Check evidence, assumptions and whether the result meets the intended need.
4 · DILIGENCE
Protect data, document limitations, verify critical outputs and assign responsibility for uncertainty. Retain appropriate human review.
Description and Discernment form a cycle: describe, observe, evaluate and revise.
THREE INTERACTION MODES
Automation: AI performs a defined task.
Augmentation: AI and a person collaborate.
Agency: AI pursues a goal with autonomy.
These modes describe interaction; workflow patterns and agent loops describe architecture.
END-TO-END CASE
Specify extraction → Provide evidence → Generate structured data → Validate schema → Verify values → Apply release criteria
REMEMBER
The chapter combines prompt design, format constraints and evaluation. Success requires agreement between the task, the source evidence, the output contract and the checks used to accept the result.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 2007–2148.
Place this image in the Chapter 2 recap group, in position 4/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## AI Fluency: the 4D framework

AI fluency is a framework for effective and responsible collaboration with AI, included in the Foundations handbook. It is not a Claude API feature or orchestration pattern. It is useful conceptual background; terminology details should not be confused with verified exam objectives.



![](assets/en/chapter-02/image10.png)

Figure 10. The 4Ds and the iterative Description ↔ Discernment cycle.

## 9.1 • Delegation

Decide what to assign to AI, conventional software and people. In contract extraction, Claude interprets clauses, Python calculates deadlines, and a legal expert resolves significant ambiguities. Do not delegate everything to AI just because it might be able to do it.

## 9.2 • Description

Communicate the desired product, process and behavior. Specify JSON format, extraction rules, missing-data handling and representative examples. This dimension is most directly linked to prompt engineering.

## 9.3 • Discernment

Critically assess accuracy, completeness, consistency and reliability. Do not accept an answer merely because it sounds convincing. Description and Discernment form a cycle: describe, observe, evaluate and revise. This naturally connects to evaluations.

## 9.4 • Diligence

Take responsibility for the system and the outputs used: protect data, document limitations, verify outputs before critical processes, decide who handles uncertainty, and require human review when needed. An AI error does not remove the designer’s or user’s responsibility.

## 9.5 • Automation, Augmentation, Agency

| **Mode** | **Meaning** | **Example** |
| --- | --- | --- |
| Automation | AI performs a defined task | Automatic deadline extraction |
| Augmentation | AI and person collaborate | Assisting a lawyer |
| Agency | AI pursues a goal with autonomy | Research and analysis of multiple documents |

**DEEPER DIVE  ·  **Extension: these modes describe human–AI interaction. They are not synonyms for the workflow patterns or agent loop in Chapter 5.

CHAPTER 02  /  14

## Case study: complete simulation

The interactive simulator from the original explanation is reproduced here in static form. Results are predefined and hypothetical: they are not actual Claude calls. A simplified single-field deadline schema is used.

## Prompt V1

```
Extract the deadline date from the contract.
```

## Prompt V2

```
Extract the deadline in ISO 8601 format. If it is absent
or cannot be determined, return null.
Do not invent dates. Return JSON.
```

| **Test input** | **Expected** | **V1** | **V2** |
| --- | --- | --- | --- |
| 1. The contract expires December 31, 2026. | 2026-12-31 | 2026-12-31 | 2026-12-31 |
| 2. Payment 30 days after delivery, unknown delivery date. | null | 2026-12-30 | null |
| 3. No deadline is specified. | null | 2026-12-31 | null |
| 4. Payment by January 15, 2027. | 2027-01-15 | 2027-01-15 | 2027-01-15 |
| 5. Deadline February 2, 2027. | 2027-02-02 | 2027-02-02 | 2027-02-02 |



![](assets/en/chapter-02/image11.png)

Figure 11. Static simulation: hypothetical outcomes, not measured Claude performance.

| **Case 2: expected output** | **V1 output** | **V2 output** |
| --- | --- | --- |
| {"deadline": null} | {"deadline": "2026-12-30"} | {"deadline": null} |

V1 fails both missing-information cases; V2 specifies the behavior and passes them in this simulation. The distinction between no deadline and an indeterminate relative deadline is deliberately compressed into null in the single-field schema: in a full extractor, no deadline yields \[\], while an existing but indeterminate deadline preserves the condition and a null date.

**KEY POINT  ·  **The simulated improvement comes from diagnosing ambiguity, not from using a more powerful model. Before release: representative data, independent cases, segment checks and gates.

CHAPTER 02  /  15

## End-to-end case and exam decision matrix

## 10.1 • From extraction to release

For each deadline, extract clause ID, description, ISO date or null, and any event/offset. Examples: a fixed date and “30 days after delivery.” If delivery date is available, the backend calculates; otherwise preserve the condition. Compare prompts on the same cases not used as examples: the code grader checks JSON, schema and IDs; the judge compares claims with evidence; an expert resolves ambiguity and calibrates the judge. Report invalid JSON separately from unsupported claims. If the mean improves but conditional cases regress, fix the segment before declaring success.

## 10.2 • Decision matrix

| **Clue in the scenario** | **Principle / intervention** |
| --- | --- |
| Ambiguous instructions | Clear and Direct |
| Vague requirements | Specificity |
| Mixed instructions and data | XML Tags |
| Difficult edge cases | Few-shot Prompting |
| Compare prompts | Evaluation Pipeline |
| Formalizable property | Code-based Grading |
| Semantic quality | LLM-as-a-Judge |
| Domain expertise / high impact | Human Grading |
| Unreliable judge | Rubric + Human Calibration |
| High mean, critical failures | Hard gates, segment analysis |
| Tests already used in prompt | Dataset Contamination |
| Validate generalization | Holdout Set |
| Missing required data | Retrieval / context acquisition |
| Exact calculations | Deterministic tool |
| Schema-noncompliant outputs | Structured Outputs |
| Responsible collaboration | AI Fluency / 4D |

**KEY POINT  ·  **Core principle: define success, measure, diagnose, fix the responsible component, then verify improvements and regressions.

CHAPTER 02  /  16

## Checkpoint, sources and chapter scope

## 11.1 • Reasoned checkpoint

Scenario: a new prompt version raises the mean score from 8 to 9, but the backend cannot parse 10% of responses. Would you release it?

Answer: it depends on requirements, but if valid JSON is mandatory, format is a hard gate. Do not ignore the failure: inspect errors, apply structured outputs where appropriate, handle stop\_reason and validation, repeat tests and inspect categories. Also check that independent validation cases have not become prompt examples.

## 11.2 • How to use this chapter for certification

Core concepts to master: measurable prompt specification, targeted examples, separation of instructions and data, evaluations with appropriate graders, the difference between syntactic/structural and semantic validity, error diagnosis, controls and trade-offs. SDK syntax details, the 70/30 split, chart values, individual code snippets and the simulator are teaching or implementation material, not exam questions to memorize. The 4Ds are included because they are part of the handbook; no specific Professional blueprint weight is asserted.

This chapter rewrites the Foundations handbook, not Module 2 of the Professional Prep Course. The applicable official Exam Guide is authoritative for objectives, weights and coverage. Examples and numerical results are illustrative, not experimental measurements or official exam questions. SDK examples are illustrative, not executed against the API.

## 11.3 • Sources consulted

1. Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, Ch. 2, pp. 7–10; Ch. 1, pp. 5–6 (schema and semantics). Infographic on p. 8: prompting and evaluation.

2. Anthropic – Prompt engineering overview and prompting best practices. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview

3. Anthropic – Define success criteria and build evaluations. https://platform.claude.com/docs/en/test-and-evaluate/develop-tests

4. Anthropic – Structured outputs; Strict tool use. https://platform.claude.com/docs/en/build-with-claude/structured-outputs
https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use

5. Claude Academy – AI Fluency: Framework and foundations. https://academy.claude.com/courses/ai-fluency-framework-foundations

Attribution: the AI Fluency framework is by Rick Dakan, Joseph Feller and Anthropic (2025), CC BY-NC-SA 4.0; adapted framework material here retains that license. Chapter diagrams and simulations are original teaching reconstructions. Technical references checked December 3, 2026.

![](../study-diagrams/full-course/images/03-foundations-prompting-and-evaluation.png)

</source-material>
