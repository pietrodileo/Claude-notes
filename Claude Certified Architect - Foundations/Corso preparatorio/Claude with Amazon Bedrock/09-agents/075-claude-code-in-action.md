# Claude Code in action

[← Indice del corso](../README.md)

**Sezione:** Agents · **Lezione 75 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276811) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Claude Code isn't just a tool for writing code - it's designed to be your coding partner throughout an entire project lifecycle. From initial setup to deployment and maintenance, Claude can help with every step of software development.

![](../../_assets/image/474d053e713a2eab8a2e.png)

## The /init Command

When starting with a new project, the `/init` command is your first step. Claude Code will scan your codebase, noting project structure, dependencies, commands, and coding patterns. The findings get summarized in a `CLAUDE.md` file that Claude automatically reads in future conversations.

![](../../_assets/image/a49c7a62684dccc272d9.png)

You can have multiple CLAUDE.md files for different scopes:

- **Project** - checked into git, shared between engineers
- **Local** - not checked into git, your particular notes to Claude
- **User** - used across all projects

When running `/init`, you can add special directions for areas you want Claude to focus on. You can also use the `#` shortcut to add quick notes that get appended to your CLAUDE.md file.

## Common Workflows

Claude works best as an effort multiplier. The more context and structure you provide, the better results you'll get. Here are two effective approaches:

![](../../_assets/image/ac931bd8d35a8e354254.png)

### Planning-First Workflow

This three-step approach works well for complex features:

1. **Feed context into Claude** - Find files relevant to your feature and ask Claude to read them
2. **Tell Claude to plan a solution** - Describe what you want built, but specifically ask Claude not to write code yet
3. **Ask Claude to implement the solution** - Once you have a solid plan, Claude can write code based on the context and planning it already completed

For example, when building a document conversion tool, you might first ask Claude to examine existing tool examples and helper functions. Then ask it to plan out the implementation steps. Finally, request the actual code implementation.

### Test-Driven Development Workflow

![](../../_assets/image/a592fb729c86221540c2.png)

This approach requires more upfront effort but dramatically increases Claude's effectiveness:

1. **Feed context into Claude** - Share relevant files for your feature
2. **Ask Claude to think of test cases** - Tell Claude specifically not to write any code yet
3. **Ask Claude to implement those tests** - Select only the tests that look relevant to your feature
4. **Ask Claude to write code that passes the tests** - Claude will iterate on a solution until the tests pass

This workflow helps ensure your code is robust and handles edge cases you might not have considered initially.

## Practical Tips

Claude can handle routine development tasks beyond just writing code. You can ask it to:

- Set up project environments and install dependencies
- Stage and commit changes with descriptive commit messages
- Run test suites and interpret results
- Clear conversation history with `/clear` to reset context

Remember that Claude Code reads your CLAUDE.md file automatically, so any coding standards, project-specific notes, or architectural decisions you document there will influence all future interactions. This makes Claude increasingly effective as it learns more about your project's patterns and requirements.

#### Downloads

- [app_starter.zip
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276811)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/8a99af9323eea47bad31.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — To get you some hands-on experience with Claude Code, I created a small project for us to work on. You should find the source for this project in a zip file attached to this lecture. I would encourage you to download this zip, extract its contents, and then start up your code editor inside of this new project directory. I've already opened up the project inside of my editor. Once you have the project open, you might be tempted to look through the project contents, and maybe go through a little bit of setup, which is described inside the readme file. But before you do, there's something important I would like you to understand about Claude Code. Claude Code is not a tool that is just going to write code for you.

**00:35** — Naturally, it absolutely can, but that's not the only thing that Claude Code is about. Instead, you really want to view Claude Code as another engineer who's working on this project alongside you. Every task that you would normally go through on a normal project can really be fully delegated off to Claude. So this includes everything from initially setting up a project, to designing new features, to deployment, and to support. As we go through this project, we're going to leverage Claude heavily to aid us in various steps. We will use Claude to set up the project for us, to plan out a new feature, to write tests and code, and then later on, on a slightly different project,

**01:11** — I'll show you how we can use Claude Code to automatically discover and fix errors in a production environment. So let's get to it. Back inside my editor, I'm going to open up my terminal, and then launch Claude Code inside there by executing Claude. Then, once I have this open, I'm going to put in my first directive to Claude. I'm going to ask it to read the contents of the README file, and go through any setup directions that are listed inside of here. I will ask Claude to read the contents of the README file and execute these setup directions listed in it. Claude will then use a variety of different tools to read that file and then execute a series of different commands.

