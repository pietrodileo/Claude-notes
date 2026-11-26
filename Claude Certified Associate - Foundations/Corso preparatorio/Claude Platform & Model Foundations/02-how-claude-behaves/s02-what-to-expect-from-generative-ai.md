# What to Expect from Generative AI

*Module 1 · Screen 02 of 14*

Before selecting entry points and models, there are five behavioral properties that apply to Claude regardless of which feature you use. Understanding them before building workflows with Claude prevents the most common sources of frustration and misaligned expectations.

## 1. Responses vary

Ask Claude the same question twice and you will get two different answers. Both may be useful, but neither should be viewed as the "one correct response." This is how generative AI works: outputs are produced using probability, as opposed to retrieved from a fixed database. Plan for variation in any workflow that depends on consistent outputs and build review into the process.

## 2. Confident tone is not a signal of accuracy

Claude writes with consistent fluency regardless of whether the answer is actually correct. A fabricated statistic reads with the same assurance as a verified one. Module 3 builds verification habits; without them, fluency signals nothing about accuracy.

## 3. Context is a budget

Every Claude conversation holds a working-memory limit. As a conversation approaches its limit, claude.ai automatically summarizes earlier messages so the session can continue (on paid plans with Code Execution enabled). Summaries compress detail, which is why instructions followed at the start of a two-hour session can lose force by the end. Lesson 6 covers the strategies for managing this: when to restart, when to summarize, when to persist.

## 4. Knowledge has a training boundary

Claude's training data has a cutoff date. Information after that date is outside Claude's reliable knowledge unless you connect a current source, turn on web search in chat, or use Research. This affects recent events, current regulations, and up-to-date market data. When relevance matters, verify or connect a source.

## 5. Configured procedures still produce varied outputs

A Skill set up to run the same procedure every time reduces output variance but does not eliminate it. Even a well-configured workflow produces different outputs each time it's run. Review stays in your workflow regardless of how carefully a Skill is built. Although configuration reduces variation, it does not remove the need to check the output.

---

[← Previous](../01-module-introduction/s01-overview.md) · [Course index](../README.md) · [Next →](../03-core-entry-points/s03-chat-projects-artifacts-research.md)
