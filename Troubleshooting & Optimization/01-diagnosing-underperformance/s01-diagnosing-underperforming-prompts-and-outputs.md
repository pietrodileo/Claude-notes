# Diagnosing Underperforming Prompts and Outputs

*Module 7 · Screen 01 of 6*

When an output disappoints, most people do one of two unproductive things: give up and conclude "Claude can't do this," or thrash, changing random things until something works. Diagnostic skill replaces both with a sequence. Underperformance has findable root causes, and running the sequence usually turns a dead end into a five-minute fix.

## By the end of this module, you will be able to:

1. Diagnose why a prompt or output is underperforming and trace it to its root cause: under-specification, context overload, the wrong feature or model, or stale configuration.

2. Adjust your approach based on the output you get, turning recurring corrections into fixes that persist instead of repeating the same manual work.

3. Optimize a workflow for efficiency by promoting shared context, format, and verification steps into Projects, Skills, and standing instructions.

## Common failure patterns and their root causes

The four produce similar-looking bad output, so read the symptom timing for which one you are in.

### Under-specification

Under-specification. The prompt left out context, constraints, or the format. The most common cause, and the cheapest to fix: add what was missing.

### Context overload

Context overload. A long conversation has approached the context limit, and earlier content has been automatically summarized to make room; detail can compress, so early instructions lose force. The fix is a restart or a summary, not a better prompt.

### Wrong feature or model

Wrong feature or model. Asking for a calculation in prose instead of code execution, or a deep analysis from a model tier chosen for speed. The fix is the right tool, not more prompting.

### Stale configuration

Stale configuration. A standing instruction, knowledge source, or Skill has drifted out of date and is degrading output silently. The fix is maintenance, covered in Module 5.

The four patterns produce similar-looking bad output, so the skill is reading the symptom for which one you are in. Under-specification shows up from the very first response: the output was never right, because the prompt never carried what it needed. Context overload shows up partway through a good session: it started fine and degraded as the conversation grew. Wrong features show up as specific, repeatable error types: numbers that are subtly off (needs code execution) or shallow analysis on a task that needs depth (wrong model tier). Stale configuration shows up as "it used to work": the same setup that produced good output last month now does not, because something it depends on drifted. The timing and pattern: first response-wrong, degraded-over-time, specific-error-type, or used-to-work. Each points at a different fix.

## Isolating the cause

Before blaming the tool, locate the failure. Is it the prompt (specification), the context (window full or wrong material loaded), the feature choice (wrong entry point, model, or no code execution), or an expectation mismatch (the task was never one Claude could do well)? Naming which of the four it is points straight to the fix.

## A diagnostic sequence

Run these in order before concluding Claude cannot do the task:

1. Re-read the prompt against the five components: is anything under-specified?

2. Check the conversation length: is context overloaded and in need of a restart or summary?

3. Check the feature and model: is this a calculation that needs code execution, or a complex task on a speed-tier model?

4. Check the configuration: are the instructions, knowledge, and Skills current?

5. Only then question whether the task is a fit at all.

The sequence runs cheapest-fix-first on purpose. Re-reading the prompt costs seconds and resolves the most common failure, so it goes first. Restarting from a summary costs a little more effort, so it comes second. Switching features or model and checking configuration cost even more. Questioning whether the task fits at all is last because it is the most expensive conclusion, it ends the attempt and you should only reach it after the cheaper causes are ruled out. Most people invert this: they jump to "switch to the most capable model" or "this task is impossible" first, which is the expensive move that usually was not needed. Discipline here is resisting the urge to skip to step 5.

## Worked example: a failure gallery

### Four failures, four diagnoses

**"The summary keeps missing key points."** Diagnosis: under-specification. The prompt never said which points matter. Fix: name the criteria for 'key.'

**"It stopped following my format halfway through."** Diagnosis: context overload in a long session. Fix: restart from a summary, or persist the format to a standing instruction.

**"The numbers are subtly wrong."** Diagnosis: wrong feature. Fix: move the calculation to code execution.

**"It worked last month, now it's off."** Diagnosis: stale configuration. Fix: run the Module 5 maintenance checklist.

**"I asked it to predict next quarter's exact sales and the number was wrong."** Diagnosis: expectation mismatch. This is the step-5 case the sequence is built to reach only after the others. No prompt, restart, feature, or configuration change fixes it, because the task asks for something the tool cannot do, that is predict a future number with precision. The fix is to reshape the task into one that fits: ask for a range with stated assumptions, or a model of the drivers you can adjust. Recognizing a genuine mismatch is as much a skill as fixing a fixable failure, it stops you from burning time tuning a prompt for an output that was never available.

Run end to end, the sequence usually takes a minute or two and ends in one of two places: a specific, cheap fix (most of the time), or a confident, reasoned "this task needs reshaping" (occasionally). Either is a win, because both replace the two bad defaults with a decision you can explain. The habit of building is reaching for the sequence automatically the moment an output disappoints, before forming an opinion about whose fault it is.

### Disclaimer / Notice for Educational Content

We built this Associate course Module 7: Troubleshooting & Optimization to help you get real work done with Claude. Treat it as educational content. It doesn't constitute legal, financial, or other professional advice, so adapt what you learn to your own situation. Our products and services evolve quickly, so certain content may contain errors or be outdated; remember to verify on Anthropic's website or docs. Examples and scenarios used in the course are illustrative and often fictitious. If the course material mentions a company or product, it doesn't mean Anthropic endorses them, they endorse Anthropic, or that we're affiliated. Also note your use of Anthropic products and services is covered by our terms, policies and documentation; if anything in this course conflicts with them, they control.

---

[Course index](../README.md) · [Next →](../02-adjusting-approach-from-feedback/s02-adjusting-approach-from-feedback-and-results.md)
