# 36/40 · Chapter 08 · HEADLESS, BARE AND AUTOMATED VERIFICATION

Target image filename: images/ch08-05-headless-bare-and-automated-verification.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels over a two-axis -p/--bare comparison. Lower runtime-choice table and CI gate pipeline. Highlight the no-hooks consequence in ochre.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 08 RECAP | 05/05
HEADLESS, BARE AND AUTOMATED VERIFICATION

1 · TWO INDEPENDENT OPTIONS
-p runs non-interactively. --bare reduces automatic discovery and loading. They can be combined; bare remains agentic and is not inherently read-only.
2 · BARE-MODE CONSEQUENCES
Normal project instructions, memory and skills are not automatically discovered. Supported explicit configuration can supply components. Permission rules still apply. Hooks do not run; preserve indispensable checks through a suitable runtime.
3 · SELECT THE RUNTIME
Interactive CLI: supervised development.
Headless CLI: scripts and CI.
Agent SDK: an agent embedded in a product.
GitHub Actions: repository events.
Scheduled execution: recurring work.
Managed review: Pull Request findings.
4 · VERIFY AUTOMATION
Configure credentials, tools, budgets and timeouts. Check exit status, errors, output schema and semantics. For direct API bare runs, provision the required API authentication securely.
RELEASE CONTROLS
Instructions → Procedure → Local checks → Independent review → CI → Branch protection
REMEMBER
--allowedTools pre-approval alone does not deny every other operation. Verify version-specific flags and actual privileges.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 6706–6904.
Place this image in the Chapter 8 recap group, in position 5/5, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 16. Headless Mode (-p) and Bare Mode (--bare)

-p (Print Mode) controls HOW you interact: runs a prompt without interactive chat, prints output and ends the run according to runtime rules. --bare controls WHAT is automatically discovered/loaded: it reduces implicit configuration. These are different, combinable dimensions.

![](assets/en/chapter-08/image18.png)

| Component | claude -p | claude --bare -p |
| --- | --- | --- |
| Agent Loop / basic tools | Yes | Yes |
| CLAUDE.md / Auto Memory | Normal discovery | No auto-discovery |
| Skills / custom commands / agents | Normal discovery | No auto-discovery |
| MCP / Plugins | Normal discovery | Supported explicit configuration only |
| Hooks | If configured | Not executed |
| Settings and Permission Rules | Yes | Yes |

### Three IRIS examples

```
# A: reuse configured project and MCP
claude -p "Analyze slow SQL queries"
# B: summarize logs with minimal configuration
cat errors.log | claude --bare -p "Summarize errors"
# C: explicitly connect only the needed MCP server
claude --bare -p --mcp-config iris-mcp.json \
  "Analyze application errors"
claude --bare -p --append-system-prompt-file instructions.md \
  "Analyze application errors"
```

The tool remains agentic: bare is not simply Messages API and is not read-only. Explicitly restrict tools and credentials. Its benefit is reduced startup, implicit dependencies and context; it is not a cost or security guarantee.

-p = non-interactive; --bare = minimal. Combine them for a minimal non-interactive run.

PRACTICAL EXTENSION

## 17. Bare Mode: operational details and risks

Practical, version-sensitive extension. The documentation distinguishes automatic discovery from settings: bare still reads Permission Rules. You can supply MCP via --mcp-config, instructions via --append-system-prompt-file, agents via --agents and Plugins via --plugin-dir. Skills from explicitly added directories have special rules; do not assume normal discovery is present.

### Two decisive consequences

Hooks do not run in Bare Mode, even when supplied through explicit settings or plugins. If a check depends on a PreToolUse Hook, do not use bare for that run. For the Anthropic API, bare does not use subscription login: configure ANTHROPIC_API_KEY or an explicit apiKeyHelper, without embedding a key in code. Other providers follow their own credential mechanisms.

```
# Example: use a securely provisioned API key
claude --bare -p "Summarize README.md" --allowedTools "Read"
```

--allowedTools pre-approves tools: do not treat it alone as a deny-all for other tools. For a truly restricted run, configure permission modes/rules and actual privileges. Recent documentation also describes limitations on background tasks and system reminders. Normal -p does not display the workspace trust dialog: assess trust in the repository and components.

### Script-friendly output

```
claude -p "Analyze application errors" --output-format json
```

Check exit status, timeouts, errors, schema and semantic correctness. If an application schema is required, use the version's supported structured output option and validate it. Valid JSON does not prove truth.

Do not remove an indispensable control for faster startup. Check the version with claude --help and the documentation.

CORE CONCEPTS

## 18. Choosing an automation runtime

Claude Code can be interactive (claude), invoked from a script (-p), minimally configured (--bare), or embedded through the Agent SDK. The architectural criterion is who owns the process, where it runs and what triggers it.

![](assets/en/chapter-08/image19.png)

| Solution | When to use it |
| --- | --- |
| Interactive CLI | Supervised development |
| Headless CLI | Bash/Python script or CI runner |
| Agent SDK | Agent embedded in a product |
| GitHub Actions | Repository events and custom workflows |
| Scheduled Tasks / Routines | Recurring or supported event-triggered execution |
| Managed Code Review | Findings on a Pull Request |

