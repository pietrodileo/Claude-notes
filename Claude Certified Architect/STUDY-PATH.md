# Recommended study path

[← Architect guide](README.md) · [Study-card gallery](study-diagrams/full-course/GALLERY.md) · [Sources and coverage gaps](SOURCES.md)

This is the single recommended sequence for the current unified guide. It is designed for experienced software and AI engineers: check prerequisites selectively, study the Professional architecture layer in order, then practise applying the choices.

> **Scope:** this path covers the material currently integrated in this repository. The separate Professional YouTube playlist has not yet been transcribed; see [sources and gaps](SOURCES.md).

## Add the official Claude Architect learning path

The [Anthropic Partner Network Claude Architect learning path](LEARNING-PATH-CATALOG.md) is a complementary course sequence of about nine hours. It prepares learners to qualify an opportunity, design a Claude architecture, and explain the choices. It is useful preparation, but it is not the Professional exam blueprint. Use the linked [course map](LEARNING-PATH-CATALOG.md) and [paraphrased lesson notes](LEARNING-PATH-COURSE-NOTES.md) to review its coverage and open items.

| Sequence | Course | Material and review status |
| --- | --- | --- |
| Core | [AI Capabilities and Limitations](LEARNING-PATH-COURSE-NOTES.md#ai-capabilities-and-limitations) | Reviewed through *Next Steps*; interactive activities and quiz remain open. |
| Core | [AI Fluency for Builders](LEARNING-PATH-COURSE-NOTES.md#ai-fluency-for-builders) | Nine instructional lessons reviewed; quiz remains open. |
| Core | [Claude Platform and Model Foundations](https://anthropic-partners.skilljar.com/path/claude-architect/claude-platform-model-foundations) | A similarly named archive exists; equivalence with the live path course is unverified. |
| Role | [Claude Platform 101](LEARNING-PATH-COURSE-NOTES.md#claude-platform-101) | All 13 instructional lessons reviewed; quiz remains open. |
| Role | [Claude Code 101](LEARNING-PATH-COURSE-NOTES.md#claude-code-101) | First 7 of 12 instructional lessons reviewed; finish `CLAUDE.md`, subagents, Skills, MCP, and hooks. |
| Role | [Introduction to Model Context Protocol](https://anthropic-partners.skilljar.com/path/claude-architect/introduction-to-model-context-protocol) | An archive exists; equivalence with the live path course is unverified. |
| Role | [Introduction to subagents](LEARNING-PATH-COURSE-NOTES.md#introduction-to-subagents) | All four instructional lessons reviewed. |
| Role | [Product Foundations](LEARNING-PATH-COURSE-NOTES.md#product-foundations) | All three lessons reviewed; scenario remains open. |
| Role | [Deployment Architecture](LEARNING-PATH-COURSE-NOTES.md#deployment-architecture) | All five lessons reviewed; simulations remain open. |
| Role | [Delivery Methodology](LEARNING-PATH-COURSE-NOTES.md#delivery-methodology) | All seven lessons reviewed; practice scenarios remain open. |

Treat the course status as a coverage ledger, not proof of completion in Skilljar. Review the [official Professional course notes](Professional/07-official-course-notes.md) alongside the Professional guide: they summarize five modules, while the guide gives the exam-oriented 16-section sequence. Quizzes and interactive activities are not included in the exported notes.

## Use the same review loop for every topic

Read the Professional section and its embedded study card. Before moving on, close the notes and explain:

1. What requirement or condition makes this choice appropriate?
2. What is the nearest alternative, and what evidence would make you switch?
3. What constraint or failure mode could invalidate the choice?
4. What control, fallback, or measurement would expose or mitigate that failure?

Open the linked Foundations material only when the underlying mechanism is not already clear. A confident conclusion without its conditions is not a completed review.

## The route

### 1. Set the exam scope

Read the date and version note on the [guide home](README.md), then the opening of [Professional revision priorities](Professional/03-revision-priorities.md). Use the official domain weights to understand the published blueprint; use the **Essential** list to rank review. Weights apply to domains, not individual topics or predicted questions.

**Done when:** you know which exam guide revision this material targets and can distinguish official blueprint information from course emphasis.

### 2. Check Foundations prerequisites

Use the [Foundations quick priorities](Foundations/Study%20guide/README.md#priorities-for-an-experienced-swe--ai-engineer), then the chapter table on that page. For each mechanism you cannot explain confidently, read that chapter, inspect its card, and answer its checkpoint. The numbered Foundations chapters are the prerequisite reference sequence; you do not need to reread familiar chapters.

If several mechanisms are unfamiliar, review chapters 1–8 in order. Use the Foundations scenarios as additional checks; they are original exercises, not exam questions.

**Done when:** you can explain the relevant API, context, tool, retrieval, model, protocol, and runtime mechanics well enough to reason about their Professional use.

### 3. Study the Professional guide in order

Read [Thematic study guide](Professional/01-guide.md) from section 1 through section 16. The chapter images are embedded in place. Use these groups to keep the architecture story connected:

| Pass | Sections | Decision layer |
| --- | --- | --- |
| Frame the problem | 1–3 | Value, workflow versus agent, and decomposition |
| Select capabilities | 4–8 | Models, context, caching, integration, and identity |
| Choose the data path | 9 | Retrieval, structured data, and full context |
| Prove and operate | 10–12 | Evaluation, observability, optimisation, and rollout |
| Bound risk | 13–14 | Prompt injection, human review, and compliance |
| Run the service | 15–16 | SLAs, handoff, and team enablement |

Within each pass, follow the numbered sections. Read a Foundations refresher only when that section's mechanism is a gap.

**Done when:** for each decision, you can name its trigger, a credible alternative, the condition that would change the choice, and the operational evidence needed.

### 4. Consolidate choices across topics

After the thematic guide, use the [decision matrix](DECISIONS.md). Start from the scenario, state all hard constraints, and compare the candidate choices. Follow links back to a guide section only to resolve a condition or failure mode.

Use the [topic map](README.md#topic-map) as a cross-reference between Foundations mechanics and Professional extensions, not as another reading order.

### 5. Practise retrieval and application

Work through the 16 [Professional scenario exercises](Professional/04-exercises.md). Decide before reading each answer; explain why the alternatives fail, not only why your choice fits. Mark uncertain or incorrect decisions, including guesses that happened to be right.

Use the 16 [Foundations scenarios](Foundations/Study%20guide/SCENARIOS.md) when a prerequisite mechanism remains uncertain, or as a final check if you reviewed the complete Foundations layer. Neither set is a calibrated mock exam.

### 6. Close gaps, then do a visual recap

For every marked answer, revisit the corresponding Professional section and, where needed, its Foundations refresher. Return to the **Essential** priorities for a final gap check; use **Further study** for unresolved dependencies rather than treating it as another chapter sequence.

Use the [study-card gallery](study-diagrams/full-course/GALLERY.md) for fast visual recall. Check [sources and gaps](SOURCES.md) when transcript coverage or a claim’s provenance matters, and use the linked official documentation for version-sensitive product behaviour.

**Ready to stop reviewing a topic when:** you can select and defend an architecture under stated constraints, identify what could fail, and say how you would verify the outcome. This is a study criterion, not an exam score threshold.

## How the documents fit together

| Document | Role in this route |
| --- | --- |
| [Guide home](README.md) | Scope and navigation; not a second sequence |
| [This study path](STUDY-PATH.md) | The single recommended order |
| [Foundations guide](Foundations/Study%20guide/README.md) | Prerequisite mechanics and targeted refresh |
| [Professional guide](Professional/01-guide.md) | Core concepts, read in sections 1–16 order |
| [Revision priorities](Professional/03-revision-priorities.md) | Importance and dependency triage, not reading order |
| [Decision matrix](DECISIONS.md) | Cross-topic comparison after learning the concepts |
| [Scenario exercises](Professional/04-exercises.md) | Application and retrieval practice |
| [Sources and gaps](SOURCES.md) | Provenance, transcript limits, and open coverage |
| [Card gallery](study-diagrams/full-course/GALLERY.md) | Visual recap; cards are aids, not a separate syllabus |
