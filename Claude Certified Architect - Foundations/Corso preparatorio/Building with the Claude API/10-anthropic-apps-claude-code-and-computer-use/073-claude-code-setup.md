# Claude Code setup

[← Indice del corso](../README.md)

**Sezione:** Anthropic apps - Claude Code and computer use · **Lezione 73 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287788) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Claude Code is a terminal-based coding assistant that runs directly in your command line. Think of it as having Claude available right in your terminal to help with any coding task you're working on.

![](../../_assets/image/73d7482fe373d970d058.jpg)

## What Claude Code Can Do

Claude Code comes with a comprehensive set of tools to help with your development workflow:

- **File operations** - Search, read, and edit files in your project
- **Terminal access** - Run commands directly from the conversation
- **Web access** - Search documentation, fetch code examples, and more
- **MCP Server support** - Add additional tools by connecting MCP servers

The MCP integration is particularly powerful because it means you can extend Claude Code's capabilities by adding specialized tools for databases, APIs, or any other services you work with.

Claude Code works across MacOS, Windows WSL, and Linux, so you can use it regardless of your development environment.

## Installation

![](../../_assets/image/a75300727b0a412b64ff.jpg)

Getting Claude Code set up takes just three steps:

1. **Install Node.js** from nodejs.org/en/download (check if you already have it by running `npm help` in your terminal)
2. **Install Claude Code** with the command: `npm install -g @anthropic-ai/claude-code`
3. **Start and login** by running `claude` in your terminal

When you run the `claude` command for the first time, it will prompt you to log in to your Anthropic account. The full setup guide is available at docs.anthropic.com if you need more detailed instructions.

Once you're set up, you'll have Claude available directly in your terminal, ready to help with any coding project or task you're working on.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/924d1384c07723fa9e26.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Let's take a look at Claude Code. We'll do some setup, learn how it works, and see some advanced use cases. Claude Code is a terminal-based coding assistant. This is a program running in your terminal that can help with a wide variety of code-related tasks. To help you with coding projects, Claude Code has access to many different tools. So it has many basic tools like the ability to search, read, and edit files. But it also has many advanced tools like web fetching and terminal access. Finally, Claude Code can act as an MCP client. And you know what that means. It means it can consume tools that are provided by MCP

**00:36** — servers. So we can easily expand the capabilities of Claude Code by adding in some additional MCP servers. Let's now go through a little bit of setup and install Claude Code on your machine. Setup is easy. We're going to first install a copy of Node.js. You might already have Node installed on your machine, and to figure out whether or not you do, open up your terminal and execute the command NPM help. If you see a result come back, that means you probably already have Node installed. Once you have node installed, you'll do a NPM install command that will install Claude Code itself. Once installation is complete, run the command Claude at your terminal. This will

**01:12** — prompt you to log in to your Anthropic account. Now a full setup guide can be found at the official Anthropic documentation at docs.anthropic.com. Now I'm going to let you go through this setup process on your own, again, just these three steps right here. As soon as you are done, we're going to walk through a little project together and see what Claude Code can really do for us.

[← Precedente](072-anthropic-apps.md) · [Successiva →](074-claude-code-in-action.md)
