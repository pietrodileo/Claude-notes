# Module 7 Quiz: Troubleshooting & Optimization

*Module 7 · Screen 04 of 6*

Five scenario-style questions. Each presents a situation; select the response that best applies the module's diagnostic and optimization framework. Approximately five minutes.

## Question 1

You open a brand-new chat and ask Claude to draft a vendor renewal email. Its very first response is generic and ignores the two contract terms you most need to flag. Nothing degraded over time; the opening answer was already off. What is the most likely root cause?

- **A.** Context overload; the conversation neared its limit and early instructions were summarized away

- **B.** Stale configuration; a standing instruction has drifted out of date

- **C.** Under-specification; the prompt never named the contract terms or context that mattered, so the first answer was already off

- **D.** Wrong feature; the task needed code execution

<details>
<summary>Explanation</summary>

The answer was wrong on the very first response in a fresh chat, so context had no time to fill and nothing had drifted; the prompt simply never carried the contract terms and context it needed. That is under-specification (C); the fix is to add what was missing. Context overload and stale configuration both require something to change over time, and the task does not need code execution.

</details>

## Question 2

You ask Claude for a thorough competitive analysis, but every response stays shallow and skims the surface even after you add detail. You had selected a fast, lightweight model tier to save time. Which diagnosis fits, and what is the fix?

- **A.** Under-specification; keep adding more context until the depth improves

- **B.** Wrong model tier; switch to a more capable model built for deep analysis rather than a speed-tier model

- **C.** Context overload; restart the session from a summary

- **D.** Stale configuration; the analysis depends on a knowledge source that has drifted

<details>
<summary>Explanation</summary>

Persistently shallow output on a task that needs depth, run on a speed-tier model, is a model-tier mismatch (B); switching to a more capable model built for deep analysis is the fix. Adding more context will not buy depth a lightweight tier cannot produce, the session is fresh so it is not context overload, and there is no sign a knowledge source has drifted.

</details>

## Question 3

An output disappoints. What should you do before concluding Claude cannot do the task?

- **A.** Immediately switch to the most capable model

- **B.** Run the diagnostic sequence: check specification, context length, feature/model, then configuration

- **C.** Rewrite the prompt from scratch repeatedly until it works

- **D.** Abandon the task and do it manually

<details>
<summary>Explanation</summary>

Run the diagnostic sequence before concluding the task is not a fit; most failures have a findable cause.

</details>

## Question 4

A recurring report needs the same manual correction every week. What is the most durable fix?

- **A.** Keep making the correction by hand each week

- **B.** Capture the fix as a standing instruction or Skill in the Project so it persists

- **C.** Switch models each week

- **D.** Start a fresh conversation each time and re-explain

<details>
<summary>Explanation</summary>

Promoting the fix into configuration makes it persist; manual correction repeats the waste.

</details>

## Question 5

A team's monthly close report takes about six hours and the numbers are reliable, but three analysts each format their section differently, so a reviewer spends about 90 minutes reconciling styles before sign-off. The goal is to cut that 90-minute reconciliation time. Which optimization delivers the biggest measured gain against that metric?

- **A.** Upgrade the model tier the analysts use so each section is drafted faster.

- **B.** Create one shared Skill that formats every section to a single template, so all three sections arrive in the same style.

- **C.** Ask the analysts to start their sections earlier in the month.

- **D.** Add a second reviewer to split the reconciliation work.

<details>
<summary>Explanation</summary>

The metric is reconciliation time caused by inconsistent formatting. A shared formatting Skill removes the inconsistency at its source, driving reconciliation time toward zero. A speeds drafting, not reconciliation. C shifts timing, not consistency. D splits the same work instead of eliminating it. Optimizing means targeting the measured bottleneck, not general speed.

</details>

---

[← Previous](../03-optimizing-workflows/s03-optimizing-workflows-for-efficiency-and-effectiveness.md) · [Course index](../README.md) · [Next →](../04-module-7-quiz/s05-key-takeaways.md)
