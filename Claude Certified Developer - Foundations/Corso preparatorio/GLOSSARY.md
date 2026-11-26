# Glossario dei tooltip

[← Indice del corso](README.md)

Definizioni originali in inglese estratte dagli attributi dei termini evidenziati. I glossari completi dei moduli sono conservati nelle rispettive lezioni.

## accelerator

A working solution packaged so the next engagement configures it rather than rebuilding it. Customer-specific parts are exposed as documented parameters, the assumptions are written down, and an eval is bundled to prove the asset still works in a new context.

[M5 · S01](Accelerators%20%26%20IP%20Contribution/01-module-introduction/s01-what-you-will-be-able-to-do-by-the-end.md)

## AsyncAnthropic

The async client exposed by the Python SDK. Uses non-blocking async/await to make API calls without tying up your application thread while the request returns in real time.

[M1 · S05](MSO%20Foundations/05-technical-substrate/s05-the-technical-substrate-sdks-rest-streaming-async.md)

## Claude Cookbook

A GitHub repository of focused reference implementations, designed for self-contained single- or multi-pattern implementations demonstrated clearly and working end to end.

[M5 · S05](Accelerators%20%26%20IP%20Contribution/03-contributing-back/s05-moving-an-asset-from-private-reuse-into-shared-infrastructure-a-maintainer-accepts.md)

## Data residency

A rule that a customer's data must be processed in a specific country or region.

[M5 · S11](Accelerators%20%26%20IP%20Contribution/06-comparing-platforms/s11-comparing-platforms-on-latency-compliance-and-cost-so-the-choice-survives-review.md)

## deployment platform

Where a Claude workload runs. The six are: the first-party Claude API, Claude Platform on AWS, Claude in Amazon Bedrock, Claude on Amazon Bedrock (legacy), Google Vertex AI, and third-party platforms. The same model can differ by platform on identity, data residency, latency, and cost.

[M5 · S08](Accelerators%20%26%20IP%20Contribution/05-deployment-versioning/s08-choosing-where-a-claude-workload-runs-and-versioning-what-ships.md)

## eval

A set of input cases, expected behaviors, and grades that defines what a feature must do before it ships. Running an eval produces a score on a holdout set, which turns 'done' from a judgment call into a number you can track as you change the prompt, tools, or model.

[M4 · S02](Production%20Engineering%2C%20Evals%20%26%20Security/02-evals-judges/s02-defining-done-before-you-ship-evals-and-a-calibrated-judge.md)

## eval with a model-graded judge

An evaluation that uses a model to judge whether a response's meaning meets a rubric, used when you need to judge meaning rather than structure.

[M1 · S02](MSO%20Foundations/02-how-llms-behave/s02-how-llms-behave-tokens-context-sampling-non-determinism.md)

## Hook

A command bound to a lifecycle event in Claude Code's execution. Unlike CLAUDE.md instructions, hooks run deterministically regardless of what the model decides.

[M3 · S05](Claude%20Code%2C%20MCP%20%26%20Integration/03-durable-project-context/s05-durable-project-context-with-claude-md-rules-files-hooks-and-subagents.md)

## integration test

A test that exercises the seam where two components hand off, such as retrieval output passed into a model call. It catches the silent failures that unit and functional tests miss, because each component can pass alone while the handoff between them is wrong.

[M4 · S05](Production%20Engineering%2C%20Evals%20%26%20Security/03-testing-tracing/s05-testing-and-tracing.md)

## Message Batches API

A separate pattern for bulk offline workloads: submit a large set of requests in one call, receive an identifier, and poll for completion. Can take up to 24 hours and runs at a lower per-token cost.

[M1 · S05](MSO%20Foundations/05-technical-substrate/s05-the-technical-substrate-sdks-rest-streaming-async.md)

## Model Context Protocol, MCP

A standardized communication layer that moves tool definitions and execution out of your application code and into dedicated servers.

[M2 · S07](Production-Grade%20Prompting%2C%20Agents%20%26%20Tool%20Use/04-tool-use-and-schema-design/s07-tool-schemas-claude-selects-correctly-definition-loop-and-calling-patterns.md)

## Model Context Protocol, or MCP

An open communication layer that allows an MCP client such as Claude Code to connect to an MCP server that exposes tools, resources, and prompts.

[M3 · S12](Claude%20Code%2C%20MCP%20%26%20Integration/05-mcp-servers/s12-building-and-configuring-an-mcp-server-transport-scope-and-the-github-server.md)

## orchestrator-worker pattern

A multi-agent shape where a lead agent plans a task, spawns subagents that work in parallel each with its own context and compiles their results. It helps on broad tasks that split into independent parts, at roughly fifteen times the token cost of a single chat in Anthropic's reported case.

[M4 · S11](Production%20Engineering%2C%20Evals%20%26%20Security/05-cost-orchestration/s11-keeping-cost-latency-and-reliability-in-budget-across-agents.md)

