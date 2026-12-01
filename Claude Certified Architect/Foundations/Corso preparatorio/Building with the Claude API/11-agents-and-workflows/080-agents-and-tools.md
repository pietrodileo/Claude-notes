# Agents and tools

[← Indice del corso](../README.md)

**Sezione:** Agents and workflows · **Lezione 80 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287803) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Agents represent a shift from the structured workflows we've been working with. While workflows are perfect when you know the exact steps needed to complete a task, agents shine when you're not sure what those steps should be. Instead of defining a rigid sequence, you give Claude a goal and a set of tools, then let it figure out how to combine those tools to achieve the objective.

![](../../_assets/image/d0f4d88ef86662bfd404.jpg)

This flexibility makes agents attractive for building applications that need to handle varied, unpredictable tasks. You can create an agent once, ensure it works reasonably well, and then deploy it to solve a wide range of problems. However, this flexibility comes with trade-offs in reliability and cost that we'll explore later.

## How Tools Make the Agent

The real power of agents lies in their ability to combine simple tools in unexpected ways. Consider a basic set of datetime tools:

![](../../_assets/image/4a0dd70070bda7af3c08.jpg)

- `get_current_datetime` - Gets the current date and time
- `add_duration_to_datetime` - Adds time to a given date
- `set_reminder` - Creates a reminder for a specific time

These tools seem simple individually, but Claude can chain them together to handle surprisingly complex requests:

![](../../_assets/image/1d2ff7bf0e39e1d9dba3.jpg)

For "What's the time?", Claude simply calls `get_current_datetime`. But for "What day of the week is it in 11 days?", it chains `get_current_datetime` followed by `add_duration_to_datetime`. For setting a gym reminder next Wednesday, it might use all three tools in sequence.

Claude can even recognize when it needs more information. If you ask "When does my 90-day warranty expire?", it knows to ask when you purchased the item before calculating the expiration date.

## Tools Should Be Abstract

The key insight for building effective agents is providing reasonably abstract tools rather than hyper-specialized ones. Claude Code demonstrates this principle perfectly.

![](../../_assets/image/7eb35b40be8342977ffd.jpg)

Claude Code has access to generic, flexible tools like:

- `bash` - Run any command
- `read` - Read any file
- `write` - Create any file
- `edit` - Modify files
- `glob` - Find files
- `grep` - Search file contents

It notably doesn't have specialized tools like "refactor code" or "install dependencies." Instead, Claude figures out how to use the basic tools to accomplish these complex tasks. This abstraction allows it to handle countless programming scenarios that the developers never explicitly planned for.

## Best Practice: Combinable Tools

When designing agents, provide tools that Claude can combine in creative ways. For example, a social media video agent might include:

![](../../_assets/image/71e33fe528eb2e1c361a.jpg)

- `bash` - Access to FFMPEG for video processing
- `generate_image` - Create images from prompts
- `text_to_speech` - Convert text to audio
- `post_media` - Upload content to social platforms

This tool set enables both simple workflows (create and post a video) and more interactive experiences where the agent might generate a sample image first, get user approval, then proceed with video creation.

![](../../_assets/image/0fa77d429a2a66144043.jpg)

The agent can adapt its approach based on user feedback and preferences, something that would be difficult to achieve with a rigid workflow. This flexibility is what makes agents powerful for building dynamic, user-responsive applications.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/53ba78b4efb05e99982d.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Now that we have taken a look at several different workflows, we are going to pivot and start to discuss agents. Understanding agents is easiest if you think back to workflows, specifically when we would actually use them. Workflows were most effective when we knew the precise series of steps required to complete a given task. Agents, on the other hand, are more effective when we don't really know exactly what steps are required. So in these scenarios, we give Claude a task and a set of tools. And then we rely upon Claude to create a plan to complete the task using the given tools. This flexibility around agents is what makes them really attractive for building. The thought process is that you can make an agent, make

