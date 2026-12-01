# Environment inspection

[← Indice del corso](../README.md)

**Sezione:** Agents and workflows · **Lezione 81 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287798) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When building AI agents, one crucial concept often gets overlooked: environment inspection. Claude operates blindly - it needs to be able to observe and understand the results of its actions to work effectively.

## Why Environment Inspection Matters

Think about how Claude works with computer use. Every time Claude performs an action like typing text or clicking a button, it immediately receives a screenshot to understand what happened. This isn't just a nice-to-have feature - it's essential.

![](../../_assets/image/75c852dd26f2a1873a1e.jpg)

From Claude's perspective, clicking a button could navigate to a new page, open a menu, or trigger any number of changes. Without being able to see the results, Claude has no way to understand whether its action succeeded or what the new state of the environment looks like.

## Reading Before Writing

This same principle applies to file operations. Before Claude can modify any file, it needs to understand the current contents. This might seem obvious, but it's a pattern you should always follow when building agents.

![](../../_assets/image/b57bccbe913cb71564e8.jpg)

In the example above, when asked to add a new route to a Python file, Claude first reads the existing code to understand the current structure. Only then can it safely make the requested changes without breaking existing functionality.

## System Prompts for Environment Inspection

You can guide Claude to inspect its environment through system prompts. For complex tasks like video generation, this becomes especially important.

![](../../_assets/image/ee55f0dff110a3cc5a5c.jpg)

Consider a video creation agent that needs to:

- Generate video content using tools like FFmpeg
- Verify that audio dialogue is placed correctly
- Check that visual elements appear as expected

You might include system prompt instructions like:

- Use the bash tool to run whisper.cpp and generate caption files with timestamps to verify dialogue placement
- Use FFmpeg to extract screenshots from the video at regular intervals to visually inspect the output
- Compare the generated content against the original requirements

## Benefits of Environment Inspection

When Claude can inspect its environment, several things improve:

- **Better progress tracking** - Claude can gauge how close it is to completing a task
- **Error handling** - Unexpected results can be detected and corrected
- **Quality assurance** - Output can be verified before considering a task complete
- **Adaptive behavior** - Claude can adjust its approach based on what it observes

## Practical Implementation

When designing your own agents, always ask: "How will Claude know if this action worked?" Whether you're working with files, APIs, or user interfaces, provide tools and instructions that let Claude observe the results of its actions.

This might mean:

- Reading file contents before modifications
- Taking screenshots after UI interactions
- Checking API responses for expected data
- Validating generated content against requirements

Environment inspection transforms Claude from a blind executor of commands into an agent that can truly understand and adapt to its working environment.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/7336e1ec9ea17d5a8fde.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — The next idea around agents that we are going to discuss is environment inspection. When we were taking a look at computer use previously, you might recall something interesting. After every single action that we saw logged out on the left hand side, like typing or moving the mouse, we always seem to see a screenshot immediately after, and that's what I'm showing you in this diagram right here. Claude, attempted to type out some text, and we see that logged in the first panel up here, and then right after it, we saw a screenshot appear immediately. I'd like you to look at computer use from Claude's perspective. Claude attempts to type or click somewhere and presumably the page is going to change, but Claude doesn't really understand

**00:35** — how. Clicking on a button might navigate to a new page or it might open up a menu. In order to understand the result of any action it took, Claude needed a screenshot to understand the new state or the environment that it was in. This same idea holds for any agent that we assemble. After taking inaction, and sometimes before taking inaction, Claude really needs a way of evaluating the result of the action, often beyond whatever just a tool returns. By helping Claude understand its environment, it can better gauge its progress towards completing a task, and also better deal with unexpected results or errors. We can see a very similar idea when we make use of Claude

**01:12** — code. So in this screenshot, at the very top, I've asked Claude to update the main.py file. Now, the task I've given Claude here of adding in an additional route is really simple. But before we can ever modify that file in any way, this is going to seem really obvious. Well, Claude needs to understand what the current code is inside the file first. So Claude needs some way of reading the contents of a file. Now again, I know it seems really obvious, but I would encourage you to think about this idea around reading a file before writing to it anytime you're building an agent of your own. This idea is even applicable to our social media video agent. So whenever

**01:48** — we make a request off to Claude, we might give it a task like create a video on Python and post it to my social media account, along with our list of tools. Then we might provide some special instructions inside of a system prompt, helping Claude understand how can inspect its environment after generating a video. Personally, if I was relying upon Claude to use FFimPig to generate a video, I would kind of expect it to maybe sometimes make mistakes around the placement of dialogue. So specifically, when audio clips would play, that it generated using some text-to-speech functionality. To help Claude better understand its progress around completing a task when making one of these videos, I might

**02:23** — give it some instructions to make use of the BASH tool specifically to run a program called, specifically Whisper CPP. This is a program we can use to generate caption files automatically out of a video. And those caption files have timestamps inside them, so Claude could use this program to make sure the dialog was placed correctly. We might also advise Claude to use the bash tool to run ffimpeg, which has the ability to extract screenshots out of a video. We might tell Claude to extract a screenshot from every second or every 10 seconds, and take a look at the screenshots just to make sure that the video looks as it kind of expects it to look. This allows Claude to

**02:58** — inspect the results of its actions, the actual video I created, and make sure that it's completing the task as it should.

[← Precedente](080-agents-and-tools.md) · [Successiva →](082-workflows-vs-agents.md)
