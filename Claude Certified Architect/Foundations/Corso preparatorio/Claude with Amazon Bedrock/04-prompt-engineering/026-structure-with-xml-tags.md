# Structure with XML tags

[← Indice del corso](../README.md)

**Sezione:** Prompt engineering · **Lezione 26 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276744) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When you're building prompts that include a lot of content, Claude can sometimes struggle to understand which pieces of text belong together or what different sections are supposed to represent. XML tags provide a simple way to add structure and clarity to your prompts, especially when you're interpolating large amounts of data.

## Why Structure Matters

Consider a prompt where you need to analyze 20 pages of sales records. Without clear boundaries, Claude might have trouble distinguishing between your instructions and the actual data you want analyzed.

![](../../_assets/image/7afaa099b4da77f9d743.png)

The example above shows how unclear boundaries can make it difficult for Claude to parse your intent. By wrapping the sales records in XML tags, you create clear separation between different parts of your prompt.

## Using XML Tags for Clarity

XML tags act as delimiters that help Claude understand the structure of your prompt. You can create custom tag names that describe the content they contain:

```
<sales_records>
{sales_records}
</sales_records>
```

The tag names don't need to follow any official XML specification - you're free to create descriptive names like `sales_records`, `data`, or `records`. More specific names generally work better than generic ones.

## A Practical Example

Here's a clear example of why XML tags make a difference. In the "Not Great" version, it's unclear what content represents the buggy code versus the documentation:

![](../../_assets/image/46e78d032528fa594293.png)

The improved version uses XML tags to clearly separate the different types of content:

```
<my_code>
from datavortex import Pipeline, DataSource

def process_data(input_file, output_file):
    pipeline = Pipeline()
    source = DataSource.from_csv(input_file)
</my_code>

<docs>
# Creating a data source from data vortex
csv_source = DataSource.from_csv("data.csv")
</docs>
```

Now Claude can easily distinguish between the code that needs debugging and the documentation that should guide the debugging process.

## Applying Structure to Your Prompts

Even when your interpolated content isn't massive, XML tags can still improve clarity. For example, when generating meal plans, you can group athlete information together:

```
<athlete_information>
- Height: {prompt_inputs["height"]}
- Weight: {prompt_inputs["weight"]}
- Goal: {prompt_inputs["goal"]}
- Dietary restrictions: {prompt_inputs["restrictions"]}
</athlete_information>
```

This makes it crystal clear to Claude that this block contains external input about the athlete that should inform the meal plan generation.

## When to Use XML Tags

XML tags are most useful when:

- You're including large amounts of context or data
- Your prompt contains multiple distinct types of content
- You want to make the boundaries between different sections obvious
- You're interpolating content that might be confused with your instructions

While you might not see dramatic improvements with simple prompts, XML tags serve as delimiters that help Claude better understand your intent, leading to more consistent and accurate responses.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/c8ef5010671a8aab92d1.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — The next topic we are going to examine is the idea of providing structure in your prompt by using XML tags. Now, let me give you a little bit of backstory on this. Very often, whenever we write out a prompt, we're going to interpol ate some amount of content into it, and we've been doing that already. Inside of our example, we have been interpolating some height, weight , goal, and restrictions. Now, each of these values are rather small, but it's entirely possible that we might eventually write a prompt where we need to put in a lot of content into a prompt. For example, examine the prompt on the right hand side. We might decide to paste in 20 pages of sales records and try to get Claude to analyze

**00:35** — them in some way. Whenever we dump a lot of content into a prompt, it can be a little bit challenging for Claude to figure out exactly what text really means what or how text is actually grouped together. One way that we can make the structure of our prompt a little bit more obvious is by wrapping different pieces of content in XML tags. For example, I might provide a little bit more structure to this prompt on the right by wrapping the sales records right here with an XML tag of sales records, like so. Now there is no official XML tag called specifically sales records.

**01:13** — This is a name of a tag that I just made up that will probably give Claude a little bit of insight into the nature of the content that exists inside these tags. I could have just as well called this records or perhaps even data. But of course, being a little bit more specific here is definitely better. So providing a tag of something like sales records would probably get us the best output. I want to make sure it's really clear why XML tags like this are necessary. So let me show you a little exaggerated example. In the prompt on the left hand side, I have a leading line of debug my code below using the provided documentation.

**01:48** — So this kind of implies two things. It implies that underneath this header statement right here, I have some amount of code that was written by me that is buggy and some amount of documentation as well. And if you just look at the code that's listed out here, it's absolutely not very clear what content is the code and what content is the actual documentation. One way that we could clarify this to Claude would be to wrap each chunk of code with appropriate XML tags. For example, on the right hand side, I might wrap my code with some XML tags that simply say my code being very direct and obvious, and then the code that represents some amount of documentation in a docs tag, again, being very clear and obvious.

**02:28** — Now it is much easier for Claude to understand what code it is trying to debug and which code provides some source of documentation. Let's take this idea of providing structure via XML tags and try to use it to improve our prompt that we are working on back inside of our notebook. Now unfortunately in this particular scenario, we don't really have a big blob of content that we really need to delineate in any way. All of our interpolated content, like the height, weight, goal, and restrictions are sufficiently short that Claude is probably not going to be confused by them in any way. Regardless, we can still use some XML tags to make it really clear that this is some kind of external input or maybe some information about the athlete that

**03:07** — should be considered when generating the meal plan. So we might decide to wrap this entire block right here with some XML tags that just make it really clear that this is information about the athlete. So I might put in tags like athlete information and then a closing tag on the other side. Now let's try to measure and see whether or not this has any kind of impact on the quality of output. So I'm going to rerun the cell, I'll go down to my eval cell and run this one, and then you might recall that before adding in those XML tags, I had a score of 7.3. So let's see if we go up or down.

**03:42** — And I end up going up quite a bit. Now you probably are not going to see an improvement quite this large . As a reminder, I'm using a little bit more simple and basic model just so I get some exaggerated returns in these improvements to the prompt. So if you do not see quite a big a jump in quality, that is totally fine.

[← Precedente](025-being-specific.md) · [Successiva →](027-providing-examples.md)
