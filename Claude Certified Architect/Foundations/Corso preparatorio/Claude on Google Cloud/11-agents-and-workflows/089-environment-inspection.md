# Environment inspection

[← Indice del corso](../README.md)

**Sezione:** Agents and workflows · **Lezione 89 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289237) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Claude operates blindly - it needs to be able to observe the environment around it to understand the results of its actions. This concept, called environment inspection, is crucial for building effective AI agents.

## Why Environment Inspection Matters

Think about Claude's perspective when using computer tools. When it clicks a button or types text, the interface changes, but Claude doesn't inherently know how. A button click might navigate to a new page or open a menu. Without being able to "see" what happened, Claude can't determine if its action was successful or plan its next move effectively.

![](../../_assets/image/e4bc4a581deb9b0e3a0b.png)

This is why computer use tools automatically return screenshots after each action. Claude uses these visual snapshots to understand the new state of the environment and gauge its progress toward completing tasks.

## Reading Before Writing

The same principle applies to file operations. Before Claude can modify code, it needs to understand what currently exists in the file. This might seem obvious, but it's a critical step that many developers overlook when building agents.

![](../../_assets/image/16e99523f8bf91a7ecb0.png)

In this example, Claude first reads the contents of `main.py` to understand the current structure before safely adding new routes. This inspection step prevents errors and ensures the modifications fit properly with existing code.

## Practical Applications

Environment inspection becomes especially valuable in complex workflows. Consider an agent that creates videos and posts them to social media. The agent might need to:

- Generate video content using various tools
- Verify the output quality and timing
- Check that audio and visual elements align correctly
- Confirm successful posting to social platforms

## System Prompts for Inspection

You can guide Claude to inspect its environment through system prompts. For a video creation agent, you might include instructions like:

- Use the bash tool to run whisper.cpp and generate caption files with timestamps to verify dialog placement
- Use FFmpeg to extract screenshots from the video at regular intervals to confirm visual quality
- Check file sizes and formats before attempting uploads

These inspection steps help Claude catch errors early and ensure the final output meets expectations. By building environment inspection into your agents, you create more reliable and self-correcting systems that can handle unexpected results gracefully.

Remember: every action an agent takes should be followed by some form of verification or inspection to confirm the desired outcome was achieved.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/5f64e3177ee7687c8e15.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — The next idea around agents that we are going to discuss is environment inspection. When we were taking a look at computer use previously, you might recall something interesting. After every single action that we saw logged out on the left hand side, like typing or moving the mouse, we always seem to see a screenshot immediately after, and that's what I'm showing you in this diagram right here. Claude, attempted to type out some text, and we see that logged in the first panel up here, and then right after it, we saw a screenshot appear immediately. I'd like you to look at computer use from Claude's perspective. Claude attempts to type or click somewhere and presumably the page is going to change, but Claude doesn't really understand

**00:35** — how. Clicking on a button might navigate to a new page or it might open up a menu. In order to understand the result of any action it took, Claude needed a screenshot to understand the new state or the environment that it was in. This same idea holds for any agent that we assemble. After taking inaction, and sometimes before taking inaction, Claude really needs a way of evaluating the result of the action, often beyond whatever just a tool returns. By helping Claude understand its environment, it can better gauge its progress towards completing a task, and also better deal with unexpected results or errors. We can see a very similar idea when we make use of Claude

**01:12** — code. So in this screenshot, at the very top, I've asked Claude to update the main.py file. Now, the task I've given Claude here of adding in an additional route is really simple. But before we can ever modify that file in any way, this is going to seem really obvious. Well, Claude needs to understand what the current code is inside the file first. So Claude needs some way of reading the contents of a file. Now again, I know it seems really obvious, but I would encourage you to think about this idea around reading a file before writing to it anytime you're building an agent of your own. This idea is even applicable to our social media video agent. So whenever

**01:48** — we make a request off to Claude, we might give it a task like create a video on Python and post it to my social media account, along with our list of tools. Then we might provide some special instructions inside of a system prompt, helping Claude understand how can inspect its environment after generating a video. Personally, if I was relying upon Claude to use FFmpeg to generate a video, I would kind of expect it to maybe sometimes make mistakes around the placement of dialogue. So specifically, when audio clips would play, that it generated using some text-to-speech functionality. To help Claude better understand its progress around completing a task when making one of these videos, I might

**02:23** — give it some instructions to make use of the BASH tool specifically to run a program called, specifically Whisper CPP. This is a program we can use to generate caption files automatically out of a video. And those caption files have timestamps inside them, so Claude could use this program to make sure the dialog was placed correctly. We might also advise Claude to use the bash tool to run ffimpeg, which has the ability to extract screenshots out of a video. We might tell Claude to extract a screenshot from every second or every 10 seconds, and take a look at the screenshots just to make sure that the video looks as it kind of expects it to look. This allows Claude

**02:58** — to inspect the results of its actions, the actual video I created, and make sure that it's completing the task as it should.

[← Precedente](088-agents-and-tools.md) · [Successiva →](090-workflows-vs-agents.md)
