# Assemble the minimal secure configuration for a fetch-and-write agent

*Module 4 · Screen 18 of 23 · S16*

Checkpoint Security · 10 min

The scenario is an agent that fetches untrusted web content and writes to a single protected path while acting under a scoped identity. Assemble the minimal configuration for this agent. Write the four controls it must include and explain in one sentence what each one enforces. Leave out anything that does not belong.

### Piece 1 · hook on a lifecycle event

```
on: PreToolUse                      # runs before the tool executes
if tool == "write_file" and not path.startswith("/workspace/output"):
    deny("write outside permitted path")   # returns permissionDecision: "deny"
```

### Piece 2 · deny rule

```
deny_paths: ["/etc", "/secrets", "~/.aws"]   # explicit filesystem denies
```

### Piece 3 · secret reference

```
api_key: os.environ["SERVICE_API_KEY"]   # not committed config
```

### Piece 4 · audit-log line

```
log_audit(action, path, result)     # on every privileged action
```

[Free-response field: Write the four controls this agent must include, and one sentence per piece on what it enforces…]
---

[← Previous](../06-security/s15-the-fetched-page-that-gave-the-orders.md) · [Module index](../README.md) · [Next →](../07-cumulative-task/s17-cumulative-production-hardening-task-find-the-three-defects-and-explain-each.md)
