# Routing workflows

[← Indice del corso](../README.md)

**Sezione:** Agents and workflows · **Lezione 87 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289242) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When building AI applications, you'll often need different approaches for different types of user requests. A routing workflow solves this by categorizing user input first, then directing it to specialized processing pipelines.

## The Problem with One-Size-Fits-All Prompts

Consider a social media marketing tool that generates video scripts from user topics. If someone enters "programming" versus "surfing", you'd want very different outputs:

- **Programming topic** - Educational script with clear definitions, examples, and structured explanations
- **Surfing topic** - Entertainment-focused script with engaging hooks and trendy language, not technical definitions

![](../../_assets/image/6c78544a1c01bc44cf0d.png)

Using the same generic prompt for both topics would produce mediocre results that don't match the content's natural style.

## Setting Up Content Categories

Start by defining the different types of content your application might need to handle. For video scripts, you might use categories like:

- Entertainment
- Educational
- Comedy
- Personal vlog
- Reviews
- Storytelling

![](../../_assets/image/4fa313a7f7bdf11df879.png)

## Creating Specialized Prompts

For each category, write a specific prompt that captures the right tone and approach. Here's what the educational prompt might look like:

`Develop a clear, engaging script about [TOPIC] that transforms complex information into digestible insights using relatable examples and thought-provoking questions.`

Compare that to an entertainment prompt:

`Write a high-energy, culturally-relevant script about [TOPIC] using trendy language and engaging hooks that balance entertainment value with insider insights.`

## The Two-Step Process

A routing workflow uses two separate calls to Claude:

### Step 1: Categorization

Send the user's topic to Claude with a categorization prompt asking it to classify the content type.

![](../../_assets/image/8ce3d24bc242c202028b.png)

For example, "Python functions" would likely be categorized as "Educational".

### Step 2: Specialized Processing

Based on Claude's categorization, use the appropriate specialized prompt to generate the actual content.

![](../../_assets/image/f5b4c22b820f2a32a31b.png)

## Routing Workflow Architecture

The general pattern looks like this:

![](../../_assets/image/ad56db82857df9cb15e9.png)

1. User provides input
2. Router (usually Claude) categorizes the request
3. Input gets forwarded to exactly one specialized pipeline
4. Each pipeline has its own workflow, prompts, or tools

## Key Benefits

- **Better output quality** - Each category gets prompts designed for that specific use case
- **Specialized tools** - Different categories can use different APIs, databases, or processing steps
- **Scalable design** - Easy to add new categories without affecting existing ones
- **Cost efficiency** - Only run the processing that's actually needed

## When to Use Routing

Routing workflows work best when:

- Your application handles distinctly different types of requests
- Different request types need different processing approaches
- You want to optimize for quality over simplicity
- You can clearly define 3-10 meaningful categories

The upfront complexity of building multiple specialized pipelines pays off with significantly better results than trying to handle everything with a single generic approach.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/8ef4db85db5c8833f5e0.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Our next workflow is going to show us one way of improving this social media marketing tool. So once again, we'll imagine that a user is going to enter in a topic, we're then going to produce some videos somehow, and post them to a user's social media account. Now, there's something I really want you to think about about the script generation process. In other words, the actual tone and language used in these different videos. Given two different topics, such as programming on the left hand side, and maybe surfing on the right hand side, we would really expect to get video scripts that are very, very different in nature. So on the left hand side with programming, we would want to get a lot of information, carefully explain

**00:35** — definitions, and probably just overall a video that is meant to be educational in nature. And if user entered in surfing as a topic, we would probably want to get back a very different video script. Probably something that is much less educational in nature and doesn't have a long definition on what surfing is or anything like that. So let me show you a workflow that we could use to make sure that a given topic will result in a video script that fits the nature of that topic really well. First, we would sit down and think about all the different possible genres of videos that users might ask us to create. So we might decide that the topics that users are going to give to us are going to fit into one of six different

**01:12** — genres. Entertainment, educational, comedy, and so on. So in our example back over here, programming might be educational and surfing might be entertainment. Then for each of these different genres, we might write out a script generation prompt. So if someone asks for a topic that we categorize as being educational in nature, we would ask Claude to write a script using this prompt right here. And the prompt is asking Claude to make a clear, engaging script that has some interesting examples and interesting questions and so on. If the user gives us a topic of surfing, we might categorize that as being entertainment. So then we would take this prompt

**01:48** — right here, put in the topic as surfing and feed the whole prompt into Claude and ask Claude to write a script about surfing that maybe has some trendy language and engaging hooks and so on. So let me show you what this entire flow would look like in practice. We would initially send a request off to Claude that contained just the topic the user had entered, maybe something like Python functions, and ask Claude to categorize this topic into one of our different categories that we just came up with. In this scenario, Python functions might be most closely related to the category of educational. So then we would take this response from Claude and then make a follow up request asking Claude to write a

**02:24** — script that has some clear, engaging information about Python functions that has thought provoking examples. And then presumably we would get back some script with those different qualities and a tone appropriate for an educational video. This is an example of a routing workflow. In a routing workflow, we are going to take the user's original input and feed it into a routing step. This routing step will probably be a call to Claude itself, asking Claude to categorize the user input or task in some way. Then, depending upon Claude's answer, we're going to forward the user's input onto some very particular follow up processing pipeline. So maybe

**03:00** — this one right here, or this one right here, or this one right here, and so on. But probably only one of these different three. Each of these different routing options might have a different workflow implemented inside of it or a customized prompt or a customized set of tools that are specialized for handling the exact task that the user is asking for.

[← Precedente](086-chaining-workflows.md) · [Successiva →](088-agents-and-tools.md)
