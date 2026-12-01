# How Computer Use works

[← Indice del corso](../README.md)

**Sezione:** Agents · **Lezione 80 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276805) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Computer use in Claude works exactly like regular tool use - it's built on the same foundation you're already familiar with. The key difference is that instead of calling a weather API or database function, Claude is making requests to control a computer interface.

## Tool Use Refresher

Before diving into computer use, let's quickly review how standard tool use works. When you want Claude to use a tool, you send a request that includes both a user message and a tool schema. The tool schema describes the additional functionality you want to expose to Claude.

![](../../_assets/image/ce3a218c84a21685bf9f.png)

Here's the typical flow:

1. You send Claude a question along with available tool schemas
2. Claude analyzes the request and decides it needs to use a tool
3. Claude responds with a tool use request containing the tool name and required inputs
4. Your server executes the tool function and returns the result
5. You send the tool result back to Claude

![](../../_assets/image/0d1becad922737cc411f.png)

For example, if you ask about weather in San Francisco, Claude might call a `get_weather` function with the location parameter, your server fetches the weather data, and you return the result to Claude.

![](../../_assets/image/7b465c017573ac5f428d.png)

## Computer Use: Same Flow, Different Tool

Computer use follows this exact same pattern. The difference is in what the "tool" actually does - instead of fetching weather data, it simulates computer interactions like mouse clicks and keyboard input.

![](../../_assets/image/e01f6d41c71a47ce7923.png)

When you enable computer use, you send Claude a special tool schema that gets automatically expanded behind the scenes. What starts as a simple schema on your end becomes a comprehensive interface that tells Claude it can perform actions like:

- Mouse movements and clicks
- Keyboard input and key combinations
- Taking screenshots
- Scrolling and other interface interactions

![](../../_assets/image/1fafcb96d24719a606d8.png)

The tool schema you send is minimal, but it automatically converts into a detailed specification that includes all the computer interaction capabilities Claude needs.

![](../../_assets/image/596db911c2d9b05cc974.png)

## The Technical Implementation

To make computer use work, you need a computing environment that can programmatically execute the actions Claude requests. The reference implementation uses a Docker container running Firefox, along with code that can simulate keypresses and mouse movements.

When Claude decides to interact with the computer, it sends a tool use request just like any other tool. Your server receives this request and executes the corresponding action in the containerized environment - whether that's clicking a button, typing text, or taking a screenshot.

The important thing to understand is that Claude isn't directly controlling a computer. It's making tool requests, and your infrastructure translates those requests into actual computer interactions.

## Getting Started

You don't need to build this infrastructure from scratch. Anthropic provides a reference implementation that handles all the complex parts for you.

![](../../_assets/image/a14175534951c4b6bf6e.png)

To set up computer use, you need:

1. A Docker runtime installed on your system
2. An AWS profile configured locally (usually "default")
3. The reference implementation from the Anthropic quickstarts repository

Once you have these prerequisites, you can start the Docker container with a single command. This gives you access to the same interface shown in the demonstrations - a chat interface on the left where you can talk to Claude, and a browser environment on the right where Claude can interact with web pages and applications.

![](../../_assets/image/5046c23249333739b1f5.png)

The setup process is straightforward, and the full setup guide is available in the Anthropic quickstarts repository on GitHub. This reference implementation provides everything you need to start experimenting with Claude's computer use capabilities in a safe, contained environment.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/2a4a44d9a247057de7e5.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Now that we have seen a demonstration of computer use, let's get a better understanding of how computer use actually works behind the scenes. To help you understand computer use, we're going to first get a quick reminder on how tool use works with Claude. So whenever we want to use a tool, we will make a request off to Claude including a user message and some tool schema. This tool schema describes some additional functionality that we want to expose to Cl aude. So in this example, I might send across a tool schema of something like get weather that would presumably allow Claude to affect some weather in a particular location like maybe San Francisco. Claude is going to take a look at the user's message and realize that it can't really answer

**00:36** — the question by itself, so it's going to decide to use that get weather tool. To use the tool , Claude will respond with a tool use part. So this will have a tool use ID, a name, and some input that it wants to feed into the tool. In this case, it would probably be a location of San Francisco. Then our server is going to have some amount of code written by you and me that will receive that location and then return the current weather at that spot. We're then going to take that result and send it back to Claude inside of a tool result part. So we can summarize this entire process in a diagram like this. We initially send Claude some kind of question and a list of

**01:12** — tools. Claude decides to use a tool. We run some code or do something on Claude's behalf and then send the result back to Claude. It turns out that computer use follows the exact same flow because computer use itself is actually implemented with this exact same tool system. So here's how computer use actually works. We send a request off to Claude that includes a very special tool schema. The schema we send is very small. It's exactly what you see on the left hand side and it doesn't match the typical structure of a tool schema. Behind the scenes, this schema will be expanded into a much, much larger structure like the one you see on the right. And this larger structure is what actually gets fed

**01:48** — into Claude. This large schema tells Claude that it can call an action function. And that the action function takes arguments like mouse move, left click, screenshot, and more. Claude might then decide to make use of that tool in some way. So it will send a tool use part back to us. Remember what we saw a moment ago with the get weather function. Whenever Claude decides to use a tool, it is up to us, the developers, to actually fulfill Claude's tool use request in some way. So to simulate a computing environment for Claude, we can set up a Docker container running some program that can programmatically execute key presses and mouse movements. Once we

**02:24** — execute the requested key press or mouse movement, we then send a response back to Claude. So to summarize, this is exactly what's going on behind the scenes with computer use. Claude isn't actually directly manipulating a computer. Instead, computer use is implemented using the tool system, and it is up to us to provide the actual computing environment. The last thing I'd like to do is tell you how you can get started with computer use on your own. Luckily, you do not have to create that Docker container from scratch on your own. Anthropic has already implemented a reference implementation. This is a Docker container that already contains code to receive tool request from Cl

**03:00** — aude and execute programmatic mouse movements and key presses inside of the container. I've provided a link to the reference implementation on the left hand side. Setting up this implementation is really easy. All you need to do is get a Docker implementation. You might already have one installed. You then also need a local AWS profile. And once you have both of those, you'll execute a simple Docker command. And that's going to give you access to the same interface I showed you just a moment ago. You can then chat directly with Claude on the left hand side of the screen and test out Claude's computer use functionality.

[← Precedente](079-computer-use.md) · [Successiva →](081-qualities-of-agents.md)