## plan mode

Plan mode holds Claude Code in the explore phase, blocking all file edits and shell commands until you release it.

[M3 · S02](Claude%20Code%2C%20MCP%20%26%20Integration/02-permission-modes-human-gates/s02-claude-code-agent-loop-permission-modes-settings-and-where-a-human-gate-goes.md)

## plugin

A versioned bundle of Claude Code components (skills, hooks, subagents, and MCP server configurations) distributed through a marketplace.

[M3 · S08](Claude%20Code%2C%20MCP%20%26%20Integration/04-packaging-workflows/s08-packaging-a-workflow-as-a-plugin-skills-custom-commands-and-marketplace-install.md)

## Prompt caching

Stores the processing work done on a stable prefix of your request so a follow-up request can reuse it instead of reprocessing the same tokens.

[M3 · S12](Claude%20Code%2C%20MCP%20%26%20Integration/05-mcp-servers/s12-building-and-configuring-an-mcp-server-transport-scope-and-the-github-server.md)

## prompt injection

An attack where instructions hidden inside content the agent fetches are treated as commands, because the model reads its whole context as one stream with no built-in boundary between trusted instructions and untrusted data. The defense is to treat fetched content as data and enforce the action boundary outside the prompt.

[M4 · S14](Production%20Engineering%2C%20Evals%20%26%20Security/06-security/s14-securing-the-integration-against-untrusted-input-and-a-regulated-review.md)

## retriable

The first distinction for any production failure. A retriable error, such as a rate limit or overload, is likely to succeed on a later attempt and gets backoff. A terminal error, such as a bad request, will fail again identically and should fail fast instead of wasting the retry budget.

[M4 · S08](Production%20Engineering%2C%20Evals%20%26%20Security/04-failure-handling-model-selection/s08-surviving-production-failure-tool-errors.md)

## Retrieval-augmented generation

The pattern that stores material outside the context window, finds the parts most relevant to the current request, and supplies only those parts to the model at request time.

[M3 · S12](Claude%20Code%2C%20MCP%20%26%20Integration/05-mcp-servers/s12-building-and-configuring-an-mcp-server-transport-scope-and-the-github-server.md)

## rules instruction files

A file that scopes guidance to a specific path or condition in Claude Code, instead of loading into every session unconditionally.

[M3 · S05](Claude%20Code%2C%20MCP%20%26%20Integration/03-durable-project-context/s05-durable-project-context-with-claude-md-rules-files-hooks-and-subagents.md)

## Skill

A reusable markdown file that teaches Claude how to handle a specific kind of task once, loaded automatically when a request matches its description.

[M2 · S19](Production-Grade%20Prompting%2C%20Agents%20%26%20Tool%20Use/08-agent-memory/s19-choosing-the-right-scope-for-state-that-survives-sessions.md)

## skill

A portable Markdown file (SKILL.md) placed in .claude/skills; front matter identifies when it applies, and the body holds the steps.

[M3 · S08](Claude%20Code%2C%20MCP%20%26%20Integration/04-packaging-workflows/s08-packaging-a-workflow-as-a-plugin-skills-custom-commands-and-marketplace-install.md)

## structured outputs

Constrained decoding: as Claude generates each token, the API only allows tokens that keep the output valid against your schema, so a response that violates the schema cannot be produced in the first place.

[M2 · S02](Production-Grade%20Prompting%2C%20Agents%20%26%20Tool%20Use/02-prompting-craft/s02-system-prompts-xml-few-shot-and-output-constraints.md)

## subagent

A specialized assistant that Claude Code can delegate tasks to; it runs in its own separate context and returns only its output, without inheriting the main session's history.

[M3 · S05](Claude%20Code%2C%20MCP%20%26%20Integration/03-durable-project-context/s05-durable-project-context-with-claude-md-rules-files-hooks-and-subagents.md)

## temperature

A setting that shapes the probability distribution the model samples from. A lower temperature concentrates probability on the most likely tokens and makes output more repeatable; a higher temperature spreads it out and makes output more varied.

[M1 · S02](MSO%20Foundations/02-how-llms-behave/s02-how-llms-behave-tokens-context-sampling-non-determinism.md)

## thinking block

Claude's internal reasoning, visible only when extended thinking is enabled. Must be passed back to the API unchanged on subsequent turns.

[M2 · S05](Production-Grade%20Prompting%2C%20Agents%20%26%20Tool%20Use/03-extended-thinking/s05-extended-thinking-turning-reasoning-on-calibrating-effort-and-reading-it-back-correctly.md)

## trust boundary

The seam where data or instructions move from one deployment environment to another in a multi-component app. Content fetched by one component is untrusted when it reaches the next, so the receiving component treats it as data, not instructions.

[M5 · S14](Accelerators%20%26%20IP%20Contribution/07-trust-boundaries/s14-coordinating-several-claude-deployments-with-the-trust-boundaries-holding-under-review.md)
