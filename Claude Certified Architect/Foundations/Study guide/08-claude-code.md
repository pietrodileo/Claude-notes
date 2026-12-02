# 8. Claude Code: context, enforcement, and automation

[← Architect guide](../../README.md) · [Decision matrix](../../DECISIONS.md) · [Sources](../../SOURCES.md)

[← Guide](README.md) · [Decision matrix →](DECISIONS.md)


**Illustrated study card:**

![Foundations study card 13: Separate Claude Code guidance and enforcement](../../study-diagrams/full-course/images/13-foundations-claude-code-controls.png)

## Four components, four different jobs

| Component | Purpose | Example | Limitation |
| --- | --- | --- | --- |
| `CLAUDE.md` | Recurring conventions and instructions. | Where new API handlers belong; test commands. | Model guidance, not enforcement. |
| Skill | Procedure and resources loaded when relevant. | Verify diffs, tests, and reports before a PR. | The model must select and follow it. |
| Hook | Code triggered at a lifecycle event. | Block a call or verify an end condition. | Depends on coverage, implementation, and configuration. |
| Plugin | Component distribution. | Versioned bundle of skills, hooks, and MCP servers. | Can execute code with available privileges. |

Avoid putting every new requirement into the instruction file. Hard rules need appropriate controls; occasional procedures should not burden every session.

## Instructions and progressive disclosure

A useful `CLAUDE.md` is short, specific, and checkable. “Follow best practices” does not tell the model how to decide; “put each route in one file under `src/api/handlers`” can be checked. When prohibiting something, specify the replacement behavior.

The course distinguishes managed policy, user preferences, shared project instructions, and local notes. Instructions combine; do not assume a local rule overrides organizational policy.

`@path` imports organize content, but the course expands them into context: they are not lazy loading. Skills instead use descriptions for selection and supporting resources available when needed. A skill can include executable scripts without putting all their contents into the prompt.

A verification skill makes a procedure repeatable: execute checks, inspect the diff, confirm tests were not weakened, and report evidence. A descriptive trigger supports selection but is not the same guarantee as a deterministic gate.

## Hooks: before and after are different

| Course event | Use | Key distinction |
| --- | --- | --- |
| `PreToolUse` | Allow, deny, or request review before a call. | Can prevent the action. |
| `PostToolUse` | Format or check after a successful tool call. | The action has already occurred. |
| `Stop` | Check whether the turn may end. | Can require more work if a gate fails. |
| `SessionStart` | Prepare the environment or reintroduce context. | The course uses the `compact` matcher for post-compaction context reinjection. |

In the demonstrated format, `PreToolUse` returns a JSON decision such as `allow`, `deny`, or `ask`. Exit codes have specific semantics: the course uses 2 for blocking errors on events that support blocking, and warns that 1 does not mean “block.” Verify each event's contract instead of applying one exit-code rule everywhere.

**Engineering application.** A hook protects only the operations it intercepts. To prevent writes to a protected branch, also use server-side policy and effective permissions: recognizing a shell-command string is not a universal boundary. A test gate verifies properties encoded in the tests, not the absence of all bugs.

## Permissions: intent and correctness are separate

The course presents manual, accept edits, plan, auto, don't ask, and bypass permissions modes. Study the boundaries:

- **Plan:** investigate and prepare a plan before modifications.
- **Accept edits:** accelerate edits that will be reviewed afterward.
- **Auto:** a classifier reviews actions under policy.
- **Don't ask:** execute already permitted actions and deny actions that would require a prompt; useful when nobody can respond.
- **Bypass:** skip permission checks; this is not equivalent to a sandbox.

The classifier assesses actions against intent and risk; it does not verify code correctness. Permissions, isolation, and verification are therefore distinct layers. Names, availability, and allow/block lists remain version-specific.

## Long sessions: preserve decisions

Plan substantial work, then steer it through feedback. Compaction frees context but can lose detail: specify what must survive, such as goals, decisions, and outstanding checks. A summary is not an exact copy of the full history.

Course rewind can restore conversation, code, or both from checkpoints. **Engineering application:** do not infer rollback of external effects such as sent messages, cloud calls, or database changes. Those require compensating operations or inspection of the affected system.

