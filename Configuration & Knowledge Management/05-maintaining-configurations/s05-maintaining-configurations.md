# Maintaining Configurations

*Module 5 · Screen 05 of 8*

Configurations are living assets. Instructions, knowledge, Skills, and Memory all drift toward stale, and stale configuration degrades output quietly, with no error to alert you. Scheduling maintenance is how you catch decay before it reaches a deliverable.

## Review cadence

Set a recurring review for each active Project: do the standing instructions still match the current process, is the knowledge base free of superseded documents, are the right Skills enabled? A monthly pass for active Projects catches most drift. The signal that you waited too long is output quality slipping for no visible reason.

## Skills versioning

Skills update over time. Anthropic-built and organization-provisioned Skills update automatically; your own custom-uploaded Skills change only when you re-upload them. Watch for a misconfigured or out-of-date Skill degrading output. A Skill that silently produces a slightly off format every run is a maintenance problem, not a prompting problem.

## Memory lifecycle

Treat Memory like a working file. Review it periodically, edit or delete entries that have gone stale, and export it as a backup before a major change. When a Project's Memory has accumulated enough outdated context to mislead, a full reset is the right call. The accuracy of what is stored matters more than the volume.

Configuration is also additive: when Claude has not automatically captured a fact that matters: a constraint, a preference, a piece of background, add it explicitly to standing instructions or Memory rather than re-supplying it each session.

## Worked example: auditing a degraded setup

### A recurring report Project starts producing subtly wrong output

The maintenance checklist finds the causes: a standing instruction still references a metric the team renamed last quarter, the knowledge base holds two versions of the template, and a Memory entry records a stakeholder who has left.

The fix is maintenance, not a new prompt: update the instruction, remove the old template, delete the stale Memory entry. Output returns to standard without changing how anyone prompts.

---

[← Previous](../04-system-level-instructions-that-stick/s04-system-level-instructions-that-stick.md) · [Course index](../README.md) · [Next →](../06-module-5-quiz/s06-module-5-quiz.md)
