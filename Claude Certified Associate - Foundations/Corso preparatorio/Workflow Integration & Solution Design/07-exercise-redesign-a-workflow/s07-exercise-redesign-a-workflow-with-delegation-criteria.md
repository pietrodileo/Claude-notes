# Exercise: Redesign a Workflow with Delegation Criteria

*Module 4 · Screen 07 of 10*

Delegation mapping is the repeatable method for safer workflow integration. This exercise has you map a real workflow end to end, the way you would before redesigning one at work.

Below is an expense-report approval workflow. Classify each step as **automate**, **human**, or **collaborative**, and identify one step best served by a Skill and one by code execution. After you submit your answers, the model solution will be revealed with the reasoning for each step.

## The workflow

### Step 1

Extract line items and amounts from submitted receipts

**Delegation:** ☐ Automate · ☐ Human · ☐ Collaborative

**Feature:** ☐ Skill · ☐ Code Execution · ☐ Neither

### Step 2

Check each expense against the company travel policy

**Delegation:** ☐ Automate · ☐ Human · ☐ Collaborative

**Feature:** ☐ Skill · ☐ Code Execution · ☐ Neither

### Step 3

Total the report and compute the amount over or under policy limits

**Delegation:** ☐ Automate · ☐ Human · ☐ Collaborative

**Feature:** ☐ Skill · ☐ Code Execution · ☐ Neither

### Step 4

Draft a summary note explaining any flagged items

**Delegation:** ☐ Automate · ☐ Human · ☐ Collaborative

**Feature:** ☐ Skill · ☐ Code Execution · ☐ Neither

### Step 5

Approve or reject the report

**Delegation:** ☐ Automate · ☐ Human · ☐ Collaborative

**Feature:** ☐ Skill · ☐ Code Execution · ☐ Neither

### Step 6

Submit the approved report to finance for payment

**Delegation:** ☐ Automate · ☐ Human · ☐ Collaborative

**Feature:** ☐ Skill · ☐ Code Execution · ☐ Neither

**Name one step best served by a Skill**

…

**Name one step best served by Code Execution**

…

<details>
<summary>Model solution and reasoning</summary>

**Step 1 · Automate · Skill.** Reversible, low stakes, mechanical extraction. A document Skill carries this.

**Step 2 · Collaborative · Skill.** AI flags against the policy; a human confirms edge cases. A Skill holds the policy rules.

**Step 3 · Automate · Code Execution.** Numeric totals and limit checks must be computed, not estimated.

**Step 4 · Collaborative · Neither.** AI drafts the explanation; the approver adjusts it.

**Step 5 · Human · Neither.** The approval decision carries accountability and does not delegate.

**Step 6 · Human · Neither.** Submitting for payment is irreversible and financially material.

</details>

---

[← Previous](../06-communicating-value-and-limitations/s06-communicating-value-and-limitations-to-stakeholders.md) · [Course index](../README.md) · [Next →](../08-module-4-quiz/s08-module-4-quiz-workflow-integration-solution-design.md)