A goal needs an observable outcome. The course evaluator reads the transcript: “all billing tests pass” requires actual results in that transcript rather than a promise. A loop repeats a check over an interval; it is different from one execution continuing until completion.

Separate worktrees prevent parallel sessions from writing the same files. Integration still requires merging, conflict review, and verification. The demonstrated `.worktreeinclude` can copy ignored files; decide which configuration and secrets belong in each environment.

## Automation: choose the runtime

| Course solution | When useful | Main responsibility |
| --- | --- | --- |
| Cloud scheduled task | Recurring prompt or event on managed infrastructure. | Configure repositories, triggers, connectors, and access boundaries. |
| Non-interactive CLI `-p` | Jobs in your environment or shell pipeline. | Permissions, timeouts, input/output, and exit status. |
| `--bare` | Reduce auto-discovery and make configuration explicit. | Explicitly restore required dependencies and policies. |
| Agent SDK | Embed the agentic engine in a product. | Application orchestration, tools, and verification. |
| GitHub Action | Custom event-driven workflows. | Triggers, identity, credentials, tools, and turn limits. |
| Managed Code Review | Receive findings on a PR. | Assess findings and decide changes. |

In the course, `-p` alone loads the installation's usual context; `--bare` skips instruction and component auto-discovery. Removing implicit configuration can also remove controls you depended on. JSON output and schemas simplify script consumption; check structured results, errors, and exit status.

The described managed Code Review posts findings; it neither approves nor blocks the PR and does not apply fixes. A GitHub Action instead provides a custom automation environment that may have write capabilities. Do not confuse a review service with a CI gate or an agent authorized to edit the repository.

Supplementary material demonstrates automated debugging: retrieve logs → identify and deduplicate errors → patch → reviewable PR. The value comes from connecting observed failures, code, and verification rather than merely running a model periodically.

## Verify an unattended run

Start with the actual diff, compare it with scope, run checks, and retain the results. Look for unexpected changes and weakened tests. A fresh-context review can find mistakes the author rationalized away; it does not replace executable evidence.

A plugin distributes configuration and code, not just useful prose. Inspect hooks, servers, instructions, and privileges before enabling it, and version it as a dependency. Added components may run alongside existing ones, increasing workload and the operational surface.

## Checkpoint

You want to ensure a run cannot publish directly to `main` or claim success without tests. Is `CLAUDE.md` sufficient? No: use guidance for the convention, effective permissions and branch protections for the write boundary, appropriate hooks/gates for tests, and verification of results. Each control covers a different property.

## Sources

- [Steering Long Sessions](../Corso%20preparatorio/Claude%20Code%20in%20Action/01-steer-the-work/001-steering-long-sessions.md)
- [A CLAUDE.md That Follows](../Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/002-a-claude-md-that-follows.md)
- [Verification Skills](../Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/003-verification-skills.md)
- [Permission Modes](../Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/004-permission-modes.md)
- [Hooks](../Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/005-hooks.md)
- [Scheduled tasks and headless](../Corso%20preparatorio/Claude%20Code%20in%20Action/03-automate-repeat-work/006-scheduled-tasks-and-headless.md)
- [GitHub Actions and Code Review](../Corso%20preparatorio/Claude%20Code%20in%20Action/03-automate-repeat-work/007-github-actions-and-code-review.md)
- [Trust It: Verifying Unsupervised Runs](../Corso%20preparatorio/Claude%20Code%20in%20Action/04-verify-and-share/008-trust-it-verifying-unsupervised-runs.md)
- [Plugins](../Corso%20preparatorio/Claude%20Code%20in%20Action/04-verify-and-share/009-plugins.md)
- [Supplementary notes from the official export](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/APPUNTI-AGGIUNTIVI.md)

Source pages include captions and time references where available.

## Professional extension

[Context engineering and progressive disclosure](../../Professional/01-guide.md#5-context-engineering-and-progressive-disclosure) · [Claude Code for teams](../../Professional/01-guide.md#16-claude-code-for-teams). Read these sections for the additional architectural conditions and version clarifications; the prerequisite mechanics above are not repeated there.
