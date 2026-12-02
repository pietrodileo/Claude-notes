# 6. MCP: integration, primitives, and responsibilities

[← Architect guide](../../README.md) · [Decision matrix](../../DECISIONS.md) · [Sources](../../SOURCES.md)

[← Guide](README.md) · [Next: performance and cloud →](07-performance-cloud.md)


**Illustrated study card:**

![Foundations study card 08: Understand MCP components and primitives](../../study-diagrams/full-course/images/08-foundations-mcp-primitives.png)

## MCP and tool use complement one another

Tool calling describes how a model requests an operation and receives the result. **Model Context Protocol** standardizes how applications discover and use capabilities exposed by servers: tools, resources, and prompts. It is not a model, a vector database, or a replacement for orchestration.

The benefit is reusable integration: a GitHub server exposes capabilities implemented over GitHub APIs so each AI application does not have to recreate the same schemas and adapters. You can also write an MCP server yourself; MCP does not imply an official or trustworthy implementation.

## Components and request flow

- **Host:** the application integrating the model and coordinating interactions, MCP clients, and policies.
- **MCP client:** maintains a session with a server and sends protocol requests.
- **MCP server:** exposes primitives and implements access to data or services.

In the course project, the application lists tools through its client, adapts the definitions to Claude's expected format, and sends them with the question. Claude returns `tool_use`; the application routes execution through the MCP client; the server calls the external service and returns the result; the application sends that result back to the model in the model's tool-result format.

```text
user → host → Claude                    model decision
                ↓ tool_use
       host → MCP client → MCP server → service
                ← result ←
       host → Claude → answer
```

In the taught flow, the model does not autonomously open the MCP connection. Sessions, authentication, content conversion, and policy remain integration responsibilities. Other managed connection mechanisms require their own documentation checks.

## Three primitives: who chooses to use them?

| Primitive | Typical control | Course use case | Main operations |
| --- | --- | --- | --- |
| Tools | Model, within host policy. | Read or edit a document when the model needs to. | `list_tools`, `call_tool` |
| Resources | Application. | Autocomplete and content for a document selected with `@`. | List resources/templates and `read_resource` |
| Prompts | User, through the UI. | `/format` command with a document argument. | `list_prompts`, `get_prompt` |

These are control conventions, not automatic authorization. A tool can be read-only. The tool/resource distinction is not simply “writes versus reads”: it concerns how the capability or context is selected and provided.

A **direct resource** has a fixed URI, such as `docs://documents`. A **resource template** has a parameterized URI, such as `docs://documents/{doc_id}`. Content has a MIME type; the client should distinguish text, structured data, and binary data according to the response rather than always assuming one string.

A prompt is a template returning messages with interpolated arguments. Fetching it does not mean the task has run or a model has been invoked. In `/format`, the client obtains instructions; the model may then use the necessary tools.

## Essential implementation and debugging

The course uses the Python SDK with FastMCP: decorators, type hints, and field descriptions generate schemas and register tools. Type validation does not replace domain rules: a document may be nonexistent or inaccessible.

The MCP Inspector tests schemas, tool listing, calls, resources, and prompts without the model. If the tool already fails there, fix the integration before changing the prompt. If it works but the model selects the wrong tool, inspect descriptions, overlapping capabilities, and exposed context.

The client must correctly initialize and close sessions and processes. An example reading only the first `contents` element is not a general parser for every MCP response.

## Transport and security

The local project uses stdio. For remote integration, verify official transports and the deployed MCP version; generic course references to HTTP or WebSockets are not a normative compatibility matrix.

**Engineering application.** A uniform protocol does not make remote content trustworthy. Enforce actual service identities and permissions, review configured servers, limit exposed tools, and treat instructions inside returned data as untrusted content. Handle name collisions across servers and preserve the association with the originating server.

MCP does not remove quotas, latency, service failures, or secret management. It standardizes the integration boundary while authorization and correctness remain application concerns.

## Checkpoint

A user selects a document through autocomplete and wants it included in the prompt. Must Claude call a tool? No: an application-read resource fits that control model. If Claude needs to decide which documents to search during execution, a search tool is appropriate. Similar data, different control over when it is acquired.

## Sources

- [Introducing MCP](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/01-introduction/002-introducing-mcp.md)
- [MCP clients](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/01-introduction/003-mcp-clients.md)
- [Defining tools with MCP](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/02-hands-on-with-mcp-servers/005-defining-tools-with-mcp.md)
- [The server inspector](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/02-hands-on-with-mcp-servers/006-the-server-inspector.md)
- [Defining resources](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/03-connecting-with-mcp-clients/009-defining-resources.md)
- [Defining prompts](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/03-connecting-with-mcp-clients/011-defining-prompts.md)
- [MCP review](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/04-assessment-and-wrap-up/014-mcp-review.md)

Source pages include captions and time references where available.

## Professional extension

[Context engineering and progressive disclosure](../../Professional/01-guide.md#5-context-engineering-and-progressive-disclosure) · [APIs MCP and delegation to other agents](../../Professional/01-guide.md#7-apis-mcp-and-delegation-to-other-agents) · [Least privilege identity and authorised actions](../../Professional/01-guide.md#8-least-privilege-identity-and-authorised-actions). Read these sections for the additional architectural conditions and version clarifications; the prerequisite mechanics above are not repeated there.
