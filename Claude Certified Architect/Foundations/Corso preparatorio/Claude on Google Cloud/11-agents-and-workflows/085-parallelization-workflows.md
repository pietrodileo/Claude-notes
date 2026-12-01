# Parallelization workflows

[← Indice del corso](../README.md)

**Sezione:** Agents and workflows · **Lezione 85 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289236) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When building AI applications, you'll often encounter tasks that seem straightforward but become complex when you try to handle everything in a single request. Let's explore a workflow pattern that can help you break down complex tasks and get better results from Claude.

## The Problem with Complex Single Requests

Imagine you're building a material designer application where users upload images of parts and get recommendations for the best material to use. Your first instinct might be to send the image to Claude with a simple prompt asking it to choose between metal, polymer, ceramic, composite, elastomer, or wood.

![](../../_assets/image/2315b9dae4d5e0bcd77a.png)

This basic approach might work, but you're asking Claude to do a lot of analysis without giving it proper guidance. A natural improvement would be to expand the prompt with detailed criteria for each material type.

![](../../_assets/image/22988221c6c7e0330a31.png)

However, this creates a new problem: you end up with an enormous prompt that can confuse Claude because it has to juggle multiple complex analyses simultaneously. The model might get distracted trying to consider all the different pros and cons of each material at once.

## A Better Approach: Parallelization

Instead of cramming everything into one request, you can split the task into multiple specialized requests that run in parallel. Here's how it works:

![](../../_assets/image/a8b237718626c0789077.png)

Send the same image to Claude multiple times, but with different specialized prompts. Each request focuses on evaluating the part for just one material type:

- One request analyzes suitability for metal
- Another evaluates polymer options
- A third considers ceramic materials
- And so on for each material type

Each prompt can be highly specialized for its specific material, including relevant criteria like strength requirements, temperature resistance, or manufacturing constraints.

## Aggregating the Results

Once you receive all the individual analysis results, you make a final request to Claude that acts as an aggregator. This request takes all the specialized analyses and asks Claude to compare them and make a final recommendation.

![](../../_assets/image/01f0a883d306a7bb545c.png)

Now Claude doesn't need to worry about comparing materials from scratch. Instead, it can focus on evaluating the analysis results and identifying the most promising option based on the detailed evaluations you've already gathered.

## The Parallelization Pattern

This approach follows a general pattern called parallelization workflow:

![](../../_assets/image/85633c194928d6b1ef23.png)

1. **Split** a single complex task into multiple specialized sub-tasks
2. **Run** the sub-tasks in parallel (simultaneously)
3. **Aggregate** the results together in a final step

The key insight is that the parallelized sub-tasks don't need to be identical. Each can have a specialized prompt, different tools, or unique approaches tailored to its specific purpose.

## Benefits of Parallelization

This workflow pattern offers several advantages:

- **Focused attention:** Claude can concentrate on one specific analysis at a time instead of juggling multiple complex considerations
- **Easier optimization:** You can improve and test the prompt for each sub-task independently
- **Better scalability:** Adding new material types or criteria doesn't complicate existing sub-tasks
- **Faster execution:** Since the sub-tasks run in parallel, the total time is often less than a sequential approach

## When to Use This Pattern

Parallelization works well when you have a complex task that can be broken down into independent sub-problems. Look for situations where you're asking Claude to consider multiple options, perform several types of analysis, or handle different aspects of the same problem simultaneously.

The pattern is especially useful when each sub-task benefits from specialized prompting or when you want to ensure thorough coverage of different possibilities without overwhelming the model with too much complexity at once.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/d646692fc53b7b0e74a1.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Thank you. Let's take a look at another workflow. We're going to change up our application a little bit this time around. We're still going to ask the user to drag and drop an image of a part onto the screen. But this time, we're going to give the user back an analysis, a report that's going to tell the user the best material to build their part out of, depending upon some various criteria. To implement this feature, we might take the user's supplied image and send it off to Claude along with a short prompt. And in the prompt, we might ask Claude to decide whether it would be best to make this part out of metal, polymer ceramic, and so on. Now, this would probably work, but we are really asking a lot out of Claude in this very

**00:35** — simple prompt. For example, we haven't really told Claude any of the real considerations that it should take into account when deciding which material to use. So, even though this might work, we might not get the best results. So a natural improvement here would be probably to go back to this prompt and add in a lot more detail. Maybe tell Claude some of the different scenarios in which it should recommend metal or polymer and so on. So we might end up with a really, really large prompt like this. We might give some criteria for deciding when to use metal and then some criteria for deciding when to use polymer and then repeat with ceramic composite last mere wood and so on. We would end up with a

**01:11** — really, really large prompt that might end up being a little bit confusing to Claude because it has to do a lot of analysis and a lot of work inside of one single step. So this might not lead to the best results. Let me show you a better way to approach implementing this feature. We could decide to make a series of different requests in parallel off to Claude whenever a user initially submits an image. Each individual request could then include a specialized prompt asking Claude if making this given part would be a good idea using metal or polymer or ceramic or composite and so on. So in each separate request, we are asking Claude for the suitability of building this part in one

**01:48** — individual material. With this approach, we could specialize each individual prompt for the given material. And now, Claude doesn't have to worry about all these different materials. It's really just focused on one individual material at a time. Now, when we eventually get some responses back from Claude, I'm going to change the structure of this diagram just a little bit so I can fit everything on one screen. So we're going to get back these individual analysis results from Claude. Each one is going to tell us the suitability of building out the given part in, say, metal, polymer, ceramic, composite, and so on. We can then take each of these analysis results and then feed them back into Claude in a follow request and ask Claude to consider each of the different analysis results

**02:25** — and decide upon a final material to use. Now, Claude doesn't really have to worry about comparing all these different materials up front. Instead, it can just take a look at the analysis results that seem to be the most promising. This is an example of a parallelization workflow. The idea behind a parallelization workflow is that we're going to take one task and break it up into multiple different subtasks. Each of these subtasks can be ran in parallel, so at the same time. We will then take the results from all those different subtasks and then join them all together in a final aggregator step. In our case, the aggregator was this final step with Claude right here. So we fed the results of each parallel

**03:02** — task into the aggregator and Claude gave us this final recommendation. There are several benefits to this workflow. First, it allows Claude to focus on one task at a time. So remember just a moment ago when I told you that we could feed the original image part into Claude with a really large prompt that listed out some criteria for many different material types. In this scenario, Claude might get a little bit confused or distracted as it tried to consider all the different pros and cons of each material simultaneously. The second benefit is that we can very easily improve and evaluate the prompts that are being used inside of each subtask. Finally, this flow can generally scale very well. We can add in additional subtasks at any point if we want

**03:40** — to without really subtracting from the other subtasks that are being executed.

[← Precedente](084-agents-and-workflows.md) · [Successiva →](086-chaining-workflows.md)
