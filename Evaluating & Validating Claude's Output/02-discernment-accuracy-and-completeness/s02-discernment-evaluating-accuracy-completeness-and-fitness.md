# Discernment: Evaluating Accuracy, Completeness, and Fitness

*Module 3 · Screen 02 of 12*

Evaluation is not a feeling about whether output looks good. It is a check against three fixed references: the requirements you set, the source material, and the professional standards of your field. The discernment protocol is running that check the same way every time, so quality does not depend on how rushed you happen to be.

## Three evaluation references

**Requirements.** Does the output reflect what you asked for? Re-read your own request and confirm each part is addressed, not just the easy parts.

**Source material.** Where the output relies on documents you supplied, does it match them? Trace specific claims back to the source rather than trusting that Claude read carefully.

**Professional standards.** Would this pass in your field? A number without units, a recommendation without reasoning, a citation you cannot locate. These fail professional standards even when they read fluently.

## Stakes calibration

How deeply you review depends on the stakes, and the stakes are domain-dependent, not universal. In zero-tolerance work (legal analysis, financial figures, compliance reporting), accuracy outranks speed entirely, and every claim gets verified. In low-stakes internal brainstorming, a lighter review is appropriate. The risk is applying the same casual review to both. Determine the stakes before you decide the depth of review.

## A three-way triage

After review, sort each output into one of three states, with documented reasoning:

| Verdict | When it applies |
| --- | --- |
| **Ready to use** | Meets requirements, matches sources, clears professional standards. Ship it. |
| **Needs revision** | Close, but a specific gap remains. Note the gap and iterate. |
| **Needs human override** | The stakes, the errors, or the uncertainty mean this should not go out on Claude's draft alone. Escalate to a person. |

## Completeness is a separate review

Accuracy asks whether what is present is correct. Completeness asks whether anything is missing. They fail independently: an output can be entirely accurate and still omit the one factor that impacts a decision. Review for both. Missing elements are harder to spot than wrong ones, because nothing on the screen draws your eye to them.

## The protocol on three real outputs

The protocol is most effective on outputs that are not obviously good or bad. Here it is applied to three, each a different verdict.

**Output 1: a competitor-pricing summary.** You asked Claude to summarize three competitors' published pricing from PDFs you uploaded. The summary is clean and well-organized. Running the three references: requirements met (it covers all three competitors), but the source review fails: one price is listed as "$40/user" when the uploaded PDF says "$40/user, minimum 10 seats." The omission changes the comparison. *Verdict: needs revision.* The fix is a source-restricted re-prompt, not a rewrite.

**Output 2: an internal process recommendation.** You asked for three options to reduce invoice-processing time. The output gives three sensible options with trade-offs. Requirements met, no sources to check against, professional standards cleared, low stakes (internal discussion starter). *Verdict: ready to use.* Over-verifying this one wastes the time the tool saved.

**Output 3: a compliance-gap analysis.** You asked Claude to compare your data-handling policy against a regulation and flag gaps. It flags four gaps confidently. Requirements appear met, but the regulation was not uploaded, so Claude worked from training-data recall of a rule that may have changed, and the stakes are regulatory. *Verdict: needs human override.* The output is a useful prompt for a compliance expert, not a substitute for one.

Same protocol, three verdicts. The difference is never how polished the output looks; it is what the three references and the stakes return.

---

[← Previous](../01-module-introduction/s01-evaluating-validating-claude-s-output.md) · [Course index](../README.md) · [Next →](../03-hallucinations-inconsistencies-and-bias/s03-hallucinations-inconsistencies-bias.md)
