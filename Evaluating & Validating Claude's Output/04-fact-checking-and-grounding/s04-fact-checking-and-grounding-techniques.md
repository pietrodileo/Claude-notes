# Fact-Checking and Grounding Techniques

*Module 3 · Screen 04 of 12*

The strongest verification is built into the prompt, before the output exists.

A few prompt habits cut hallucinations at the source rather than catching them after the fact, and they make whatever remains far easier to audit.

## Prompt for verifiability

**Permit "I don't know."** Tell Claude explicitly that admitting uncertainty is acceptable. Without that permission, a model under pressure to answer is more likely to fill the gap with something invented.

**Restrict to provided sources.** For document work, instruct Claude to answer only from the materials you supplied and to flag anything those materials do not cover. This converts open-ended generation into bounded retrieval.

**Require auditable citations.** Ask for the specific source and location behind each claim, in a form you can check. A citation you cannot trace is not a citation.

## Grounding techniques

**Quote first, then analyze.** For long documents, ask Claude to extract the supporting quotes before drawing conclusions. Grounding the analysis in pulled quotes makes both the reasoning and the errors visible.

**Best-of-N comparison.** Re-run the same request and compare. Where the runs agree, confidence rises; where they diverge, you have found the soft spots that need a human look.

**Validate against authoritative sources.** For claims that matter, check against a trusted external reference rather than a second Claude response. In-product aids help here: Claude for Excel can produce cell-level citations that tie figures back to their inputs.

## The techniques as verbatim prompts

Each technique is a phrase you can paste. The wording is the skill.

### Permission to not know

"If the answer is not supported by the documents I provided, say so explicitly rather than estimating. It is acceptable to answer 'the provided materials do not cover this.'"

### Source restriction

"Answer using only the attached contract. Do not use general knowledge. For anything the contract does not address, list it under 'Not covered by this document.'"

### Auditable citation

"For every claim, cite the section and clause number it comes from, in parentheses, so I can verify it against the source."

### Quote-grounding

"Before you analyze, extract the exact sentences from the document that bear on my question. Then base your analysis only on those quotes."

### The verification checklist

Before relying on an output: did I allow uncertainty, restrict to sources where appropriate, require citations I can audit, and check the high-stakes claims against something authoritative? Building these into the prompt is cheaper than rebuilding trust in the output afterward.

---

[← Previous](../03-hallucinations-inconsistencies-and-bias/s03-hallucinations-inconsistencies-bias.md) · [Course index](../README.md) · [Next →](../05-diligence-when-review-is-non-negotiable/s05-diligence-when-human-review-is-non-negotiable.md)
