# Checkpoint 6: diagnose the authentication failure from a trace

*Module 3 · Screen 17 of 22 · S17*

Checkpoint Enterprise Integration · 3 min

Try it now: read the connection trace below.

Name the authentication failure mechanism, then select the correct targeted fix from three options.

Connection trace

```
[MCP Client] Connecting to https://data-api.internal/mcp ...
[MCP Client] GET /auth/token, 401 Unauthorized
[MCP Client] Reading credential from: /home/jenkins/.config/mcp-credentials.json
[MCP Client] Credential value: WAREHOUSE_TOKEN= sk-****[redacted]
[MCP Client] Retrying with credential, 401 Unauthorized
[MCP Client] Connection failed after 3 attempts
```

A. Fix A: Rotate the API key and update /home/jenkins/.config/mcp-credentials.json with the new value.

B. Fix B: Rotate the rejected key, then move the credential out of the file and inject it as an environment variable in the CI pipeline runner configuration. Update the MCP configuration to reference the variable.

C. Fix C: Switch from API key authentication to OAuth for this service.
---

[← Previous](../06-enterprise-integration/s16-the-oauth-connection-that-worked-in-staging-and-failed-in-production.md) · [Module index](../README.md) · [Next →](../07-cumulative-integration-task/s18-cumulative-integration-task-checkpoint.md)
