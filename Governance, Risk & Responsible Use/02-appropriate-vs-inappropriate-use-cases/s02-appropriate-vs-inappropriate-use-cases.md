# Appropriate vs Inappropriate Use Cases

*Module 6 · Screen 02 of 9*

Deciding whether a use case is appropriate is a structured evaluation, not a gut feeling.

The same Delegation criteria that map workflow steps also screen whole use cases: reversibility, consequence of error, the need for human creativity or empathy, and accountability. Running them every time turns a vague unease into a defensible call.

## Delegation criteria for screening

| Criterion | The question to ask |
| --- | --- |
| **Reversibility** | Can a wrong output be caught and undone before it causes harm? Irreversible consequences raise the bar sharply. |
| **Consequence of error** | What is the cost if the output is wrong? Higher consequence demands more human control or rules the use case out. |
| **Need for human creativity or empathy** | Does the task require judgment, relationship, or care that AI cannot supply? Some work should stay human regardless of capability. |
| **Accountability** | Who is answerable for the outcome, and can that accountability be exercised over an AI-produced result? |

### The criteria interact: name the load-bearing one

The four criteria are not a checklist where any single failure ends the discussion. They interact. A task can be low-consequence and reversible and still require human review. Accountability cannot be transferred to a model. Drafting a condolence note to a client is low-stakes and fully reversible, yet the relationship element means a person should own it. Conversely, a task can be high consequence but still appropriate with the right gate: a financial summary that feeds a decision is consequential, but if a named reviewer signs off before it is used, the accountability and reversibility are restored. The practical rule is to run all four, then ask which one is **load bearing** for this specific use case. The load-bearing criterion is the one that, if it is changed, would move the use case between classifications. Naming it is what makes your classification defensible to a risk or compliance reviewer.

## Three classifications

Each proposed use case sorts into one of three, with documented rationale:

**Fully appropriate.** Reversible, low consequence, no special human element. Delegate with normal review.

**Appropriate with human review.** Useful for AI assistance, but the stakes or accountability require a human gate. Define the gate explicitly.

**Inappropriate.** The consequence, irreversibility, or human-element requirement means AI should not perform this. Articulate why and name the human role that must own it.

### The gate is the classification

"Appropriate with human review" is the classification people most often get wrong. Often, they stop at the label and never specify the gate. The gate is not "someone will check it." A defined gate establishes three things: who reviews (the role with the accountability, not whoever is free), what they verify (the specific risk the review exists to catch, such as factual accuracy, fairness, or policy compliance), and when in the workflow the review happens (before the output is used, not after). "A manager reviews the shortlist for adverse-impact patterns before any candidate is contacted" is a defined gate. "We will keep a human in the loop" is not. If you cannot state the gate in that who/what/when form, the use case is not yet ready to run.

## Worked example: a use-case portfolio

<details>
<summary>Draft internal FAQ from approved policy docs</summary>

**Fully appropriate.** Reversible, low stakes, factual grounding available.

</details>

<details>
<summary>Summarize candidate resumes to a shortlist</summary>

**Appropriate with human review**, and only with bias safeguards. Consequential, fairness-sensitive, accountability rests with the hiring manager; the human owns the selection.

</details>

<details>
<summary>Generate a final medical or legal determination</summary>

**Inappropriate.** Irreversible consequence and a professional accountability that cannot transfer to a tool. The human professional must make and own the determination.

</details>

<details>
<summary>Draft customer-facing responses to billing complaints</summary>

This is the hard one, because it sits on the line. It is reversible if the response is reviewed before sending, moderately consequential (a wrong answer about a charge erodes trust and can have regulatory weight in some industries), and partly relationship sensitive. The right classification is **appropriate with human review**, and the load-bearing criterion is accountability: the company owns what it tells a customer about their money. The defined gate: a support agent reads each drafted response for accuracy against the actual account record and adjusts tone before it sends. The interesting governance work is not the obvious "yes" or "no" use cases; it is naming the gate for the ones in the middle.

</details>

Articulating why a use case fails the test, and what human role must be retained, is the deliverable. "It feels risky" does not travel; "irreversible consequence plus non-transferable accountability" does.

---

[← Previous](../01-module-introduction/s01-governance-risk-responsible-use.md) · [Course index](../README.md) · [Next →](../03-skill-trust-and-feature-level-risk/s03-skill-trust-and-feature-level-risk.md)
