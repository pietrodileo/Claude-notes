# Introducing Retrieval Augmented Generation

[← Indice del corso](../README.md)

**Sezione:** Retrieval Augmented Generation · **Lezione 46 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289191) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Retrieval Augmented Generation (RAG) is a technique that helps you work with large documents when using Claude. Instead of cramming an entire 800-page financial report into a single prompt, RAG lets you intelligently find and include only the most relevant sections for each question.

## The Problem with Large Documents

Imagine you have a massive financial document and want to ask Claude specific questions about it, like "What risk factors does this company have?" You face a fundamental challenge: how do you get the right information from the document into Claude so it can answer your question effectively?

![](../../_assets/image/053fd14261c0dbda9803.png)

## Option 1: Include Everything in the Prompt

The first approach seems straightforward - extract all the text from the document and stuff it directly into your prompt along with the user's question.

![](../../_assets/image/1ddf5f0147c2706ecea5.png)

This approach has several problems:

- There's a hard limit on how much text Claude can process - your document might be too long
- Claude becomes less effective with very long prompts
- Larger prompts cost more money and take longer to process

## Option 2: Break Documents into Chunks

The second approach is more sophisticated. You break the document into smaller chunks during a preprocessing step, then find and include only the chunks relevant to each user question.

![](../../_assets/image/772f7d7f6b62e5327c73.png)

Here's how it works: when a user asks "What risks does this company face?", you search through your chunks to find the one about "Risk Factors" and include only that section in your prompt to Claude.

![](../../_assets/image/a5ccfdb58bcba24ae8d9.png)

## Benefits of the Chunking Approach

- Claude can focus on only the most relevant content
- Scales up to very large documents
- Works with multiple documents
- Smaller prompts cost less and run faster

## Challenges with Chunking

- Requires a preprocessing step to split documents
- Need a searching mechanism to find "relevant" chunks
- Included chunks might not contain all the context Claude needs
- Many ways to chunk text - which approach is best?

For example, if you only include the "Risk Factors" section, you might miss important context from the "Strategy Outlook" section that addresses how the company plans to handle those risks.

## This is RAG

Option 2 is Retrieval Augmented Generation. Despite its complexity, RAG offers significant advantages for working with large documents, but it comes with technical challenges that require careful consideration.

The key components of RAG are:

- Document preprocessing and chunking
- A search mechanism to find relevant chunks
- Intelligent selection of which chunks to include in prompts

When considering RAG for your application, you need to evaluate whether the benefits outweigh the additional complexity for your specific use case. The technique shines when working with large document collections where you need precise, contextual answers, but it requires more upfront engineering work than simply including entire documents in prompts.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/13c7b6bbb34778112e45.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — In this module, we are going to discuss a tremendous amount about a technique referred to as retrieval augmented generation, or rag for short. In this video in particular, I want to give you a really solid idea of what rag is all about. To help you understand rag, we're going to walk through a very quick example. So I want you to imagine that you have a very large financial document, like the one seen on the right-hand side. There might be a tremendous amount of text in this. It might have anywhere from, who knows, a hundred to a thousand pages. And we might want to ask, Claude, very specific questions about very specific areas of the document. For example, we might want to ask a

**00:37** — question like, what risk factors does this company have? Now, presumably, this document might have some relevant information inside of it. So we need to solve a very fundamental issue here. How do we get some information out of this document and into Claude so it can help us answer our question? I want to show you two possible ways that we could solve this problem. So option number one, we could take all of the text out of this document and just place it directly into a prompt, like the one you see on the right hand side. So we might ask Claude to answer a user's question, we'll then put in the user question, and then take all the text out of the document and put it into the prompt as well.

**01:14** — Now, this is perhaps not the best solution. It might work, it also might not. Just so you know, there is a hard limit on how much text we can feed into Claude. So if this document is really, really long and we take all the text out of it and feed all the text into Claude, we might immediately end up getting an error, which means just right off the gate, this solution would not work if our document is really, really long. The second problem with this approach is that Claude gets a little bit less effective as your prompt gets longer. So if you start putting a tremendous amount of text into a prompt, Claude is going to have just harder time understanding exactly what

**01:50** — you want and answering your question because there is just a tremendous amount of information inside the prompt. And then finally, larger prompts cost more money to process and take longer to process. So there's a financial burden here as well and a user experience burden because they just have to wait around longer to get back some kind of answer. So option number one might work in some scenarios, in other scenarios, it might fail entirely. So at that point, let's take a look at option number two. Option number two is a little bit more complex. So Option number two has two separate steps. In step one, we'll take all the text out of the document and

**02:27** — break it up into small chunks. Then whenever a user asks a question, we're going to take their question and put it into the prompt as before. But we're also going to go through an extra little step. We're going to examine the user's question very closely. And we're going to find a chunk of text that seems most relevant to the user's question. In this case, if a user asks us what risk does this company face, and we have a chunk of text right here that seems to be about risk factors, we would then take that chunk of text and include it inside of the prompt. So now we are focusing all of Claude's attention on just

**03:03** — this very small snippet of the overall financial document. And hopefully Claude can do a much better job of answering the user's question than before when we were just putting all of the text of the document into the prompt. So option number two has a distinct set of upsides and downsides. The upsides here are that Claude can focus on just the relevant content. Secondly, this can scale up to really, really large documents with a tremendous number of pages. And it also works if we have multiple documents. We can take all these different documents, separate them all into chunks, and then once again, only include chunks relevant

**03:38** — to user's question inside of a prompt. This technique also generally leads to much smaller prompts, which means it's going to take less time to run and it's going to cost us a lot less. But there are some big downsides to this approach as well. First off, there's just naturally a lot more complexity. This requires a pre-processing step, where we take all the text out of the document and split it into chunks. We also have to figure out some way of searching through all these chunks to find the ones that are most relevant to the user's question, and we even need to define what it means to be relevant to the user's question.

**04:14** — When we do find some relevant chunks and include them in the prompt, there's really no guarantee that they will contain all the context that Claude needs to actually answer the question. If the user asks what risk does this company face and include only the risk factor section, that might include some other important area of the document, maybe strategy outlook, where some of those risks get addressed in some way. And then finally, there are many different ways in which we can split the text up. So we could just take all the text of the document and divide it into equal portions. Or we could go through the document and find all these different headers and say for every header,

**04:49** — we're going to make a new chunk. So we might have chunk one and then two and then three somewhere down here. There are many different ways in which we can define what a chunk is. And so we have to do a little bit of evaluation and decide which technique is the best for our particular application. So as you might guess, option number two is rag. It is retrieval augmented generation. As we just discussed, rag has many big upsides and many big downsides as well. There's a lot of technical challenges around it. It requires a pre-processing step. We also have to figure out some kind of searching mechanism to find those relevant chunks.

**05:25** — We have to chunk documents. All in all, there's just a lot more work than option number one. So whenever we are considering implementing rag inside an application, we really have to analyze all these different steps and figure out whether or not it is right for our particular use case. All right, so now we have kind of a very, very high level understanding of what rag is all about. Let's start to take a look at the actual implementation of this process in just a moment.

[← Precedente](../06-tool-use-with-claude/045-quiz-on-tool-use-with-claude.md) · [Successiva →](047-text-chunking-strategies.md)
