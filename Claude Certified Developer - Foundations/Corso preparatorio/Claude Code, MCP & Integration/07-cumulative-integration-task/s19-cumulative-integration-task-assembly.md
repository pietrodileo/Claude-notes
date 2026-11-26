# Cumulative integration task: assembly

*Module 3 · Screen 19 of 22 · S19*

Cumulative Cumulative Integration Task · 6 min

Now write the corrected version of all three files.

Produce the complete corrected content for settings.json, SKILL.md, and .mcp.json.

[Free-response field: Write the corrected content for all three files…]

### Model answer

### File 1: settings.json (corrected)

```
{ "permissions": { "defaultMode": "acceptEdits", "deny": ["Read(.env.production)"] } }
```

### File 2: SKILL.md (corrected)

```
---
name: migration-validate
description: Validates migration scripts before they run against production.
---
## Steps
1. Run: $CLAUDE_PROJECT_DIR/scripts/validate-migration.sh
2. Report validation results.
```

### File 3: .mcp.json (corrected)

```
{
  "mcpServers": {
    "data-warehouse": {
      "type": "http",
      "url": "https://warehouse.internal/mcp",
      "headers": {
        "Authorization": "Bearer ${WAREHOUSE_MCP_TOKEN}"
      }
    }
  }
}
```

settings.json sets `defaultMode` to `acceptEdits` inside `permissions`; auto-approves file edits and common filesystem commands but gates destructive shell commands, the right tradeoff for a production migration workstation. The skill uses `$CLAUDE_PROJECT_DIR` so the path resolves from the project root on any machine after cloning. The MCP configuration references the credential as an environment variable so it is never committed to repository history.

How did your assembly compare?
---

[← Previous](../07-cumulative-integration-task/s18-cumulative-integration-task-checkpoint.md) · [Module index](../README.md) · [Next →](../08-key-takeaways/s20-seven-key-takeaways.md)
