# Iterating Prompts to Improve Output

*Module 2 · Screen 06 of 12*

A first draft from Claude rarely lands perfectly. The skill is not rewriting the whole prompt when output disappoints. It is reading the output to diagnose which component fell short, then fixing that one thing.

## Output deficiencies are prompt diagnostics

Each kind of disappointment points back to a specific component:

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Output is generic or off-base | The context was thin | Add the background Claude could not infer |
| Output answered the wrong question | The task verb was ambiguous | Sharpen the instruction |
| Output is the wrong length, tone, or shape | A constraint or the format was missing | Add it |
| Output is close but misses on one section | | Iterate on that section only; do not discard a draft that is mostly right |

## Targeted revision, not wholesale rewriting

When you rewrite the entire prompt, you lose the parts that worked and you cannot tell which change fixed the problem. Change the one component the output told you to change, resend, and compare. The same diagnostic discipline applies to troubleshooting any underperforming workflow, covered in depth in Module 7.

## A live iteration cycle

Watch the diagnose-and-fix loop run on one deliberately weak prompt.

### Round 1 prompt

"Write a follow-up email to the client about the delayed deliverable."

### Round 1 output

A generic, slightly defensive three-paragraph email that does not say when the deliverable will arrive or why it slipped. **Diagnosis:** the context is thin (no reason, no new date) and there is no tone constraint.

### Round 2 prompt

"Write a follow-up to the client about the two-day delay on the analytics deliverable. The cause was a data-quality issue we have now fixed; new delivery is Thursday. Tone: accountable, not over-apologetic. Keep it under 120 words."

### Round 2 output

A tight, accountable note with the cause, the new date, and a confident close. **Diagnosis:** strong; only the subject line is missing.

### Round 3 prompt

"Good. Add a subject line that signals resolution, not just delay."

Three rounds, each changing exactly the component the previous output exposed. No round threw away working text, and by round three the improvement was marginal, the signal to stop.

## Knowing when to stop

Iteration has converged when each additional round produces marginal change rather than improvement. At that point, further prompting yields less than a quick manual edit. Recognizing diminishing returns is part of the skill: the goal is a usable result, not a perfect prompt.

---

[← Previous](../03-task-decomposition/s05-decompose-a-parallel-case.md) · [Course index](../README.md) · [Next →](../05-adapting-strategy-by-task-type/s07-adapting-strategy-by-task-type.md)