SDK example: a web app allows a technician to analyze interoperability errors and propose fixes. Messages API requires orchestrating tools, messages and iterations; Agent SDK provides the loop and context management. The application remains responsible for authorization, budgets, recovery, verification and governance.

Scheduled Task example: a report every morning on errors from the past 24 hours. GitHub Action example: Issue → analysis → patch → tests → PR. Configure repository, triggers, connectors, credentials, turn limits and timeouts.

The SDK reduces the work of implementing the loop, not architectural responsibility.

CORE CONCEPTS

## 19. Code Review, CI and independent verification

In the Managed Code Review service described by the handbook, findings are posted on a PR without automatically applying fixes or blocking the merge. Example:

```
Pull Request #42 | Severity: High
The new endpoint does not validate the caller's access
 to the patient. Location: src/api/patients.py
```

| Managed Code Review | GitHub Action | CI Gate |
| --- | --- | --- |
| Finds issues | Custom workflow | Enforces a condition |
| Posts findings | Can edit code | Can block merge |
| Supports review | Automates | Required status checks |

### Trust, but verify

User: “Fix the payment service. All tests must pass.” Initially 100 tests, 5 failing. Two apparently perfect outcomes:

![](assets/en/chapter-08/image20.png)

Inspect git diff, scope alignment, the number and meaning of tests, unexpected changes and actual outputs. A fresh-context reviewer receives requirements, diff and results without necessarily inheriting the author's justifications. It can detect issues the author rationalized; it does not replace tests.

![](assets/en/chapter-08/image21.png)

Claimed success ≠ demonstrated success. Required checks and branch protection prevent noncompliant merges.

CORE CONCEPTS

## 20. Integrated example: automated IRIS diagnosis

An agent reads IRIS Production errors, deduplicates them, identifies responsible code, proposes a patch and opens a reviewable PR. Value comes from linking observed errors, code and evidence, not merely running a model periodically.

![](assets/en/chapter-08/image22.png)

| Component | Responsibility |
| --- | --- |
| CLAUDE.md | ObjectScript conventions and architecture |
| MCP + read-only credentials | IRIS logs; prevent production writes |
| Skill | Diagnosis and verification procedure |
| Hooks + Permissions | Intercept and control actions |
| Worktree | Separate code edits |
| Action / Scheduled Task | Trigger and bounded runner |
| CI + Human Review | Required tests, review and merge |

If an external side effect occurred, verify the state and apply appropriate recovery. If context is compacted, reinject decisions and pending checks. If results are uncertain, escalate to a human rather than claiming an unverified fix.

Autonomy for exploratory work; external controls for critical properties.

CORE CONCEPTS

## 21. Decision matrix and checkpoint

| Scenario | Preferred choice |
| --- | --- |
| Conventions not followed | More specific CLAUDE.md |
| Long occasional procedures | Skills / Progressive Disclosure |
| Block before execution | PreToolUse + effective controls |
| Format after an edit | PostToolUse |
| Finish only after verification | Stop Hook + evidence |
| Restore context after compact | SessionStart / explicit state |
| Distribute components | Plugin |
| Plan before editing | Plan Mode |
| No prompts, preserve restrictions | Don’t Ask / rules |
| Prevent DB writes or pushes to main | DB permissions / branch protection |
| Isolate parallel directories | Git Worktrees |
| Embed agent into a product | Agent SDK |
| Invoke from script | Headless CLI (-p) |
| Reduce implicit configuration | --bare, if compatible with controls |
| Automate Git events | GitHub Actions |
| Block merge when tests fail | Required CI checks |
| Reduce self-evaluation bias | Fresh Context Review |

### Handbook checkpoint (p. 37)

You want to prevent direct pushes to main and success claims without tests. Is CLAUDE.md enough? No. Use instructions for Git conventions, PreToolUse to intercept, branch protection to apply the limit to all actors, a Verification Skill for procedure, Stop to check completion, a CI gate to block merging, and Code Review to verify that tests remain meaningful.

The architect identifies the cause of the problem and assigns controls to the correct layer.

REFERENCES

## 22. References, limits and final model

![](assets/en/chapter-08/image1.png)

### Remember

CLAUDE.md guides, Skills load procedures, Hooks respond to events, Plugins distribute components. Permissions and sandboxes restrict actions and resources; verification demonstrates properties. Rewind restores part of state, not external side effects. Worktrees isolate working directories, not merge correctness. -p changes interaction, --bare reduces discovery.

### Sources and scope

Primary source: Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, chapter 8, pp. 33–37 (infographic on p. 34), and the study conversation clarifications for this chapter. Compaction and Prompt Caching also refer back to chapter 7. “Core” and “extra” priorities are pedagogical, not a certification of the Professional exam blueprint.

Official documentation consulted on December 4, 2026 for version-sensitive details:

• https://code.claude.com/docs/en/how-claude-code-works

• https://code.claude.com/docs/en/settings

• https://code.claude.com/docs/en/permissions

• https://code.claude.com/docs/en/hooks

• https://code.claude.com/docs/en/checkpointing

• https://code.claude.com/docs/en/worktrees

• https://code.claude.com/docs/en/headless

Original examples and diagrams reconstructed from the chat explanations. They are not product screenshots; the CLI was not executed on a real repository. Version details and managed modes can vary: verify before implementation.

FOUNDATIONS / 09

</source-material>
