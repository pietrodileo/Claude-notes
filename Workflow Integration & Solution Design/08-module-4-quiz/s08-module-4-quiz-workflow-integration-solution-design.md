# Module 4 Quiz: Workflow Integration & Solution Design

*Module 4 · Screen 08 of 10*

Five scenario-style questions. Each presents a situation; select the response that best applies the module's integration framework. Approximately five minutes.

## Question 1

A business analyst used Claude to extract requirements from a vendor's product-integration brief. Claude returned the four requirement statements below. Which one is most ambiguous as written, the one that would lead two engineers to build different things?
- **A.** The system must export reports in both PDF and CSV formats.
- **B.** The system should handle a large number of concurrent users.
- **C.** The login page must support single sign-on through the company's existing identity provider.
- **D.** Password-reset emails must be sent within five minutes of a request.

<details>
<summary>Explanation</summary>

'A large number' is unquantified: 100, 10,000, and 1,000,000 concurrent users imply different architectures, so two engineers would build different systems. A, C, and D each state a concrete, testable condition (named formats, a named SSO provider, a five-minute bound). Analyzing requirements means spotting the one that is not yet decidable as written.

</details>

## Question 2

A capacity plan depends on growth and throughput figures from an uploaded dataset. How should those figures be produced?
- **A.** Ask Claude to estimate them from the data in prose
- **B.** Use code execution to compute them, then have Claude synthesize the plan from the verified numbers
- **C.** Use Research to find industry averages instead
- **D.** Have Claude recall typical figures from training data

<details>
<summary>Explanation</summary>

Figures a plan rests on must be computed with code execution, not estimated in prose; synthesis comes after the numbers are verified.

</details>

## Question 3

A Claude-built dashboard artifact that started as an internal helper is now relied on daily by three departments for reporting. What does this signal?
- **A.** Nothing; keep iterating by prompt as before
- **B.** It has become a system others depend on and should be escalated toward Developer or Architect expertise
- **C.** Switch to a more capable model and continue
- **D.** Move it into Incognito mode for safety

<details>
<summary>Explanation</summary>

Dependency by others is the escalation signal; a helper that becomes infrastructure has outgrown Associate scope.

</details>

## Question 4

In a contract-review redesign, which step should remain human-retained?
- **A.** Extracting clauses from the document
- **B.** Flagging departures from the playbook
- **C.** Approving or rejecting each change and signing the contract
- **D.** Computing the financial exposure of a penalty clause

<details>
<summary>Explanation</summary>

Approval and signing carry accountability and are irreversible; both stay human-retained regardless of how well the AI drafted.

</details>

## Question 5

Which description of an AI-assisted contract workflow best builds stakeholder trust?
- **A.** "Our AI reviews contracts automatically."
- **B.** "Claude drafts the redline and flags playbook departures; our legal lead reviews and approves every change before sending."
- **C.** "Claude handles all the legal work now."
- **D.** "The AI is fully autonomous, so we no longer need legal review."

<details>
<summary>Explanation</summary>

Accurate value-plus-limits with the human gate named builds trust; the others overstate capability and hide oversight.

</details>

---

[← Previous](../07-exercise-redesign-a-workflow/s07-exercise-redesign-a-workflow-with-delegation-criteria.md) · [Course index](../README.md) · [Next →](../08-module-4-quiz/s09-key-takeaways.md)
