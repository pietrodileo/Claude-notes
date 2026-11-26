# Checkpoint 2: drag the correct value

*Module 3 · Screen 07 of 22 · S07*

Checkpoint Durable Project Context · 3 min

Try it now. You are setting up a hook that enforces a path restriction, and the configuration below has two blanks.

Select the correct one: the lifecycle event that runs before a tool call executes, and the command the hook runs to block reads of `.env.production`.

```
{
  "hooks": {
    "________": [
      {
        "matcher": "Read",
        "hooks": [{ "type": "command", "command": "________" }]
      }
    ]
  }
}
```

Blank 1: the lifecycle event

PreToolUse

PostToolUse

UserPromptSubmit

SessionStart

Blank 2: the command

A script that reads the tool call from stdin, checks the file path, and exits with code 2 when the path is .env.production (writing the reason to stderr).

A script that logs the tool call to an audit file and exits 0.

A script that prints a warning and exits 0 unconditionally.
---

[← Previous](../03-durable-project-context/s06-the-claude-md-that-kept-growing-until-the-rules-stopped-landing.md) · [Module index](../README.md) · [Next →](../04-packaging-workflows/s08-packaging-a-workflow-as-a-plugin-skills-custom-commands-and-marketplace-install.md)
