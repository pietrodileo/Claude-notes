# Overview of Claude Models

[← Indice del corso](../README.md)

**Sezione:** Course introduction · **Lezione 2 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/303332) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Claude offers three core model families - Opus, Sonnet, and Haiku - each optimized for different priorities, plus Claude Fable 5, a new model tier that sits above Claude Opus. All of these models share Claude's core capabilities - they can handle text generation, coding, image analysis, and other tasks. The key difference is how they balance intelligence, speed, and cost.

![](../../_assets/image/7557959fab8785b3b326.png)

## Claude Fable 5

Claude Fable 5 is our most capable model yet. It's a new model tier that sits above Claude Opus, built for your toughest challenges. Anthropic launched this new model family in June 2026 — [read more in the launch announcement](https://www.anthropic.com/news/claude-fable-5-mythos-5).

Fable 5 isn't a replacement for the core families, and it isn't the default choice for most work. It comes at a significantly higher cost than Opus, so it's best reserved for tasks where that extra capability is worth paying for.

On Amazon Bedrock, Fable 5 is available with the model ID `anthropic.claude-fable-5`.

## Claude Opus

Opus is the most capable of Claude's three core model families. It's designed for complex scenarios that require sophisticated reasoning and planning capabilities.

Opus excels at working independently on complex projects for extended periods. It can manage multi-step processes and navigate different requirements without much human intervention. The model supports reasoning, meaning it can provide quick responses for simple tasks or spend time thinking through more complex problems.

The trade-off is moderate latency and higher cost. You're paying more and waiting longer for that extra intelligence.

## Claude Sonnet

Sonnet sits in the sweet spot of Claude's lineup, offering a balanced combination of intelligence, speed, and cost that works well for most practical applications.

What makes Sonnet particularly valuable is its strong coding ability combined with fast text generation. Many developers appreciate its ability to make precise edits to complex codebases without breaking existing functionality.

## Claude Haiku

Haiku is Claude's fastest model, built specifically for applications where response time is critical. It's optimized for speed and cost efficiency rather than maximum intelligence.

One important limitation: Haiku doesn't support the reasoning capabilities that Opus and Sonnet offer. This makes it ideal for user-facing applications that need real-time interactions but less suitable for complex problem-solving tasks.

## Choosing the Right Model

![](../../_assets/image/a8bb82df29fd14efc6ae.png)

Model selection comes down to understanding the trade-offs between intelligence and cost/speed. Here's how to decide:

- **Choose Fable 5** for your toughest challenges. If a task pushes past what Opus can handle and the outcome justifies the higher cost, Fable 5 is the most capable option available.
- **Choose Opus** for complex tasks requiring strong reasoning capabilities. Among the core families, you're choosing quality over speed and cost.
- **Choose Haiku** when speed matters most. For real-time user interactions or high-volume processing where you need the fastest possible responses.
- **Choose Sonnet** when you need balance. Most applications benefit from Sonnet's combination of intelligence, speed, and reasonable cost.

## Using Multiple Models

Many teams don't stick to just one model. Instead, they use different models for different parts of the same application:

- Haiku for user-facing interactions where speed is crucial
- Sonnet for main business logic
- Opus for complex tasks requiring deeper reasoning
- Fable 5, selectively, for the hardest problems where the extra capability justifies the cost

This approach lets you optimize each part of your application for its specific requirements while managing overall costs and performance.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/7e517bef203202e210e0.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — In this video, we are going to examine Claude's three model families and understand which one is right for your specific use case. To help you understand how these models differ, I'm going to walk you through each model's key characteristics and then show you a simple framework for picking the right one. Before we dive into the specifics, let me make one thing clear. All three of these models share Claude's core capabilities, so they can all handle text generation, coding, image analysis, and many other tasks. The real difference between them is how they are optimized. One is built to focus on intelligence, one for speed and cost efficiency, and one for more of a balance

**00:35** — between intelligence and speed. The first is Opus. Opus is Claude's most capable model. And when I say capable, I need to say that this is a model that delivers the highest level intelligence that you can get out of Claude. In practice, that means that Opus is designed for scenarios where you have complex requirements that need a high level of intelligence and planning to complete. It can work independently on complex projects for a long period of time, like a task that can run on for several hours where the model needs to manage multi-step processes and navigate a lot of different requirements on its own without a lot of human intervention. Opus supports what we call reasoning, which means it can provide a quick response

**01:12** — for simple tasks or it can spend some time thinking for a more complex task. The downside is that Opus has a moderate latency and a higher cost, and that's really the trade-off that you are making. While you get really high intelligence, it also takes a little bit more time and cost for every request that you make. Next up is Sonnet. Sonnet sits in a kind of sweet spot in Claude's lineup. It has a good balance of intelligence, speed, and cost that makes it really useful for most practical use cases. What makes Sonnet great is its strong coding ability, along with its fast text generation. Many developers like its ability to make precise edits to complex

**01:49** — code bases, meaning it can make changes to a project without breaking a lot of existing functionality. Finally, we have Haiku. Haiku is Claude's fastest model, and it's made specifically for applications where response time is really important. One important thing to note around Haiku is that it doesn't support the reasoning capabilities that Opus and Sonnet have. Instead, Haiku is optimized for speed and cost efficiency. And this makes Haiku a really good choice for user-facing apps that need some real-time interactions. Now let's talk about how you decide which of these three models to use for your particular application. The way to think about model selection really comes down to understanding the

**02:26** — trade-off between these different models. On the one hand side you've got really high intelligence and on the other side you've got more cost and speed. Opus sits on the intelligence side. It's really intelligent, more expensive, and also has higher latency. Haiku sits on the cost and speed side. It has moderate intelligence, low cost, and the highest speed. And Sonnet is right there in the middle, striking a good balance between these different qualities. So here's how you decide which model to use. You really need to identify or figure out what matters most for your specific use case. If intelligence is your top priority, meaning you have a complex task that needs really strong reasoning, then

**03:02** — you probably want to make use of Opus. You are choosing quality, over speed, and cost. If speed is your priority, meaning you have real-time user interactions, or you've got some high-volume processing, where you need to get some responses back as fast as possible, then you want to choose Haiku. If you need more of a balance between intelligence, speed, and cost, which is often the case for most applications, then Sonnet is probably your best choice. One important thing to note here is that many teams don't just pick one model and stick with it. Instead, you might use multiple different models in the same application. You might use Haiku for user-facing interactions where speed is really important, maybe Sonnet for your

**03:39** — main business logic, and Opus for the really complex tasks that need some deeper reasoning. So that covers Claude's three model families and how to choose between them. Just so you know, we are most often going to use Claude Sonnet in this course just because it gives us a really fantastic balance of these three different qualities.

[← Precedente](001-introduction-to-the-course.md) · [Successiva →](../02-working-with-the-api/003-accessing-the-api.md)
