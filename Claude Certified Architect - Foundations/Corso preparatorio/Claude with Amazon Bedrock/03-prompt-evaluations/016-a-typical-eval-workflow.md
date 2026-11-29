# A typical eval workflow

[← Indice del corso](../README.md)

**Sezione:** Prompt evaluations · **Lezione 16 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276732) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

A typical prompt evaluation workflow follows a systematic approach to objectively measure and improve your prompts. While there are many different ways to assemble these workflows and various open source and paid tools available, understanding the core process helps you start small and scale up as needed.

![](../../_assets/image/7a1e346e33d6a5e817d2.png)

## Step 1: Draft Your Initial Prompt

Start by writing out a basic prompt that you want to improve. For this example, we'll use a simple prompt structure:

```
prompt = f"""
Please answer the user's question:

{question}
"""
```

![](../../_assets/image/1dd0d0b37c1350b0071b.png)

This gives us a baseline to work from. We won't know if it's effective until we evaluate it with some objective methodology.

## Step 2: Create an Evaluation Dataset

Your evaluation dataset contains sample inputs that you'll feed into your prompt. Since our prompt only has one input (the user's question), we need a collection of different questions to test with.

![](../../_assets/image/de535281e02567b8a248.png)

The dataset contains questions that we will merge with our prompt. You can assemble these datasets by hand or generate them using Claude. In real-world evaluations, you might have tens, hundreds, or even thousands of different records, but we'll start with just three questions for this example:

- What's 2+2?
- How do I make oatmeal?
- How far away is the Moon?

## Step 3: Feed Through Claude

Take each question from your dataset and merge it with your prompt template to create complete prompts. Then send each one to Claude and collect the responses.

![](../../_assets/image/135b1ca413695fc32082.png)

For example, the first question becomes a complete prompt that Claude can respond to. You'll repeat this process for all records in your dataset, getting back responses like "2 + 2 = 4", detailed oatmeal instructions, and information about the Moon's distance.

## Step 4: Feed Through a Grader

Now comes the crucial step: objectively scoring Claude's responses. Take each question-answer pair and feed them into a grader that will evaluate the quality of Claude's response.

![](../../_assets/image/ca28de6b3d987168124c.png)

The grader assigns scores (typically 1-10) based on response quality:

- 10 = Perfect answer, no room for improvement
- 4 = Definitely room for improvement
- 1 = Poor or incorrect response

In our example, the responses might score 10, 4, and 9 respectively. Average these scores together to get an overall performance metric: 7.66.

![](../../_assets/image/f1e1083db9e14a372b7c.png)

## Step 5: Change Prompt and Repeat

With your baseline score established, you can now iterate on your prompt. Try adding more specific instructions to guide Claude's responses:

![](../../_assets/image/4f23e07e6e52239fc877.png)

```
prompt = f"""
Please answer the user's question:

{question}

Answer the question with ample detail
"""
```

Run this improved prompt through the entire evaluation pipeline again. Compare the scores to see which version performs better.

## Prompt Scoring and Iteration

The power of this workflow lies in getting objective measurements for each prompt version. You can compare scores across different iterations and use the version with the best performance, or continue iterating to find even better approaches.

![](../../_assets/image/91a2c45d1342916e518b.png)

In our example:

- Prompt v1 scored 7.66
- Prompt v2 scored 8.7

The higher score for v2 suggests that adding "Answer the question with ample detail" improved the prompt's performance across our test cases.

This systematic approach gives you an objective way to measure prompt improvements rather than relying on subjective judgment. You can start with a simple implementation and gradually add more sophisticated evaluation criteria as your needs grow.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/f50697c8a71005717ce0.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — In this video, we're going to walk through all these steps implemented by a typical prompt evaluation workflow before you go through any of these steps. However, I just want you to understand two important things. First is there are many different ways you can assemble a workflow. There's no one set methodology set in stone that is standard across the industry. The second thing to understand is that there are many different open source packages and even paid options online that will help you implement your own workflows. Now, in this video and this module, we're going to start to implement our own custom workflow from scratch inside of a Jupyter notebook. The reason we're doing this is to, of course, just help you

**00:35** — understand how these workflows behave, but also to help you understand that you don't have to get a really heavyweight solution to do prompt evals. You can start small, just to get started and get a sense of how everything works and then scale up from there. All right, so let's get to it. Step one of a typical prompt eval. Step one, we're going to write out a initial prompt draft so you and I will sit down and just write out some kind of prompt that we want to improve in some way. For this example, we're going to have a very simple prompt that just says, please answer the user's question and then we're going to interpolate in some user input. So some question provided by user.

**01:14** — In step two, we're going to create an evaluation data set. This data set is going to contain some number of possible inputs that we might want to put into our prompt. So for us, our prompt only has one input, a question provided by user. So for our eval data set, we'll have a list of different possible questions that we might want to put into our prompt. My data set is only going to have three different questions inside of it, but in real world evals, you might have tens, hundreds, even thousands of different records in your data set. Now you can assemble these data sets by hand, or you can, of course,

**01:49** — also use Claude to generate them for you. Once we have our eval data set, we're then going to feed each of these different questions into our prompt. So we get a fully fleshed out prompt that we can then feed into Claude. So we might have prompt one right here, where we have please answer the user's question and then a sample question out of our data set, like what's two plus two and then we will repeat for all the other records inside of our data set. So here is two and three. We'll then feed each of these into Claude and get an actual response out of Claude. So for the first one, we might get back a response of something like two plus two is four and then something about how to

**02:27** — make oatmeal and then something about the distance to the moon. Once we have these actual answers coming out of Claude, we're then going to grade them in some way. During this grading step, we're going to take each of the questions out of our data set and the answers we got out of Claude. We'll pair them all off together and we'll feed them into a grader one by one. There are many different ways we can implement this grader. We'll take a look at some of the different methodologies a little bit later. The grader will then give us a score, maybe from one up to 10 based upon the quality of the answer that was produced by Claude. So a 10 would mean we got a perfect answer and there's really no possible way

**03:03** — we could improve it. It may be something like a four indicates that there's definitely room for improvement there. Now, as you can guess, there's kind of a lot of hidden complexity here with a grader because you're probably curious or wondering, well, how do we actually get these scores at all. Again, don't worry, we're going to cover these grader things in much greater detail in a little bit. After we get these scores, we're then going to average them all together. So in this case, I would add the scores together, divide by three and get an average score of 7.66. So I now have some kind of objective way of describing how well our original prompt performed. Now that we have this score, we can then change our prompt in some

**03:41** — way and iterate or repeat this entire process. So if I want to improve my score, I might try adding in a little bit more detail to the prompt to hopefully guide Claude a little bit more and help understand what kind of output we want. So maybe I would add on to the end of the prompt, something like answer the question with ample detail. Once I have the second version of my prompt, I would then run it through this entire pipeline again. I would then have a score for prompt version 1 in prompt version 2. I could then compare these two scores in whichever score is greater or higher. It's kind of a objective sign better than nothing that tells me that

**04:18** — prompt V2 in this case is perhaps the better version of our prompt. So now that we have a high level overview of this entire process, as I mentioned, we're going to start to implement our own custom eval framework inside of a Jupyter notebook. So let's get started on an implementation in the next video.

[← Precedente](015-prompt-evaluation.md) · [Successiva →](017-generating-test-datasets.md)
