# Skills and Code Execution

*Module 1 · Screen 05 of 14*

Entry points determine where you work. The capability layer determines what Claude can do within that entry point.

Three features extend Claude's default text-generation behavior in ways that matter for professional work: **Skills** for consistent procedures, **Code Execution** for verified computation, and **Memory** for continuity across sessions.

## The four-layer model

Think of the relationship between layers in the following way:

### Projects carry context

What background knowledge and standing instructions apply to this workstream.

### Skills define procedures

How a specific task should be executed, consistently, every time.

### Code Execution verifies computations

When the result must be correct, not merely plausible.

### Memory persists continuity

Relevant facts carry forward across sessions without re-entry.

The layers are independent. Use any combination based on what the task requires. A one-off question needs none of them, while a recurring analytical workflow might use all four.

## Skills

Skills are reusable procedures. Anthropic provides built-in Skills for common professional tasks: creating, editing, and analyzing Excel spreadsheets, Word documents, PowerPoint decks, and PDFs. Custom Skills can be added via settings for task-specific workflows. Skills live at the account level, not inside any one Project, and Claude invokes them automatically when relevant in any conversation, inside or outside a Project. A Project's own configuration is its standing instructions and knowledge base; an active Skill tells Claude to follow a defined procedure for that task type, consistently, wherever it applies.

**There are two things to keep in mind about Skills:**

First, Skills reduce variance, but they do not eliminate it. A Skill that generates weekly reports in a consistent format will still produce different prose each time it is run. Review stays in your workflow regardless of how well the Skill is configured.

Second, Skills require a trust evaluation. A Skill has access to whatever you give Claude access to during the session. Before enabling a third-party Skill, review its source and the permissions it requests. Anthropic-provided Skills and Skills approved by your organization are the lower-risk starting point. Module 6 covers this evaluation in full.

## Code Execution

Code Execution is Claude's sandboxed computation environment. Claude writes and runs code internally, then returns the result. You do not write the code yourself.

**Why this distinction matters:** Claude generates prose by producing the most probable next sequence of text. This works well for language tasks. For computation, it produces plausible-looking numbers that may or may not be accurate. Code Execution produces a verified result by running the calculation.

Use Code Execution instead of asking Claude to calculate when:
- Any numeric output will be used or reported (calculations, projections, summaries of figures)
- Data needs to be transformed or cleaned (date normalization, deduplication, field formatting)
- The output needs to be a chart or visualization
- The output needs to be a real downloadable file (.xlsx, .pptx, .docx, .pdf)

---

[← Previous](../03-core-entry-points/s04-a-worked-comparison.md) · [Course index](../README.md) · [Next →](s06-memory.md)
