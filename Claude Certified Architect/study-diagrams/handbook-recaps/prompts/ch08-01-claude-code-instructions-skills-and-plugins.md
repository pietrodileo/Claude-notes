# 32/40 · Chapter 08 · CLAUDE CODE INSTRUCTIONS, SKILLS AND PLUGINS

Target image filename: images/ch08-01-claude-code-instructions-skills-and-plugins.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four upper panels with runtime robot, CLAUDE.md document, scope folders and reusable skill recipe. Lower context-loading diagram. Mention plugins as packaged distribution in one callout.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 08 RECAP | 01/05
CLAUDE CODE INSTRUCTIONS, SKILLS AND PLUGINS

1 · AN AGENTIC RUNTIME
Claude Code combines a model, tools, context and an execution loop. It can inspect a repository, modify files, run checks and observe results under its configured controls.
2 · CLAUDE.md
Provide project conventions, architecture guidance and test commands. Instructions influence behavior; they do not grant permission or enforce an external security boundary.
3 · SCOPES AND IMPORTS
Instructions can apply at organizational, user or project scope. @path imports bring in referenced guidance. Check actual precedence, discovery and the repository's trustworthiness.
4 · SKILLS
Reusable procedures load through progressive disclosure when relevant. A skill can describe a Pull Request verification process without loading every detail into every session.
DISTRIBUTION NOTE
Plugins package components such as skills and integrations. Review the components that a run actually loads and trusts.
IRIS EXAMPLE
Develop a REST endpoint using project guidance, an appropriate verification procedure and real tests.
REMEMBER
Context guidance, reusable procedures, runtime permissions and independent verification serve distinct responsibilities.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 6222–6374.
Place this image in the Chapter 8 recap group, in position 1/5, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
# Claude Code: context, enforcement and automation

Chapter 8 • Foundations — expanded edition

This chapter replaces pages 33–37 of the Foundations handbook. Its central idea is that an agent can choose how to work autonomously, but guarantees come from the architecture around it.

### Study roadmap

01  Agent Loop and tools

02  CLAUDE.md and instruction scopes

03  Skills and Progressive Disclosure

04  Hooks: lifecycle, PreToolUse, PostToolUse, Stop, SessionStart

05  Permission Modes, isolation and Plugins

06  Long sessions: Compaction, Rewind, cache and goals

07  Worktrees: local files, branches, push, merge and Subagents

08  Automation: CLI, Bare Mode, SDK, CI/CD and review

09  Verification, complete architecture and decision matrix

### How to use this chapter

Core: architectural principles to master. Practical extension: CLI, Git and version-sensitive details, not represented as official exam objectives. IRIS, REST, HL7 and Git examples are illustrative; numerical results are simulated.

![](assets/en/chapter-08/image1.png)

Guidance ≠ enforcement ≠ authorization ≠ isolation ≠ verification.

CORE CONCEPTS

## 1. Claude Code as an agentic runtime

Claude Code provides a ready-made Agent Loop. It is not simply a model producing a string of code: it combines reading, searching, editing, shell commands and external tools, observes their results and adapts its path. The runtime mediates execution; the model proposes actions.

### Example: an IRIS REST endpoint

User: “Add GET /patients/{id} and make sure all tests still pass.” Claude searches existing controllers, reads database access classes, creates the endpoint, writes tests, runs pytest and fixes errors. No dedicated create_rest_endpoint tool is required: general tools can be composed.

![](assets/en/chapter-08/image2.png)

### Four complementary mechanisms

| Component | Purpose | Limitation |
| --- | --- | --- |
| CLAUDE.md | Recurring conventions | Does not enforce compliance |
| Skill | Specialized procedure | Must be selected and followed |
| Hook | Event-triggered action | Coverage and configuration |
| Plugin | Distributes components | Real code and privileges |

The number of tools does not define an agent: what matters is who chooses the next step. The model proposes; the runtime executes and controls.

CORE CONCEPTS

## 2. CLAUDE.md: instructions, not permissions

CLAUDE.md is an onboarding document for Claude: it describes conventions, architecture, test commands and recurring constraints. Keep rules short and verifiable; “follow best practices” is less useful than “put handlers in src/api/handlers”. If you prohibit something, specify an alternative.

### Project example

```
# Project instructions
## Architecture
- REST endpoints are located in src/api/handlers.
- Database access must use the repository layer.
- Do not execute SQL directly inside controllers.
## Testing
- Run unit tests using pytest.
- Every new endpoint requires integration tests.
- Do not remove existing tests to fix failures.
## Environments
- Use the SCRATCH namespace for development.
- Never modify production data.
```

User: “Implement an endpoint to retrieve appointments.” Conceptually Claude receives runtime instructions, CLAUDE.md, Read/Edit/Bash tools and the user's message. This is not a representation of the actual internal payload.

### Why it is not a security boundary

Writing “Never execute DELETE statements” does not technically prevent a DELETE. If the SQL tool has write credentials, the operation may still be attempted. Prevent it using read-only credentials, Permission Rules, appropriate Hooks and MCP server-side controls.

Model instructions ≠ permissions enforced by the system.

CORE CONCEPTS

## 3. Instruction scopes and imports

Instructions can have different scopes: organization, user, project and local environment. Distinguish textual guidance from settings and managed policies: the former guide the model; the latter can impose actual restrictions. Instructions combine; do not assume a local note overrides organizational policy.

![](assets/en/chapter-08/image3.png)

### Organizational examples

| Scope | Example |
| --- | --- |
| User | ~/.claude/CLAUDE.md and settings.json |
| Project | CLAUDE.md, .claude/settings.json |
| Local | CLAUDE.local.md, .claude/settings.local.json |
| Organization | Instructions and managed settings |

Paths are local CLI examples, not an exhaustive discovery matrix. Shared settings can be versioned; local preferences should remain separate.

### @path imports

```
# Project instructions
@docs/architecture.md
@docs/testing.md
@docs/coding-standards.md
```

Imports organize content, but in the course mechanism they expand into context. Splitting 10,000 tokens into five imported files does not reduce the total to 2,000 tokens. For occasional procedures, Skills' Progressive Disclosure is more appropriate.

Keep CLAUDE.md short and recurring; put long specialized procedures in Skills.

CORE CONCEPTS

## 4. Skills and Progressive Disclosure

A Skill packages specialized instructions, procedures and resources. Fixing a documentation typo does not require loading a database migration procedure. Its description supports automatic selection; the user may also invoke a Skill explicitly, if configured to allow it.

![](assets/en/chapter-08/image4.png)

### Example: Pull Request verification

```
.claude/skills/verify-pr/
  SKILL.md
  scripts/run_checks.py
  references/review-checklist.md
---
name: verify-pr
description: Verify code changes before creating a pull request.
---
# Pull Request Verification
1. Inspect git diff and unrelated modifications.
2. Execute the test suite.
3. Verify existing tests were not weakened.
4. Report test results and remaining issues.
5. Read references/review-checklist.md if needed.
```

User: “Verify that the code is ready for a PR.” Claude identifies verify-pr, loads its procedure, runs git diff and pytest. Tool Result: 48 passed, 2 failed. Reply: “The PR is not ready: two tests fail.” Illustrative messages: Read(".claude/skills/verify-pr/SKILL.md") → Bash("git diff") → Bash("pytest") → Tool Result. A script can be deterministic, but the Skill alone does not guarantee invocation or compliance.

Skill = procedural knowledge on demand; Hook/CI = mandatory control for the covered event.

CORE CONCEPTS

</source-material>
