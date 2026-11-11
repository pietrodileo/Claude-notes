# Choosing Output Formats: Inline, Artifacts, Structured, Code-Executed

*Module 3 · Screen 07 of 12*

The output format is a reliability decision, not just a presentation choice. The right format depends on what the result is intended for and, above all, on how much the numbers have to be trusted.

## Format by purpose
- **Inline.** For conversational responses you will act on within the chat. Quick, contextual, not meant to be a standalone artifact.
- **Artifacts.** For documents and code: a separate, editable block you will refine and reuse. The right home for a deliverable rather than a reply.
- **Structured formats.** For data: tables and defined schemas that downstream tools or readers can consume directly.

## Code execution as the verified-output path

When numbers must be right, have Claude compute them rather than write them. Prose generation produces a plausible-looking figure; code execution runs the calculation and returns a computed, checkable result, along with charts and processed files. Determinism attaches to the executed computation; Claude writes the code, so the logic itself can still contain a bug. The guarantee is that you can read, verify, and re-run the calculation, but the code is not automatically correct. The same data task done two ways shows the difference: a number generated in prose is a guess in the shape of an answer, while a number from code execution is a computed result you can trace and check.

## Prose versus code-executed: the same task

*Task: from an uploaded sales spreadsheet, report total Q3 revenue and the three top accounts.*

**Prose path:** "Total Q3 revenue was about $4.7 million, with the largest accounts being Northwind, Contoso, and Globex." Fluent, fast, and unverifiable. The total is the model's best guess at summing a column it cannot actually add reliably, and a wrong total here propagates into every downstream slide.

**Code-executed path:** Claude writes and runs code over the actual file, returning $4,712,380 as a computed sum, the three top accounts ranked by their real totals, and a bar chart. The number is traceable to the rows that produced it. When the figure feeds a decision, this is the only path that earns trust.

The prose answer is not lazy; it is a different kind of output. For a low-stakes gut-check it may be fine. For anything that gets reported, the reliability requirement points to code execution.

## Curate the inputs to shape the output

Organized inputs produce organized outputs. Supplying clean, well-labeled source material and stating the structure you want back is what lets Claude return something structured rather than something you have to restructure. The selection rule is simple: pick the output modality by the reliability the task requires. Curating inputs means removing the wrong material, in addition to adding the right material. Three techniques do most of the work: de-duplicate your sources so Claude is not reconciling three near-identical copies of the same document; label and structure what you supply so each input's role is explicit ("this is the approved policy; these are the draft responses"); and prune material that is not relevant to the question, because noise in the input becomes noise in the output. Clean, well-labeled, minimal inputs produce a cleaner result than a large undifferentiated pile.

---

[← Previous](../06-editing-and-adapting-for-audience/s06-editing-and-adapting-output-for-your-audience.md) · [Course index](../README.md) · [Next →](../08-exercise-triage-the-output-set/s08-exercise-triage-the-output-set.md)
