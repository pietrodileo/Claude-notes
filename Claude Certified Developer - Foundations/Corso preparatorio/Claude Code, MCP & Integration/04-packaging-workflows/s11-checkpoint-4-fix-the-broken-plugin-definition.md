# Checkpoint 4: fix the broken plugin definition

*Module 3 · Screen 11 of 22 · S11*

Checkpoint Packaging Workflows · 4 min

Try it now. The following SKILL.md works on the author’s machine but will fail when a teammate clones the project and installs the plugin.

Select the single defect, then select the correct fix.

```
---
name: deploy-validate
description: Validates a deployment configuration before release.
---
## Steps
1. Run the validation script: /Users/alexmorgan/projects/deploy-utils/validate.sh absolute path
2. If the script exits with a non-zero code, report the error to the developer.
3. If validation passes, confirm the deployment configuration is safe to proceed.
```

Part 1 · Which is the defect?

A. The skill name does not match the plugin name.

B. The description is too short for the model to match.

C. The absolute path /Users/alexmorgan/projects/deploy-utils/validate.sh in step 1.

D. Step 2 should report to the user, not the developer.

Part 2 · Which is the correct fix?

A. Reference the script from the project root using CLAUDE_PROJECT_DIR, so it resolves no matter where the project is cloned.

B. Replace the path with another absolute path that points to a shared network drive.

C. Replace the path with a home-directory shortcut: ~/projects/deploy-utils/validate.sh.

D. Remove step 1 so the skill no longer calls an external script.
---

[← Previous](../04-packaging-workflows/s10-the-plugin-that-installed-on-your-machine-and-failed-on-everyone-elses.md) · [Module index](../README.md) · [Next →](../05-mcp-servers/s12-building-and-configuring-an-mcp-server-transport-scope-and-the-github-server.md)
