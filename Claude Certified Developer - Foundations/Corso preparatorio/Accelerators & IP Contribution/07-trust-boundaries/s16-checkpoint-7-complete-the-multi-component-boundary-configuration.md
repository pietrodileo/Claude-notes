# Checkpoint 7: Complete the multi-component boundary configuration

*Module 5 · Screen 20 of 25 · S16*

Checkpoint Multi-component app and trust boundaries · 3 min

Try it now. The multi-component app below is wired, with two blanks left. Drag the correct control onto the seam that receives untrusted fetched content and drag the correct identity scope onto the most privileged component.

### The partial app

```
# components wired: API -> Claude Code task -> MCP server
fetched = code_task.run(fetch_url=customer_page)

# BLANK 1: control on the seam receiving untrusted fetched content
next_call(input=drop here(fetched))

# MCP server reaches the customer system (most privileged component)
mcp_server = MCPServer(
    system=customer_db,
    scope=drop here,   # BLANK 2: identity scope
)
```

### Drag tokens (shared bank, two are distractors)

treat_as_data

least_privilege_read_only

run_as_instructions

full_access
---

[← Previous](../07-trust-boundaries/s15-the-seam-nobody-marked-as-a-boundary.md) · [Module index](../README.md) · [Next →](../08-cumulative-task/s17-cumulative-task-find-all-three-explain-each-write-the-correction.md)
