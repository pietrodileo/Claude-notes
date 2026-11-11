# Exercise: Repair the Underperforming Prompt

*Module 2 · Screen 09 of 12*

This exercise puts the whole module together: a weak prompt, its disappointing output, and your job to diagnose what is missing and repair it using the component stack.

Below is a prompt, the output it produced, and the author's actual goal. Work in three steps: find the specification gaps, match each fix to the component it repairs, then assemble the repaired prompt. The ideal answer is revealed at the end.

### The weak prompt

"Summarize the customer feedback and tell me what to do."

### The output it produced

A generic five-bullet list of themes ("customers want faster support," "pricing is a concern") with vague advice ("consider improving response times"). Nothing tied to the actual data, no priorities, nothing actionable.

### The author's real goal

A product manager has 200 survey responses and needs the top three issues by frequency, each with a representative quote, ranked so she can decide what to fix this quarter.

### Stage 1 of 3 · Diagnose the gaps

Select every component the prompt is missing or under-specifies.
- [ ] Role
- [ ] Context
- [ ] Task (specificity)
- [ ] Constraints
- [ ] Output format

### Stage 2 of 3 · Match each fix to the component it repairs

Match each fragment to the component it satisfies. One fragment does not belong.
- You are a product analyst
- Attached are 200 customer survey responses
- Identify the three most frequently raised issues, ranked by how many responses mention each
- For each issue include one representative verbatim quote and the approximate share of responses it appears in; use code execution to count accurately rather than estimating
- Format as a ranked list, most frequent first
- Make the summary sound professional and polished

**Role**: …

**Context**: …

**Task**: …

**Constraints**: …

**Output format**: …

**Does not belong**: …

### Stage 3 of 3 · Assemble the repaired prompt

Order the five fragments into a clean prompt sequence.

**Your repaired prompt:** …

<details>
<summary>Model answer</summary>

"You are a product analyst (role). Attached are 200 customer survey responses (context). Identify the three most frequently raised issues (task), ranked by how many responses mention each, and for each issue include one representative verbatim quote and the approximate share of responses it appears in (constraints). Use code execution to count accurately rather than estimating. Format as a ranked list, most frequent first (output format)."

**Documented improvements**
- Added role and context so the analysis is grounded in the actual responses
- Replaced the vague task with a specific, ranked, countable instruction
- Added constraints (representative quote, share of responses) that make the output actionable
- Specified code execution so the frequency counts are verified, not guessed
- Specified the output format so the result is decision-ready

</details>

---

[← Previous](../05-adapting-strategy-by-task-type/s08-checkpoint-diagnose-the-prompts.md) · [Course index](../README.md) · [Next →](../07-module-2-quiz/s10-module-2-quiz-prompting-foundations.md)
