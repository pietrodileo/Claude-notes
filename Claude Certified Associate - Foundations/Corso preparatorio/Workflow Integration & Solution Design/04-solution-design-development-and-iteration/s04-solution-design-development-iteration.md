# Solution Design, Development & Iteration

*Module 4 · Screen 04 of 10*

Claude is a design collaborator, not a vending machine. The value shows up in an explicit loop: ideate, prototype, gather feedback, refine.

Treating it as a loop, and keeping the design context stable across iterations, is what produces a solution rather than a pile of one-off drafts.

## The iteration loop

Ideation produces options; a prototype makes one concrete; feedback exposes what is wrong; refinement fixes it; and the loop repeats until the solution holds. Running this inside a Project keeps the context, constraints, and prior decisions stable, so each iteration builds on the last instead of restarting.

## Worked example: an internal process tool

### Three iterations, no code written

A business analytics team needed a small internal tool to track and visualize a maintained set of metrics. Rather than commission a build, they had Claude produce it as a web artifact and iterated by asking.

**Workflow:** Build → Filter & totals → Color & print

### Cycle 1 · Build

"Build a simple dashboard artifact that shows these five metrics from the attached data, with a chart for each." Claude produces a working artifact.

### Cycle 2 · Filter & totals

"Add a filter by region and a summary row at the top with the totals." The team refines by describing the change, not by coding it.

### Cycle 3 · Color & print

"The month-over-month deltas should be color-coded, green for improvement, and the layout should print cleanly." Three cycles, no code written by the team.

## Knowing when to escalate

The artifact worked because it served a small team's internal need. When a solution becomes a system others depend on, with uptime, security, or integration requirements, it has outgrown Associate scope and belongs with Developer or Architect expertise.

That dependency is the escalation signal: the moment people rely on it as infrastructure, the build is no longer a prompt-and-iterate exercise.

---

[← Previous](../03-research-planning-and-process-optimization/s03-research-planning-process-optimization.md) · [Course index](../README.md) · [Next →](../05-delegation-mapping/s05-delegation-mapping-redesigning-workflows-with-claude-inside.md)
