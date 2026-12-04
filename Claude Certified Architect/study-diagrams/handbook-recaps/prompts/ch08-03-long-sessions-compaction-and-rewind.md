# 34/40 · Chapter 08 · LONG SESSIONS, COMPACTION AND REWIND

Target image filename: images/ch08-03-long-sessions-compaction-and-rewind.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels for context budget, persistent decisions, rewind and side effects. Central three-state timeline with external database deliberately outside the rewind boundary.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 08 RECAP | 03/05
LONG SESSIONS, COMPACTION AND REWIND

1 · MANAGE LONG CONTEXT
Long sessions accumulate instructions, observations and intermediate work. Compaction summarizes context and can lose details. Preserve important decisions, exact identifiers and current task state explicitly.
2 · RECHECK THE GOAL
A repeated instruction is not proof that the runtime retains every earlier detail. Keep scope, success criteria and verification status available after compaction.
3 · REWIND WITH CARE
Checkpointing and rewind can restore covered conversation or workspace states according to runtime behavior. Confirm which state is actually restored.
4 · TRACK EXTERNAL EFFECTS
An API write, external database update or sent request can survive a conversation or file rewind. Reconcile real service state before repeating an action.
THREE DIFFERENT MECHANISMS
Compaction → Manage context size.
Rewind → Restore covered checkpoints.
Prompt Caching → Reuse prefix computation.
DIAGRAM LABELS
Conversation state | File state | External service state | Checkpoint | Reconcile
REMEMBER
Restoring a local view does not establish that the external world was restored. Keep evidence of completed actions and unknown outcomes.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 6513–6572.
Place this image in the Chapter 8 recap group, in position 3/5, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 10. Long sessions and Context Compaction

Read files, messages, logs, tool results, decisions and code occupy the Context Window. Compaction summarizes parts of the history to free space. However, the summary can lose details.

![](assets/en/chapter-08/image11.png)

HL7 example: “If OBR.21 is missing, continue the flow using ORC.2 as fallback.” An overly generic summary (“Handle accession number and fallback”) can lose the decisive rule. Keep explicit state, objectives, decisions and pending checks.

```
## Current task
Implement accession number management.
## Decisions
- OBR.21 is optional.
- Missing OBR.21 must not block processing.
- Use ORC.2 as fallback.
## Pending work
- Execute integration tests.
- Verify messages without OBR.21.
```

| Compaction | Prompt Caching |
| --- | --- |
| Reduces occupied context | Reuses processing of a prefix |
| Potentially lossy summary | Does not summarize history |
| Frees space | Does not enlarge the Context Window |

### Goals and repetition

A goal needs observable evidence: “billing tests pass” requires actual results. A periodic loop repeats a check at intervals; it differs from a run that continues until a criterion is satisfied. Bound cost, time and retries.

Preserve decisions, not just a narrative summary.

CORE CONCEPTS

## 11. Rewind, checkpointing and Prompt Cache

Claude Code saves checkpoints before prompts that start a turn and tracks edits made by supported tools. /rewind (or /undo) can restore conversation, code or both when applicable snapshots exist. Not all Bash or external edits are tracked.

### Simulation: three states and one external side effect

T1: inspect repository. T2: implement patients.py. T3: add auth.py and modify patients.py. T4: modify the DB. Select the checkpoint before T3, when the endpoint already exists.

![](assets/en/chapter-08/image12.png)

| Option | Conversation | Tracked files |
| --- | --- | --- |
| Code + conversation | T1–T2 | State before T3 |
| Conversation only | T1–T2 | Latest version |
| Code only | Unchanged | State before T3 |

Conversation context logically returns to the selected point: this is not a snapshot of internal model state. Configuration and external data may have changed. Local sessions also use JSONL transcripts under ~/.claude/projects/; retention and formats depend on version.

### What does not roll back

Prompt Cache: not restored. An identical, still-valid prefix may obtain an ordinary cache hit. DB changes, emails, pushes, Git commits and API calls are not automatically undone. Example: UPDATE Patients SET Status = 'Inactive' WHERE PatientID = 123; requires a separate transaction or compensation.

Rewind ≠ computer snapshot ≠ distributed transaction.

CORE CONCEPTS

</source-material>
