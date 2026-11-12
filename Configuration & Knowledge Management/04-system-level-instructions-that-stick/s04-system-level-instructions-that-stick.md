# System-Level Instructions That Stick

*Module 5 · Screen 04 of 8*

Teams keep asking a version of the same question: can we bake the guardrails in once instead of re-typing them every conversation? Persistent instructions are exactly that mechanism.

You write the verification behaviors, format defaults, and tone once, and every conversation in the Project inherits them.

## Write the guardrails once

The highest-value instructions are the ones you would otherwise re-type constantly. Set the verification behaviors as standing instructions, for example:

"Cite the source document for every factual claim, and say 'I don't know' rather than guessing when the documents do not cover something."

Now that discipline applies to every conversation without anyone remembering to ask for it.

## Anticipate the use cases

Good standing instructions embed format, tone, and guardrail guidance ahead of need. If the Project produces client deliverables, the instructions can specify the preferred format and register up front, so the first draft lands closer to a final deliverable rather than needing the same corrections each time.

## Precision, or it silently fails

Vague instructions do not announce that they failed; they just quietly do not work. "Be professional" gives Claude almost nothing to act on. "Use a formal register, define any acronym on first use, and keep paragraphs under four sentences" is precise enough to change the output.

The test of an instruction is whether two different people would read it the same way.

## Worked example: before and after an instruction

Toggle to compare the same instruction, vague versus precise.

### Vague instruction

"Make the reports good and accurate." Output quality varies conversation to conversation; nothing concrete changed.

### Precise instruction

"For every figure in a report, state its source. If a figure is not in the provided data, mark it 'unverified' rather than including it. Lead each report with a one-sentence headline." Now the verification behavior is consistent, and the headline appears every time.

---

[← Previous](../03-connectors-and-uploaded-knowledge/s03-connectors-and-uploaded-knowledge.md) · [Course index](../README.md) · [Next →](../05-maintaining-configurations/s05-maintaining-configurations.md)
