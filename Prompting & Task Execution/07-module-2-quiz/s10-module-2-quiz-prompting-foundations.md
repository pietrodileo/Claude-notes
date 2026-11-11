# Module 2 Quiz: Prompting Foundations

*Module 2 · Screen 10 of 12*

Five scenario-style questions. Each presents a situation; select the response that best applies the module's prompting framework. Approximately five minutes.

## Question 1

A marketer's prompt, "Write a post about our new feature," produces generic copy. Which single change will most improve the result?
- **A.** Ask Claude to try harder and be more creative
- **B.** Add context (audience, channel, the feature's key benefit) and the output format
- **C.** Switch to a more capable model and resend the same prompt
- **D.** Run the same prompt several times and pick the best output

<details>
<summary>Explanation</summary>

Generic output signals a context gap; adding audience, channel, benefit, and format is the targeted fix. A more capable model does not solve under-specification.

</details>

## Question 2

An analyst needs Claude to evaluate five suppliers against a requirements document and recommend one. Which approach produces the most reliable result?
- **A.** Ask for the evaluation and recommendation in a single prompt
- **B.** Decompose into derive-criteria, score-each, identify trade-offs, then recommend
- **C.** Ask Claude to recommend first, then justify the choice afterward
- **D.** Run five separate conversations, one per supplier, with no shared criteria

<details>
<summary>Explanation</summary>

A multi-stage evaluation decomposes into ordered steps with checkable intermediate results. Recommending first inverts the reasoning; isolated, per-supplier conversations lose shared criteria.

</details>

## Question 3

A drafted memo came back accurate but far too long and too formal for its audience. What is the most efficient next step?
- **A.** Rewrite the entire prompt from scratch
- **B.** Switch models and regenerate
- **C.** Adjust the constraint and format components (length and tone) and resend
- **D.** Manually cut the memo down and abandon the prompt

<details>
<summary>Explanation</summary>

The output diagnoses the failing components, length (constraint) and tone, so revise those and resend rather than rewriting or switching models.

</details>

## Question 4

A team wants the widest possible range of campaign concepts before narrowing. How should the prompt be calibrated?
- **A.** Apply tight constraints on length, format, and terminology up front
- **B.** Give the goal and a few guardrails, then ask for volume and range before filtering
- **C.** Request a single best idea to save time
- **D.** Specify the exact creative direction so Claude stays on message

<details>
<summary>Explanation</summary>

Brainstorming rewards latitude. Tight up-front constraints suppress the range the team wants; filter after generating.

</details>

## Question 5

A prompt asks Claude to "calculate the average deal size and summarize the trend." The summary is fine, but the average looks off. What is the best fix?
- **A.** Trust the number; Claude is usually right on arithmetic
- **B.** Add a constraint to use code execution for the calculation, so the figure is verified
- **C.** Ask Claude to recompute the average three times and average those
- **D.** Remove the calculation from the prompt entirely

<details>
<summary>Explanation</summary>

A suspect calculation is a verification problem. Code execution returns a computed result rather than a probable one.

</details>

---

[← Previous](../06-exercise-repair-the-prompt/s09-exercise-repair-the-underperforming-prompt.md) · [Course index](../README.md) · [Next →](../07-module-2-quiz/s11-key-takeaways.md)
