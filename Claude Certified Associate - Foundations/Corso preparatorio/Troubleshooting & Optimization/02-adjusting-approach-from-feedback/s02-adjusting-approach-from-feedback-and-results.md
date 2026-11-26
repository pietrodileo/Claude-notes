# Adjusting Approach from Feedback and Results

*Module 7 · Screen 02 of 6*

Every disappointing output is diagnostic data. Letting that data evaporate, fixing the same problem by hand each time it recurs, represents a missed opportunity. The skill is translating output critique into a specific adjustment and then capturing the fix so it persists.

## Build feedback loops into recurring work

For work you do repeatedly, treat each round's output as a signal about the setup. A recurring report that needs the same manual correction every week is telling you the prompt, context, or configuration is missing something. Build a quick habit of asking, after each round, what the output revealed about the system that produced it.

## Translate critique into a specific adjustment

A vague "this isn't quite right" does not improve anything. Convert it into the precise change: which component, which context, which configuration setting. "Too generic" becomes "add the audience to the context." "Wrong tone" becomes "add a tone constraint to the standing instruction." The adjustment is specific enough to act on and to check.

The skill here is turning a reaction into an instruction. A reaction names how the output feels ("too generic," "not quite right," "missed the point"), while an instruction names what to change so the next output is different. The reliable way to make the jump is to ask: what specifically would have to be present for this to be right, and which part of the setup controls that? "Too generic" becomes "name the audience and the one action I want them to take." "Missed the point" becomes "state the single question the output must answer up front." Each translation points at a specific lever, the prompt, the context loaded, or a configuration setting and that lever is where the fix goes. If you cannot name the lever, the critique is still a reaction, and the next attempt will be a guess.

## Capture what worked

When a fix works, do not leave it in a one-off conversation where it will be lost. Promote it: a phrasing that reliably produces the right output becomes a standing instruction; a multi-step fix becomes a Skill. Capturing the fix is what turns a lucky round into a permanent improvement.

The expensive failure mode is finding the fix and then losing it. A correction discovered in Monday's session and not captured will be rediscovered next Monday and by whoever runs the task. Each rediscovery costs the same time the first one did, multiplied by every person and every cycle. Capturing the fix once, as a standing instruction in the Project or as a Skill, converts a repeated cost into a one-time cost. The test for whether a fix is worth promoting is simple: will this same correction be needed again, by me or someone else? If yes, it belongs in configuration. Claude's Memory may pick up patterns you repeat, but it is per-user and best-effort; configuration is the deliberate, shared, reliable home for a fix.

## Worked example: a recurring fix promoted

### Captured

A marketer notices that every campaign-brief draft needs the same two corrections: it omits the target segment and buries the call to action. Instead of fixing both by hand each week, she adds two standing instructions to the briefs Project: "Always state the target segment in the first line" and "Place the call to action in its own closing section." The next draft arrives correct. One round of feedback, captured into configuration, removes a recurring weekly correction.

### Lost

Contrast that with the analyst who, every month, manually reminds Claude that the report should exclude internal test accounts. They found the right instructions on month one but kept it in conversation. Six months later they are still typing it, and when a colleague covers for them, the colleague does not know to, so a report ships with test data in it. The fix existed the whole time; the failure was leaving it un-captured.

---

[← Previous](../01-diagnosing-underperformance/s01-diagnosing-underperforming-prompts-and-outputs.md) · [Course index](../README.md) · [Next →](../03-optimizing-workflows/s03-optimizing-workflows-for-efficiency-and-effectiveness.md)
