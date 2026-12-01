# Prompt evaluation

[← Indice del corso](../README.md)

**Sezione:** Prompt evaluation · **Lezione 16 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287731) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When working with Claude, writing a good prompt is just the beginning. To build reliable AI applications, you need to understand two critical concepts: prompt engineering and prompt evaluation. Prompt engineering gives you techniques for writing better prompts, while prompt evaluation helps you measure how well those prompts actually work.

![](../../_assets/image/609fff60b770578a648e.png)

## Prompt Engineering vs Prompt Evaluation

Prompt engineering is your toolkit for crafting effective prompts. It includes techniques like:

- Multishot prompting
- Structuring with XML tags
- Many other best practices

These techniques help Claude understand exactly what you're asking for and how you want it to respond.

Prompt evaluation takes a different approach. Instead of focusing on how to write prompts, it's about measuring their effectiveness through automated testing. You can:

- Test against expected answers
- Compare different versions of the same prompt
- Review outputs for errors

## Three Paths After Writing a Prompt

Once you've drafted a prompt, you typically face three options for what to do next:

![](../../_assets/image/97748408adf0017134ba.png)

**Option 1:** Test the prompt once and decide it's good enough. This carries a significant risk of breaking in production when users provide unexpected inputs.

**Option 2:** Test the prompt a few times and tweak it to handle a corner case or two. While better than option 1, users will often provide very unexpected outputs that you haven't considered.

**Option 3:** Run the prompt through an evaluation pipeline to score it, then iterate on the prompt based on objective metrics. This approach requires more work and cost, but gives you much more confidence in your prompt's reliability.

## Why Most Engineers Fall Into Testing Traps

Options 1 and 2 are common traps that all engineers fall into, myself included. It's natural to write a prompt for a serious application and not test it thoroughly enough. We tend to underestimate how many edge cases real users will encounter.

The reality is that when you deploy a prompt to production, users will interact with it in ways you never anticipated. What seemed like a solid prompt during your limited testing can quickly break down when faced with the full variety of real-world inputs.

## The Evaluation-First Approach

Option 3 represents a more systematic approach to prompt development. By running your prompt through an evaluation pipeline, you get objective metrics about its performance across a broader range of test cases. This data-driven approach lets you:

- Identify weaknesses before they become production issues
- Compare different prompt versions objectively
- Iterate with confidence based on measurable improvements
- Build more reliable AI applications

While this approach requires more upfront investment in time and testing infrastructure, it pays dividends in the reliability and robustness of your final application. The goal is to catch problems during development rather than after your users encounter them.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/c5d4a111bfdec65ab1bf.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Now that we understand how to access Claude, we're going to shift our focus a little bit and look at two new topics, prompt engineering and prompt evaluation. These two topics are all about making sure that we are writing prompts that will get us the best possible output from Claude. Prompt Engineering is a series of techniques that will use any time that we want to write or edit a prompt. These techniques will aid Claude in understanding what we're asking of it and how we want it to respond. Prompt evaluation, on the other hand, is where we do some automated testing of a prompt with a goal of getting some kind of objective metric that tells us if our prompt is effective or not.

**00:37** — In this section, we're going to be mostly focused on prompt evaluation. After we understand how to measure the effectiveness of a prompt, we'll then take a look at some prompt engineering techniques. So let's get to it. The first thing I want to do is help you understand where prompt evaluation fits in to the prompt writing process in general. Whenever you first write a prompt, you generally have three different paths ahead of you. Three different ways you can go from there. With option number one, you might take that prompt you put together, maybe test it once or twice and decide it is good enough to use in production. With option number two, you might test the prompt a couple of times with your own custom inputs, and maybe tweak it a little bit to handle a corner case or two that you've noticed.

**01:15** — Right away, I want you to understand that options, number one and number two, are kind of traps that all engineers fall into, myself included. It happens to everybody. We all start writing out prompts that are going to eventually be used in serious applications, and we don't really test them enough to make sure that they are working as expected. So whenever you write a prompt, I highly recommend going with option number three. Run your prompt through an evaluation pipeline to get an objective score that will tell you how well your prompt is performing. You can then try to iterate on your prompt a little bit and make sure that it's performing as well as it possibly can.

[← Precedente](../03-accessing-claude-with-the-api/015-quiz-on-accessing-claude-with-the-api.md) · [Successiva →](017-a-typical-eval-workflow.md)
