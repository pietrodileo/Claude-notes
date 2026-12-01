# Enhancements with MCP servers

[← Indice del corso](../README.md)

**Sezione:** Agents · **Lezione 76 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276806) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Claude Code has an MCP client built right into it, which means you can connect MCP servers to dramatically expand its functionality. This opens up some really powerful possibilities for customizing your development workflow.

## How MCP Integration Works

The Model Context Protocol allows Claude Code to connect to external services through MCP servers. Each server can provide tools, prompts, and resources that extend what Claude can do.

![](../../_assets/image/1f61ce5b4aa21fa678fe.png)

In this example, we'll connect Claude Code to a custom MCP server that provides a document conversion tool. This will let Claude read and convert PDF and Word documents to markdown format.

![](../../_assets/image/a1a9f16f740aa5f94616.png)

## Adding an MCP Server to Claude Code

Setting up an MCP server is straightforward. First, stop any running Claude Code session, then use the MCP add command:

```
claude mcp add documents uv run main.py
```

This command takes two arguments:

- The server name (can be anything you want - "documents" in this case)
- The command to start your MCP server

After adding the server, restart Claude Code and it will automatically connect to your MCP server.

## Testing the Integration

Once connected, Claude can use the tools provided by your MCP server. In our example, we can ask Claude to convert document files to markdown format, and it will automatically use the document conversion tool we created.

![](../../_assets/image/d94fa118059a4f13d584.png)

The tool successfully converts the document content, showing how MCP servers can add entirely new capabilities to Claude Code.

## Popular MCP Servers for Development

There are many existing MCP servers that can enhance your development workflow:

![](../../_assets/image/bfb5925269717c461877.png)

- **sentry-mcp** - Automatically discover and fix bugs logged in Sentry
- **playwright-mcp** - Gives Claude browser automation capabilities for testing and troubleshooting
- **figma-context-mcp** - Exposes Figma designs to Claude
- **mcp-atlassian** - Allows Claude to access Confluence and Jira
- **firecrawl-mcp-server** - Adds web scraping capabilities to Claude
- **slack-mcp** - Allows Claude to post messages or reply to specific threads

## Building Your Custom Workflow

The real power comes from combining multiple MCP servers that match your specific development needs. For example, you might set up:

- A Sentry server to fetch production error details
- A Jira server to read ticket requirements
- A Slack server to notify your team when work is complete
- Custom servers for your specific tools and processes

This flexibility makes Claude Code incredibly adaptable to different development environments and workflows. Take some time to think about which external services and tools you use regularly - there's likely an MCP server that can integrate them with Claude Code.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/c84c64e93302cdf8d6e8.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — In this video, I want to show you one of the most interesting aspects of Claude Code. Claude Code has an MCP client embedded inside of it. That means we can connect MCP servers to Claude Code and dramatically expand its functionality. To demonstrate this, we are going to connect Claude Code to the MCP server that we have been working on. We just authored a tool called Document Path to Markdown. We can now expose this tool to Claude Code, allowing it to read the contents of PDF and Word documents. So we are dynamically expanding the capabilities of Claude Code. Let me show you how to set this up. Back inside of my terminal, I'm

**00:36** — going to end my running session with a control C. I'm then going to add in an MCP server to Claude Code by executing Claude, MCP, add. Then we're going to put in the name for our MCP server. Now the name can be anything you want it to be. In our case, we are making a server related to documents. So I'm going to call our server documents. And then finally, we're going to put in the command that we use to start up our server, which for us is uv run main.py. So uv run main.py. And that's it. I'm going to execute that, and I'll start Claude Code back up with Claude. And now we can make use

**01:12** — of that tool that we just put together. To really test it out inside of our test directory, there's a fixtures folder, inside there are two demo files, so a Word doc and a PDF doc. Both contain just a tiny bit of documentation around MCP itself. So I'm now going to ask Claude to convert the contents of either one of those files into Markdown. And my expectation is that Claude will make use of that tool that we just authored a moment ago. And if we scroll up just a little bit here, sure enough, it worked. So this actually is the contents of that file. This ability to consume MCP servers adds an incredible amount of flexibility to Claude Code, and really opens the

**01:49** — door to some really interesting development opportunities. For example, you might decide to add in a series of MCP servers related to your particular development flow. For example, if you use Sentry for production monitoring, you can add a Sentry MCP server to allow Claude to fetch details about errors that are occurring in production. If you make use of Jira, you can add in an MCP server that will allow Claude to view the contents of specific tickets. If you're a Slack user, you can add Slack to message you whenever Claude is completed working on some particular problem. These are just a small fraction of the possible enhancements that you can add into Claude Code. So it would

**02:25** — definitely be worth your time to think about how you can enhance your particular development workflow.

[← Precedente](075-claude-code-in-action.md) · [Successiva →](077-parallelizing-claude-code.md)
