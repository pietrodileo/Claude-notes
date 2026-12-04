# 35/40 · Chapter 08 · WORKTREES, MERGING AND AGENT COORDINATION

Target image filename: images/ch08-04-worktrees-merging-and-agent-coordination.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels with branch tree, separate directories, merge funnel and conflict markers. Bottom independent-session versus subagent comparison without implying either is always preferable.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 08 RECAP | 04/05
WORKTREES, MERGING AND AGENT COORDINATION

1 · WHAT A WORKTREE IS
A worktree gives a branch a separate working directory while sharing repository objects. Two terminals in one directory still share the same files.
2 · SETUP AND START POINT
Choose the starting commit and branch explicitly. Configure dependencies and local environment for each worktree. Listing and cleanup should account for unfinished changes.
3 · PUSH AND MERGE
Pushing publishes commits; it does not merge them into another branch. A local merge integrates branch history. Verify the resulting code and resolve conflicts deliberately.
4 · COORDINATE WORK
Assign clear file ownership or scopes to reduce overlapping edits. Separate worktrees isolate files, but do not prevent conflicting design decisions or shared external side effects.
SESSIONS AND SUBAGENTS
Independent sessions have their own working context. Subagents support delegated work under a coordinator. Reconcile outputs and verify the combined result.
DIAGRAM LABELS
Base commit | Branch A | Branch B | Worktree A | Worktree B | Merge | Tests
REMEMBER
Directory separation helps collaboration. Integration correctness still requires coordination, conflict resolution and verification.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 6573–6705.
Place this image in the Chapter 8 recap group, in position 4/5, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 12. Git Worktrees: the mental model

A Worktree is a physical working directory associated with a Git checkout. In a normal repository, git switch feature/auth changes the current directory. Two agents sharing it may overwrite one another. With Worktrees, each works on a copy of tracked files in a separate directory.

![](assets/en/chapter-08/image13.png)

They are not independent clones: they share Git objects, history, branch refs and repository configuration, but have separate indexes and working directories. Claude worktrees typically use dedicated branches; Git also supports detached HEAD. They are not sandboxes: sessions may still reach shared external resources if authorized.

### Example: two terminals in the same repository

```
# Terminal 1
claude --worktree authentication
# Terminal 2
claude --worktree patients-api
# Short form
claude -w authentication
```

Claude A implements JWT authentication, Claude B implements GET /patients. Each session has its own Context Window. Files changed by A do not automatically appear in B's working directory. Worktrees prevent physical collisions, not logical dependencies.

Study principle: context isolation, file isolation and security isolation are three different things.

PRACTICAL EXTENSION

## 13. Worktrees on disk: branches, setup and cleanup

Practical extension. In the local CLI, Claude's Worktrees are normally created under .claude/worktrees/ with dedicated branch names. The names below are illustrative; check git branch and git worktree list.

```
~/projects/iris-api/
  .git/                        # shared Git metadata
  src/  tests/  CLAUDE.md       # main checkout
  .claude/worktrees/
    authentication/            # worktree-authentication
      .git                     # pointer file
      src/  tests/  CLAUDE.md
    patients-api/              # worktree-patients-api
      .git                     # pointer file
      src/  tests/  CLAUDE.md
```

Open them in VS Code, Finder or File Explorer. Claude Code can also enter a Worktree during a session if EnterWorktree is available. Add .claude/worktrees/ to the project's .gitignore. Each directory needs its environment setup (.venv, node_modules, etc.). Ignored files are not copied automatically; .worktreeinclude can copy ignored files that match its patterns.

```
# .worktreeinclude (example; avoid production secrets)
.env.local
config/development.json
```

### Which commit do they start from?

The documented CLI normally uses the remote default branch (fresh), falling back to HEAD if unavailable. To start from current local commits, including unpushed ones, use this setting (it does not include uncommitted edits):

```
{"worktree": {"baseRef": "head"}}
```

### Listing and manual removal

```
git worktree list
git branch
git worktree remove .claude/worktrees/authentication
git branch -d worktree-authentication
```

Remove only after verification, committing/integration and preservation of work; Claude may clean up based on state and mode. Removing a directory ≠ deleting a branch.

PRACTICAL EXTENSION

## 14. Worktrees: push and merge

Practical extension. Creating a Worktree does not push anything. Branches are local, visible from the main checkout; they become remote only when pushed. Each agent can commit and publish independently to its own branch, even in parallel.

![](assets/en/chapter-08/image14.png)

```
# From each corresponding worktree
git push -u origin worktree-authentication
git push -u origin worktree-patients-api
```

### Option A: completely local merge

After both agents commit, from the main checkout:

```
git switch main
git merge worktree-authentication
git merge worktree-patients-api
pytest
git push origin main  # only if branch policy permits
```

Branches need not be published before merging. In an enterprise environment prefer option B: separate Pull Requests, review, CI and branch protection. After merging A, update B against the new main, resolve conflicts and rerun tests before merging B. An integration branch can help when changes depend heavily on each other.

![](assets/en/chapter-08/image15.png)

There is no special Worktree merge: these are ordinary Git operations.

PRACTICAL EXTENSION

## 15. Conflicts and coordination between agents

Practical extension. Worktrees do not automatically resolve merges. Three cases illustrate why a successful merge is not equivalent to working code.

![](assets/en/chapter-08/image16.png)

| Agent A | Agent B | Result |
| --- | --- | --- |
| auth.py: JWT | patients.py: endpoint | Often automatic merge |
| config.py: TIMEOUT=30 | config.py: TIMEOUT=60 | Same-line conflict |
| authenticate(token, role) | authenticate(token) | Merge OK, incompatible call |

### Independent sessions or Subagents?

Two terminals have separate conversations. A Worktree is not a communication channel: any cross-session messaging features must be used explicitly. For coordinated work, an orchestrator can delegate Subagents with separate contexts and clear contracts.

![](assets/en/chapter-08/image17.png)

Illustrative Subagent configuration:

```
isolation: worktree
```

The orchestrator collects outputs, decides how to integrate them and verifies tests. Subagents do not imply automatic merging. If tasks are not independent, sequential execution may be simpler.

A Worktree isolates files, a Subagent isolates context, a sandbox limits resources.

CORE CONCEPTS

</source-material>
