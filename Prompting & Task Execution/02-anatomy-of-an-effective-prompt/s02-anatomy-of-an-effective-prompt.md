# Anatomy of an Effective Prompt

*Module 2 · Screen 02 of 12*

A strong prompt is built from components, and most weak prompts are missing one or more of them.

Naming the components turns prompting from guesswork into a checklist you can run before sending any non-trivial request.

## The component stack

Five components carry almost all the weight in a professional prompt.

### Role

Who you want Claude to be for this task: a financial analyst, an editor, a policy reviewer. Role sets the vocabulary, depth, and assumptions Claude brings.

### Context

The background Claude cannot know unless you provide it: the audience, the situation, prior decisions, the source material. This is the component professionals most often omit.

### Task

The specific action, stated as a clear instruction. "Summarize," "compare," "draft," "identify": one primary verb, stated unambiguously.

### Constraints

The boundaries: length, tone, what to include, what to leave out, what to avoid. Constraints are how you keep the output usable without heavy editing.

### Output format

The shape of the result: a table, a bulleted list, a three-paragraph memo, a draft email. Stating the format up front saves an iteration.

Not every prompt needs all five. A quick question needs a task and maybe a constraint. A client deliverable needs all five. The skill is noticing which components a given task requires.

## Description in practice

The Description competency is the habit of making each component explicit instead of assuming Claude will infer it. Unless you connect a source through a Connector, Claude cannot see your inbox, your org chart, or last week's meeting, and even with a connector, Claude sees only what you have allowed it to access. Anything that lives only in your head or outside a connected source is a context gap, and context gaps are the single most common reason a prompt underperforms for new users.

## Diagnosing a weak prompt

Hold a disappointing prompt against the component stack and the gap usually becomes obvious. Missing context produces generic output. An ambiguous task verb produces the wrong action. Absent constraints produce output that is the wrong length or tone. The components are also a diagnostic checklist, which is why Lesson 4 returns to them when output falls short.

---

[← Previous](../01-module-introduction/s01-prompting-task-execution.md) · [Course index](../README.md) · [Next →](../02-anatomy-of-an-effective-prompt/s03-a-worked-build.md)