**00:36** — sure it works reasonably well, and then the agent can solve a wide variety of different tasks. However, there are some major drawbacks to this approach, which we will discuss in a little bit. A key aspect of agents is their ability to make use of tools in different combinations. So to help you understand this, I want to think back to an earlier example that we went through earlier on inside this course, where we put together three different tools. We created tools like Get Current Date Time, Add duration to Date Time, and Set Reminder. Each of these tools were rather simple in nature, but Claude was able to combine them in different, kind of surprising ways to achieve a wide variety of different tasks that we might not really have planned out ahead

**01:11** — of time. Let me show you some examples. So on the left hand side of this diagram, I've got some example tasks that we could feed into Claude along with those three different tools. And then on the right hand portion is a series of different tool calls that Claude might make to complete the given task. So for example, if we ask Claude what's the given time, easy enough, Claude can just call the get current date time tool by itself and answer the question. If we ask Claude what day of the week is in 11 days, it could first call get current date time and then add duration to date time. If we ask Claude to say, set a reminder to go to the gym next Wednesday, Claude could first figure

**01:47** — out the current day of the week, add a duration onto it, and then set a reminder for that particular day. Finally, Claude can also figure out when it needs some extra information in order to successfully call a tool. So if a user asks, when does my 90-day warranty expire? Well, there's really no guarantee that the user got the warranty today. So Claude might first ask the user for a bit of extra information, particularly when they actually obtain the warranty. Once the user gives them that information, then Claude can call add duration to date time and figure out when the warranty will expire. These are all examples of ways in which Claude can take a set of tools and combine them together in an interesting fashion in order to solve

**02:24** — a given task. And this is going to lead us into our first big lesson or understanding around agents. And that is that the set of tools we provide to an agent need to be a reasonably abstract. And a great example of this and to help you understand what I really mean hereby abstract is to go back and look at Claude code and specifically some of the tools that are provided to it. Claude Code gets access to a very small set of abstract tools. And when I say abstract, I mean generic or general or kind of vague in purpose. They are not hyper specialized in any way. So Claude Code gets access to tools like Bash in order to run commands, web fetch to

**03:00** — fetch URL, write to create a file, and so on. And Claude Code can figure out how to modify and add features to an existing codebase in really amazing ways by combining together these different tools. Claude Code does not have access to hyper-specialized tools that just fulfill one very specific task in one specific scenario. So for example, on the right-hand side of this diagram, these are all tools that Claude Code notably does not have. So there is no refactor tool that will just magically refactor a file. Instead, Claude Code should figure out how to make use of the tools on the left-hand side in order to refactor something. Likewise, there is no install dependencies tool. Instead,

**03:39** — Claude Code needs to read files to understand the project configuration and then run the bash tool to run the appropriate command to install the dependencies. The lesson that we can take from this is that whenever we create an agent, we want to make sure that we provide reasonably abstract tools that Claude can somehow figure out how to piece together in order to achieve some goal. So for example, if we go back to our example of building some kind of social media video creation agent, we might provide it for different tools. One might be Bash, which would give it access to FFmpeg. That's a commonly used CLI tool that you can use to generate videos, given some input images or videos or text or

**04:15** — audio and so on. We might also give it a generate image tool, a text to speech tool, just to augment the video generation process, and then finally, a post media tool so that it can take the generated content, whatever it made, and post that content to a social media account. Claude can use that set of tools in rather unexpected ways. So for example, it would enable a flow like what you see on the left-hand side, where a user might chat with our agent and ask it to create and post a video on Python programming. But this set of tools might also allow for more dynamic interactions with the user. For example, on the right-hand side, a user might ask for a video, but first ask the agent

**04:51** — to generate a sample cover image to use in the video. Then our agent could first generate an image, show it to the user, get the user's approval, and then go into the video generation process.

[← Precedente](079-routing-workflows.md) · [Successiva →](081-environment-inspection.md)
