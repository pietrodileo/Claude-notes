# Being specific

[← Indice del corso](../README.md)

**Sezione:** Prompt engineering techniques · **Lezione 27 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289165) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When working with Claude, one of the most effective ways to improve your results is to be specific about what you want. Instead of leaving everything up to the model's interpretation, you can provide clear guidelines or steps that direct Claude toward the kind of output you're looking for.

Think about it this way: if you ask Claude to "write a short story about a character who discovers a hidden talent," Claude could go in countless directions. The story might be 200 words or 2,000 words. It might have one character or five. It might focus on comedy or drama. Without guidance, you're rolling the dice on what you'll get.

![](../../_assets/image/2526715e2e3471cc4f3b.png)

## Two Types of Guidelines

There are two main approaches to being specific in your prompts, and you'll often see them used together in professional applications.

### Quality Guidelines

The first type focuses on listing qualities that your output should have. These guidelines control attributes like:

- Length constraints (keep under 1,000 words)
- Structural requirements (include a clear action that reveals the character's talent)
- Content specifications (include at least one supporting character)

### Process Steps

The second type provides specific steps for the model to follow. This approach makes Claude think through different options and considerations before generating the final response. For example:

1. Brainstorm 3 talents that would create dramatic tension
2. Pick the most interesting talent
3. Outline a pivotal scene that reveals the talent
4. Brainstorm 3 supporting character types that could increase the impact of this discovery

![](../../_assets/image/cfc13c19efafbb85ba94.png)

## Real-World Results

The impact of being specific can be dramatic. In testing a meal planning prompt, adding guidelines improved the evaluation score from 3.92 to 7.86 - more than doubling the quality of the output. Here's what that looked like in practice:

```
Generate a one-day meal plan for an athlete that meets their dietary restrictions.

- Height: {prompt_inputs["height"]}
- Weight: {prompt_inputs["weight"]}
- Goal: {prompt_inputs["goal"]}
- Dietary restrictions: {prompt_inputs["restrictions"]}

Guidelines:
1. Include accurate daily calorie amount
2. Show protein, fat, and carb amounts
3. Specify when to eat each meal
4. Use only foods that fit restrictions
5. List all portion sizes in grams
6. Keep budget-friendly if mentioned
```

## When to Use Each Approach

Quality guidelines work well for almost any prompt you write. They're your baseline for ensuring consistent, useful output.

Process steps are particularly valuable when you're dealing with:

- Troubleshooting complex problems
- Decision making scenarios
- Critical thinking tasks
- Situations where you want Claude to consider multiple perspectives

For example, if you're asking Claude to analyze why a sales team's performance dropped 30% last quarter, you might want to force it to consider market conditions, individual performance, organizational changes, and customer feedback - areas it might not naturally explore without specific direction.

![](../../_assets/image/8f5e25adf1e90e9d9ca7.png)

The key is recognizing that Claude, like any tool, works better when you give it clear instructions about both what you want and how to get there. Being specific isn't about micromanaging the AI - it's about setting up the conditions for success.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/83e9b63fa765b7eec8f4.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — The next topic we're going to discuss in the world of prompt engineering is the idea of being specific. To be specific, we want our prompts to list out some sort of guidelines or steps to somehow direct our model in a particular direction. For example, consider the prompt to have on the left-hand side of the screen. In this prompt, I'm asking Claude to write out a short story about a character who discovers a hidden talent. If I just put that prompt by itself into Claude, Claude can go in any of an infinite number of directions. It can decide to vary the story length significantly. It can decide to add in extra elements or remove elements from the story. It might have just one character, it might introduce

**00:36** — five different characters. If I want to ensure that I'm going to get a particular kind of output, I might decide to put in a list of guidelines, as you see on the right-hand side. These guidelines will provide some high-level guidance or kind of direct Claude in a specific way when it starts generating the response. So for example, I might decide to add in some guidelines of keeping the story under a thousand words, add in some rising actions, and including at least one supporting character. Now I've provided a little bit of guidance to direct Claude towards writing a particular kind of short story. Now there are two kinds of guidelines you're going to see very often in prompts.

**01:13** — Type A on the left hand side is kind of like what I just showed you in the previous diagram. You might decide to put in a list of guidelines and those are going to list out some qualities that you want your output to have. So you might try to control maybe the length of the output or the structure of the output or maybe list out some different attributes that the output should have. On the right hand side, the second type of guidelines that we can provide are to provide some actual steps that the model should follow, with the intent of making the model think about specific things or choose between different directions that would hopefully increase the quality of our output. So for example, we might instruct Claude to maybe first

**01:50** — brainstorm three special talents that would be really interesting and then pick the most interesting one. We might then ask Claude to try to outline or think about some kind of interesting scene that would reveal that talent, and then think about different kinds of supporting characters that could make the story a little bit more interesting. So on the left hand side, we're really guiding attributes in the output. On the right hand side, we're trying to be a little bit more specific in how Claude arrives at the final product. You can absolutely, and you're gonna see this very often in professional prompts, you'll absolutely, very often see these two techniques mixed together. So you might have a list of guidelines that intend to control

**02:28** — some attributes of the output, and then a list of steps that the model should follow as well. Both of these are examples of being specific in your prompting. So now we've seen some idea around what it means to be specific. Let's go back over to our prompt in progress and see if we can incorporate this idea of being specific. All right, so back over here, I'm taking a look at my run prompt function. Now, just to save a little bit of time, I'm going to first paste in a list of guidelines. So this is kind of like that first type of being specific, where I include a list of attributes that I really want to see inside of the output. I'm

**03:04** — going to run that cell and then go down and run the eval again. And let's see what we get here. So after a quick pause, I'm going to get back a final score of 7.86. That is an incredible improvement over our previous 3.92, just by adding in a little bit of guidance and telling Claude precisely what things we want to see inside of the output. Now I'm going to try to put in a little variant of this where I use that second variation of being specific. So I'm going to provide some

**03:39** — steps that Claude should follow when deciding exactly how to build up this meal plan. So now in this scenario, I'm telling Claude to first do a calculation and then think about this and then do a little bit of planning. You kind of get the idea. I'm providing some steps that Claude should go through. I'm going to run this cell again. And then run down here, and I'm going to remember that score of 7.86, that is really, really high, might be a little bit of a statistical anomaly. And now we get 7.3. So still a dramatic improvement, but not quite as good as listing out some attributes that we would want to see inside the output. So for me, I'm

**04:17** — going to revert and go back to listing out some guidelines. So when would you want to use one technique versus the other? Well, I would generally recommend almost always listing out qualities that the output should have as I'm showing on the left hand side on just about any prompt you ever work on. And you will usually want to provide steps that the model should follow, as shown on the right-hand side, any time you're asking Claude to work on a more complex problem, where you want to kind of force Claude to consider a wider view or some extra topics beyond what it naturally might want to consider. For example, consider the prompt on the right-hand side of the screen, where I ask Claude to figure out why a sales team's numbers

**04:52** — have dropped in the last quarter. In this scenario, we might want to force Claude to consider some extra viewpoints or extra pieces of data that it might not otherwise immediately consider. All right, so now that we've got a better idea of what it really means to be specific and this idea of adding guidelines or steps as the situation warrants, let's take another break right here and then move on to our next prompt engineering topic in just a moment.

[← Precedente](026-being-clear-and-direct.md) · [Successiva →](028-structure-with-xml-tags.md)
