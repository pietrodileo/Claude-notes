# Module 5 Quiz

*Module 5 · Screen 06 of 8*

Five scenario-style questions. Each presents a situation; select the response that best applies the module's configuration framework. Approximately five minutes.

## Question 1

A team wants every report in the Project to follow the same multi-step formatting procedure. Which configuration mechanism fits?
- **A.** A standing instruction describing the format in prose
- **B.** A Skill that carries the repeatable formatting procedure
- **C.** A document in the knowledge base
- **D.** A Memory entry

<details>
<summary>Explanation</summary>

A repeatable multi-step procedure is a Skill; instructions govern behavior and the knowledge base holds facts.

</details>

## Question 2

An equity analyst covers two competing retailers, Retailer A and Seller B, and must ensure each company's confidential modeling assumptions never surface in work on the other. What is the correct setup?
- **A.** A single Project covering both companies, separated by careful prompting in each chat
- **B.** A separate Project for each company, each with its own scoped Memory holding that company's assumptions
- **C.** Turning Memory off entirely so nothing is retained for either company
- **D.** A different model tier for each company's analysis

<details>
<summary>Explanation</summary>

A separate Project per company, each with its own scoped Memory, keeps Retailer A's and Seller B's assumptions isolated. A single shared Project risks bleed no matter how careful the prompting; turning Memory off sacrifices the continuity that makes Projects useful; and the model tier has no effect on isolation.

</details>

## Question 3

A user expects a mail connector to send emails on their behalf, but it only searches and reads. What is the most accurate understanding?
- **A.** The connector is broken and should be reported as a bug
- **B.** Each connector has a defined capability boundary; sending is outside this one's scope
- **C.** A more capable model would enable sending
- **D.** The connector needs to be re-added through the public directory

<details>
<summary>Explanation</summary>

The behavior is a defined capability boundary, not a defect; knowing the edge prevents misrouted reports.

</details>

## Question 4

A Project produces meeting-summary notes. Which standing instruction is most likely to actually change the output?
- **A.** "Capture the meeting clearly and thoroughly."
- **B.** "Write up the notes nicely."
- **C.** "List each decision as its own bullet; record every action item as owner plus due date; flag any unassigned action as 'owner TBD'."
- **D.** "Summarize each meeting as best you can."

<details>
<summary>Explanation</summary>

Only option C is precise and testable; it names the exact structure (one bullet per decision, owner plus due date per action, an explicit flag for unassigned items), so two people would read it the same way. A, B, and D are vague aspirations that give Claude nothing concrete to act on, so they silently fail.

</details>

## Question 5

A recurring monthly-report Project has started producing subtly outdated figures, with no error message. Here is its current setup:

• Standing instruction: "Format every report using the Q2 FY25 template and cite the FY25 targets."
• Knowledge base: Brand_Guide_v4.pdf; FY26_Targets.xlsx; Report_Template_FY26.docx
• Memory: "Reporting period is FY25; quarterly targets are in the FY25 plan."

The current reporting period is now FY26. Which element is driving the drift, and what is the corrective?
- **A.** The knowledge base: remove Brand_Guide_v4.pdf, which is unrelated to the figures.
- **B.** The standing instruction and the Memory entry: both still pin the report to the FY25 template and FY25 targets, while the knowledge base already holds the FY26 versions; update both to FY26.
- **C.** The report template: delete the FY26 template so Claude stops mixing versions.
- **D.** Nothing in the setup; subtle drift with no error means the model tier is too low.

<details>
<summary>Explanation</summary>

The knowledge base is already current (the FY26 files are present). The drift comes from the standing instruction and the Memory entry, which still direct Claude to the FY25 template and targets, so Claude faithfully follows stale configuration. The corrective is to update the instruction text and the Memory entry to FY26 to match the knowledge base. This is evaluation: judging a setup, not recalling a first move.

</details>

---

[← Previous](../05-maintaining-configurations/s05-maintaining-configurations.md) · [Course index](../README.md) · [Next →](../06-module-5-quiz/s07-key-takeaways.md)
