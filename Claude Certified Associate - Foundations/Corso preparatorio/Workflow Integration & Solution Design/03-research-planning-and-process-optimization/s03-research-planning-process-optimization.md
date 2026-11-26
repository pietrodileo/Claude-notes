# Research, Planning & Process Optimization

*Module 4 · Screen 03 of 10*

Planning work usually mixes two things Claude handles differently: synthesis, where it excels, and calculation, where it must be verified.

The strongest planning workflows pair Claude's synthesis with code-executed analysis, so the plan rests on numbers that were computed, not generated.

## Research and synthesis

Claude can synthesize across sources to develop a plan: gather the considerations, structure the options, and lay out the trade-offs. For current information that post-dates training, web search in chat covers quick lookups and Research supplies the deeper up-to-date inputs. The synthesis is useful, and it is where unverified claims can enter, so the verification discipline from Module 3 applies throughout.

## Code execution for verified analysis

When a plan depends on numbers, have Claude compute them. Upload the dataset and use code execution to run the calculations, produce trend charts, and process the files. A staffing plan built on a guessed utilization rate is a guess; one built on a code-executed analysis of the actual timesheet data is a plan.

## Worked example: a capacity plan

### The workflow

An operations lead is planning headcount for next quarter. The workflow: upload the last four quarters of ticket-volume data, use code execution to compute the trend and the per-analyst throughput, then have Claude synthesize a staffing recommendation from the verified figures.

### The prompt

"Using code execution on the attached ticket data, calculate quarterly volume growth and average tickets resolved per analyst. Then, from those figures, recommend the headcount needed to hold our current resolution time next quarter, and show the assumptions."

The recommendation is only as trustworthy as the figures under it. Because the figures came from code execution rather than prose, the plan can be defended line by line. Identifying which steps of a plan are built on a number is how you decide where AI insight impacts the answer.

## Where AI insight changes the plan

Not every step of a planning workflow benefits equally from Claude. The synthesis steps, where many considerations have to be weighed and structured, are where it adds the most. The judgment steps, where a person weighs risk appetite or political reality, stay human. A quick scan of a workflow for its synthesis-heavy steps tells you where to apply Claude and where to leave the call to a person.

For the capacity plan, Claude's leverage is in turning four quarters of data into a defensible recommendation; the decision to hire, against budget and hiring-freeze realities Claude cannot see, remains up to the operations lead.

---

[← Previous](../02-analyzing-requirements-and-use-cases/s02-analyzing-requirements-and-use-cases-with-claude.md) · [Course index](../README.md) · [Next →](../04-solution-design-development-and-iteration/s04-solution-design-development-iteration.md)
