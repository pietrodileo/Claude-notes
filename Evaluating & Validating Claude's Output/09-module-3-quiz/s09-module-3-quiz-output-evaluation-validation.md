# Module 3 Quiz: Output Evaluation & Validation

*Module 3 · Screen 10 of 12*

Seven scenario-style questions emphasizing judgment calls. Each presents a situation; select the response that best applies the module's evaluation framework. Approximately five minutes.

## Question 1

A report Claude produced is accurate on every figure you checked, but you suspect a relevant factor was left out entirely. What does a complete Discernment review require?
- **A.** Nothing further; every figure checked out, so the report is sound
- **B.** A separate completeness check against the requirements, looking for missing elements, not just wrong ones
- **C.** Re-running the report on a more capable model
- **D.** Asking Claude whether it left anything out and trusting the answer

<details>
<summary>Explanation</summary>

Completeness is a separate check from accuracy; correct figures do not guarantee nothing was omitted.

</details>

## Question 2

A market analysis includes a precise, confident statistic with no source attached. What is the most likely risk?
- **A.** The output is fine; confident, specific figures are usually reliable
- **B.** A fabricated specific: invented detail that reads as authoritative because it is precise
- **C.** A formatting issue that does not affect accuracy
- **D.** A model-tier problem solved by switching models

<details>
<summary>Explanation</summary>

A precise statistic with no source is a classic fabricated specific; specificity reads as authority but is not verification.

</details>

## Question 3

You need Claude to answer questions strictly from a contract you uploaded, without inventing anything. Which prompt technique most reduces hallucination?
- **A.** Ask the question and trust Claude to stay within the document
- **B.** Restrict the answer to the provided document, permit "I don't know," and require citations to specific clauses
- **C.** Ask the same question five times and average the answers
- **D.** Use the most capable model and ask in a single sentence

<details>
<summary>Explanation</summary>

Source restriction, permission to say "I don't know," and auditable citations together cut hallucination at the prompt.

</details>

## Question 4

Claude extracted figures from your source files into a reconciliation table that will feed a regulatory filing. The table is clean and well formatted, but its subtotal does not match the line items above it. What is the correct action before the table is used?
- **A.** Accept the table; the formatting is clean and the rest of the figures look right
- **B.** Recompute the figures with code execution, confirm the subtotal reconciles, and resolve the discrepancy before the table is used
- **C.** Submit the filing now and flag the subtotal discrepancy to the regulator afterward
- **D.** Ask Claude to reformat the table to make it look cleaner and resubmit

<details>
<summary>Explanation</summary>

A subtotal that conflicts with its line items is an internal inconsistency, so the table needs revision before use. Code execution recomputes and reconciles the figures, fixing the cause; accepting it on appearance (A), submitting and flagging later (C), or merely reformatting (D) all leave the discrepancy in a filing where it matters most.

</details>

## Question 5

One analysis must go to both the executive team and the working group. What is the best approach?
- **A.** Send the same full draft to both audiences
- **B.** Produce an executive version leading with decision and impact, and a working-team version keeping detail and method
- **C.** Send the executives the raw Claude output to save time
- **D.** Ask Claude to pick which audience matters more

<details>
<summary>Explanation</summary>

Audience calibration produces distinct versions from the same facts; one draft does not serve both audiences well.

</details>

## Question 6

A deliverable depends on a multi-variable financial calculation that must be exactly right. Which output path is most trustworthy?
- **A.** Ask Claude to calculate it inline and review the number
- **B.** Request the figure as a formatted table
- **C.** Use code execution so the calculation is run and the result is verified
- **D.** Use Research to find a comparable published figure

<details>
<summary>Explanation</summary>

An exact calculation is a reliability problem; code execution returns a computed, verified result rather than a probable-looking one.

</details>

## Question 7

A learner pastes six overlapping source files, several are near-duplicate drafts of the same memo, and asks Claude to summarize the policy. The summary comes back muddled and repeats contradictory points. What most improves output quality?
- **A.** Switch to a higher model tier and re-run the same six files.
- **B.** De-duplicate and prune the sources to the single approved version, label what each remaining input is, then re-run.
- **C.** Ask Claude to make the summary longer and more detailed.
- **D.** Paste all six files again in a fresh conversation.

<details>
<summary>Explanation</summary>

Noisy, redundant inputs produce noisy outputs. Curating the inputs, removing duplicates, keeping the approved source, labeling each input's role, fixes the cause. A bigger model (A) still has to reconcile contradictory inputs; C and D do not address input quality.

</details>

---

[← Previous](../08-exercise-triage-the-output-set/s08b-variant-score-your-own-conversation.md) · [Course index](../README.md) · [Next →](../09-module-3-quiz/s10-key-takeaways.md)