**01:47** — It will create a new virtual environment, activate the environment, and then install some dependencies. Once that is complete, we are going to run a command that will help Claude get a better understanding of our project. We're going to do so by running the init command. This is a command that we're going to execute inside of Claude Code itself. When you execute this command, Claude will automatically scan your code base to understand your project's general architecture, coding style, and so on. Once complete, Claude will write all of its findings into a special file named Claude.md. Whenever we run Claude again in the future, this file will be automatically included as context.

**02:22** — Just so you know, there are three different Claude files. Project, local, and user. We're going to see some references to these in a minute, so we'll discuss what they're all about then. Whenever you run this init command, you can also optionally add in some special directions for some areas for Claude to focus on. So let's try this out right now and see what is generated for our project. I'm going to run the init command, and when I do, I'm going to pass in some special instructions. I'm going to ask Claude to include some detailed notes on defining MCP tools. Once it is all done, I'm going to take a look at the newly generated Claude.md file. So this is a summary of what Claude thinks of our code base.

**03:00** — At the top, it will list out some important commands that it might need to run in the future. We'll get some listing around our coding style that we've used inside this project, and then as I specially requested, it also included some information around defining MCP tools. As I mentioned a moment ago, this file is going to be included as context for Claude in any follow-up request we make in the future. Now, projects change over time. We might change our coding style or add in some additional commands. So if that ever happens, we can very easily manually edit this file, or we can choose to rerun the init command. If you rerun this command, Claude will update the contents of the Claude.md file.

**03:36** — Finally, as a very small shortcut, we can put in a pound and then type in some specific note that we want to be appended into the contents of that file. So we can use this as a tool to give very specific small directions to Claude that will be included in all follow-up requests. So for me, I might add in a direction here that says something like always apply appropriate types to function arcs. If I run that, I'll then be asked where I want to add this little note. This is where we see that project memory, local memory, and user memory appear. In my case, this is a note that I want to be shared with everyone who is working on this project,

**04:12** — so I will add it to project memory. Once I add that in, I can then check the contents of my Claude.md file, and either somewhere under a code style or perhaps at the very bottom, I'll probably see whatever note I just added in. At this point, we have added a new file to our project, and this project is being managed by Git. So normally, we would open up our terminal, stage this new file that we just created into Git and then commit those changes. We could do all that manually, but it'd be a lot faster if we just ask Claude to do it for us. So I'll ask Claude to stage and commit all changes. Claude will then take a look at all the different changes

**04:48** — we have made to the code base, write a descriptive commit message, and commit those files. Next up, I would like to show you some techniques for increasing Claude's effectiveness when writing code. We are going to add a new feature into this project. As a reminder, this project is a very small, very simple MCP server. We are going to ask Claude to add in a new tool to the server that will read a Word document or a PDF file and convert the contents to Markdown. Now, we absolutely could just type in directions for that to Claude, something like make a Word doc plus PDF file to Markdown conversion tool. But before doing that, I want you to know that we can dramatically increase

**05:25** — the effectiveness of Claude by putting in a little bit more effort. So let me show you how. Think of Claude code as being an effort multiplier. If you put a little effort into how you direct Claude, you will get back significantly better results. I'm going to show you two different workflows, two different ways of instructing Claude on how to approach a task. Both of these workflows require a little bit of effort on your side, but they allow Claude to tackle much more complex problems. In this first workflow, we're going to go through three distinct steps. First, we're going to identify some areas of our code base that we know are relevant to a feature

**06:01** — that we are trying to work on. We're then going to ask Claude to specifically read and analyze those files. Second, we're going to tell Claude about the feature we want to build and ask it to plan out a solution. So the steps will actually go through to implement whatever feature or problem you're trying to solve. And then finally, after Claude has gone through that planning step, we will ask Claude to actually implement these solution. Let me show you how we would do this for our particular feature of adding in some new document conversion tool. So first, I'm going to go through my code base and identify some different relevant files. You'll notice there is a tools directory and inside there is a math.py file.

**06:38** — This is an example of a tool that has already been put together. So this might be some file that is relevant for the feature that we are trying to build just because it gives Claude a better idea of how to author a tool. Second, we might ask Claude to take a look at the document.py file, which includes a very helpful function, binary document to markdown. So this will take in some amount of binary data and convert it to markdown. So we can tell Claude to take a look at these files and Claude will get a better idea of how to write a tool in the first place and then how to actually do the conversion. So I'm going to add in some instructions to Claude

**07:13** — and ask it to just read the contents of those files. Next, I'm going to ask Claude to plan out the implementation of a new tool called document path to markdown, which will take in a path to a PDF or Word document, read the file, convert the contents to markdown and return the result. I'm also going to tell Claude specifically to just plan the feature out and not to write any code just yet. In response, Claude is going to give us a pretty well detailed plan that's going to go through a couple of different steps that will be required to implement this entire thing. Finally, I

[← Precedente](074-claude-code-setup.md) · [Successiva →](076-enhancements-with-mcp-servers.md)
