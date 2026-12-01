# Text embeddings

[← Indice del corso](../README.md)

**Sezione:** RAG and Agentic Search · **Lezione 46 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287759) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

After breaking a document into chunks, the next step in a RAG pipeline is finding which chunks are most relevant to a user's question. This is essentially a search problem - you need to look through all your text chunks and identify the ones that relate to what the user is asking about.

![](../../_assets/image/7cfe46782c09fd5ea3c2.jpg)

## Semantic Search

The most common approach for finding relevant chunks is semantic search. Unlike keyword-based search that looks for exact word matches, semantic search uses text embeddings to understand the meaning and context of both the user's question and each text chunk.

![](../../_assets/image/0233475b0ed68ce15bbf.jpg)

## Text Embeddings

A text embedding is a numerical representation of the meaning contained in some text. Think of it as converting words and sentences into a format that computers can work with mathematically.

![](../../_assets/image/15c1efd5e69d9f594c7a.jpg)

Here's how the process works:

- You feed text into an embedding model
- The model outputs a long list of numbers (the embedding)
- Each number ranges from -1 to +1
- These numbers represent different qualities or features of the input text

## Understanding the Numbers

Each number in an embedding is essentially a "score" for some quality of the input text. However, here's the important caveat: we don't know precisely what each number represents.

![](../../_assets/image/0d9b38d29a3db4b843eb.jpg)

While it's helpful to imagine that one number might represent "how happy the text is" or "how much the text talks about oceans," these are just conceptual examples. The actual meaning of each dimension is learned by the model during training and isn't directly interpretable by humans.

## VoyageAI for Embeddings

Since Anthropic doesn't currently provide embedding generation, the recommended provider is VoyageAI. You'll need to:

- Sign up for a separate VoyageAI account
- Get an API key (free to get started)
- Add the key to your environment variables

![](../../_assets/image/a285020a7d1b45dfbbbc.jpg)

In your `.env` file, add:

```
VOYAGE_API_KEY="your_key_here"
```

## Implementation

First, install the VoyageAI library:

```
%pip install voyageai
```

Then set up the client and create a function to generate embeddings:

```
from dotenv import load_dotenv
import voyageai

load_dotenv()
client = voyageai.Client()

def generate_embedding(text, model="voyage-3-large", input_type="query"):
    result = client.embed([text], model=model, input_type=input_type)
    return result.embeddings[0]
```

![](../../_assets/image/8b049f1cc87f8eb7c0b7.jpg)

When you run this function on a text chunk, you'll get back a list of floating-point numbers representing the embedding. The process is quick and straightforward - the real challenge is understanding how to use these embeddings effectively in your RAG pipeline for finding the most relevant content.

![](../../_assets/image/67e340e51c8d5ab435a9.jpg)

The next step is learning how to compare embeddings to determine which chunks are most similar to a user's question, which forms the core of the semantic search process.

#### Downloads

- [002_embeddings.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287759)
- [VoyageAI API Key Directions.pdf
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287759)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/365e9ee40f3a489f9023.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — After extracting some number of text chunks out of a source document, the next step inside of our rag pipeline is to wait for a user to submit a question or query or something like that. And whenever that occurs, we need to take a look at all of our different text chunks and find some number that seems to be somehow related to the user's question so that we can add them as context into our prompt. Now, this process of finding some number of text chunks that are related to the user's question, oh, there's a lot of complexity hidden there. But when we really think about it, this truly is a search problem. We want to take the user's question and search through all of our different chunks until we find some

**00:37** — related content and then surface those in some way. The most common way of implementing this inside of a rag pipeline is by implementing a system known as semantic search. Semantic search utilizes something called text embeddings to better understand what each chunk of text is all about and somehow find the chunk of text most related to the user's question. Now we're going to spend a decent amount of time now to focus on text embeddings and really understand what they are doing for us. So let's take a look at a couple of diagrams. A text embedding is a numerical representation of the meaning contained in some text. These text embeddings are generated by something called an embedding

**01:14** — model. We feed text into an embedding model, such as I'm very happy today, and the embedding model is going to spit out a long list of numbers. That long list of numbers is our actual embedding. The numbers inside the embedding can range from negative 1 up to positive 1. So now the question is, what do these numbers really mean? Each number inside of an embedding represents a score of some quality of the input text. Now, this is where things get a little confusing because I'm showing two conflicting ideas in this diagram. Let me break this down for you and just be super clear. In reality, we do not know what quality each number inside

**01:50** — the embedding is actually tied to. So when I label that first number and say, this is a score of how happy the text is, that's not entirely accurate. We simply don't know what that first number truly represents. Nonetheless, it is very helpful to think of these numbers in that way. It is helpful to imagine that the first number might be one score of how happy the text is. And the second is how much the text is talking about fruit, et cetera. Again, these labels are completely made up by me, and we don't actually know what each number represents, but it's extremely helpful to think about embeddings in this way. So that's how you really want to picture each of these numbers. They are kind of like

**02:26** — scores of some different qualities of the input text. The last thing you need to understand is how to actually generate these embeddings. Claude does not currently provide embedding generation. Instead, the recommended provider is Voyage AI. This is a separate company, so requires sign up of a separate account and a different API key. However, it is free to get started and super easy to use. Attached to this lecture is a PDF that will walk you through the process of creating an account and getting an API key. Once you have generated the API key, you need to add it into your .env file right next to your existing Anthropic API key. Make sure you assign it to a variable named Voyage

**03:03** — underscore API underscore key. So then right there, you put the generated key that you just got. Once you have updated the .EMV file, I would also encourage you to download attached to this lecture a new notebook file called 002 embeddings. At the very top, you'll find a command that you need to run in order to install the Voyage AI SDK. So make sure you run that command to install the library. Lower on down inside this notebook, I've already put together a function for us called generate embedding. This function is going to take in some piece of text and then return an embedding for it, pretty much as simple as it gets. So if I run all the cells inside here

**03:38** — and then run the bottom cell, which is currently opening up the report, chunking the report, and then taking the first chunk and passing into generate embedding. If I then run the cell, I'll get back my list of embeddings. As you can see, generating embeddings is rather quick and rather painless. So the real challenge here is not creating embeddings, it's understanding how they actually fit into our overall rag pipeline. So that's going to be the next topic that we investigate.

[← Precedente](045-text-chunking-strategies.md) · [Successiva →](047-the-full-rag-flow.md)
