# Implementing the RAG flow

[← Indice del corso](../README.md)

**Sezione:** RAG and Agentic Search · **Lezione 48 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287761) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Now that we understand the RAG flow conceptually, let's implement it step by step. We'll walk through a complete example that demonstrates how to chunk text, generate embeddings, store them in a vector database, and perform similarity searches.

## The Five-Step RAG Implementation

Our implementation follows the same five steps we discussed previously:

1. Chunk the text by section
2. Generate embeddings for each chunk
3. Create a vector store and add each embedding to it
4. Generate an embedding for the user's question
5. Search the store to find the most relevant chunks

![](../../_assets/image/af395dd1925f0272010c.jpg)

This diagram shows how we transform user queries into embeddings and search our vector database to find the most relevant content.

## Step 1: Chunking the Text

First, we load our document and split it into manageable sections:

```
with open("./report.md", "r") as f:
    text = f.read()

chunks = chunk_by_section(text)
chunks[2]  # Test to see the table of contents
```

We use the same `chunk_by_section` function from earlier to split our document into logical sections.

## Step 2: Generate Embeddings

Next, we create embeddings for all our chunks at once:

```
embeddings = generate_embedding(chunks)
```

The embedding function has been updated to handle both single strings and lists of strings, making it more efficient for batch processing.

## Step 3: Store in Vector Database

Now we create our vector store and populate it with embeddings and their associated text:

```
store = VectorIndex()

for embedding, chunk in zip(embeddings, chunks):
    store.add_vector(embedding, {"content": chunk})
```

Notice that we store both the embedding and the original text content. This is crucial because when we search later, we need to return the actual text, not just the numerical embedding values.

## Why Store the Original Text?

When we query our vector database, getting back just the embedding numbers isn't useful. We need the actual text that was used to generate those embeddings. That's why we include the original chunk text (or at least a reference to it) alongside each embedding in our database.

## Step 4: Process User Queries

When a user asks a question, we generate an embedding for their query:

```
user_embedding = generate_embedding("What did the software engineering dept do last year?")
```

## Step 5: Find Relevant Content

Finally, we search our vector store to find the most similar chunks:

```
results = store.search(user_embedding, 2)

for doc, distance in results:
    print(distance, "\n", doc["content"][0:200], "\n")
```

This search returns the two most relevant chunks along with their similarity scores (cosine distances).

![](../../_assets/image/f3ce3c476c93665884ec.jpg)

The search results show us which sections of our document are most relevant to the user's question, along with similarity scores.

## Understanding the Results

When we run our example query about the software engineering department, we get back:

- **Section 2: Software Engineering** with a distance of 0.71 (closest match)
- **Methodology section** with a distance of 0.72 (second closest)

Lower distance values indicate higher similarity, so Section 2 is the most relevant to our query.

## What's Next?

This implementation works well for basic cases, but there are scenarios where it doesn't perform as expected. In the next sections, we'll explore improvements to make our RAG system more robust and accurate.

The key takeaway is that RAG is fundamentally about converting text to numbers (embeddings), storing those numbers efficiently, and then using mathematical similarity to find relevant content when users ask questions.

#### Downloads

- [003_vectordb.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287761)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/1249bfd4af62d38481cf.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Now that we understand the entire RAG flow, we're going to walk through an example inside of another notebook called 003 VectorDB. So in this notebook, I've provided a sample implementation of a vector database. And I've called it Claude vector index right here. If you want to, feel free to take a glance at it, but I'll walk through everything you need to understand about it. Now in this notebook, we're going to walk through the entire RAG flow by implementing five different steps. The same five steps we just spoke about in the last video. So let's get to it. Step number one, I have already opened up the file and read the text from it, specifically our report.md

**00:37** — file, which should be in the same directory as the notebook. So in step one, we're going to chunk the text by section. I've already added in a function to help with that. So the same chunk by section function we had previously. So to do our chunking, chunking process, I'll say chunks is chunk by section and pass in all that text. And now just to test things out and make sure I've got everything working correctly, I'll try printing out chunks at index two. And I should see a printout of the table of contents. And then if I go to index three, I should see the

**01:13** — next section down and then the next section and so on. Then, on to step two. In step two, we're going to create an embedding for each chunk. Now, just so you know, I rewrote the embedding function slightly so that now we can pass in either a single string or a list of strings. And if we pass in a list of strings, it will create an embedding for each of them and then return that as a list of embeddings. So to implement step number two, we will call generate\_embedding and pass in all the chunks and then assign the result to embeddings. Next up, in step three, we are going to create an instance of the

**01:48** — vector store. Once the store has been created, we will then loop over all the different pairs of chunks and embeddings. We're going to zip them together, and then as we take each pair, we're going to insert them into the store. We'll do that with a for embedding, chunk in zip(embeddings, chunks). And again, for each of those different pairs of embeddings and chunks, we'll do a store.add(vector=embedding, metadata={"content": chunk}). the embedding in. And then as the second argument, we'll put in a dictionary with content of chunk. Now, I went over this step rather quickly. So let's do a quick aside and explain why we are looping over all these things, why

**02:26** — we were chunking it, and why we were adding in this extra dictionary with the content of chunk. As we just discussed, eventually at some point in time, we're going to reach out to our vector database and give back a list of all the different related embeddings to the input. Now, when we get back this list right here, just getting the number by itself, just getting the embedding is not really useful to us because the embedding doesn't really have a lot of meaning to you and I as developers. What we really care about is the text associated with that embedding. So usually whenever you store these different embeddings inside of your vector database, you're also going to include either the text from the chunk that the embedding was generated

**03:02** — from, or at least the ID of the chunk, something to at least point you back to the original chunk text. So in this case, I'm going to include the original chunk text along with each embedding. Again, just so when we do the look-up later on, and I get back the most similar chunks, I've got the actual text that I'm looking for. Now onto step four. So in step four, at some point in time in the future, a user is going to ask us a question. We need to take that question and generate an embedding for it. So we'll make a user embedding by calling generate\_embedding. And then my question here, is going to be what

**03:38** — did the software engineering department do last year. Finally, on step five, where we are going to try to find some relevant documents. So I want to search the store with the embedding and I want to find the two most relevant chunks, not just the most relevant. I want to get the two chunks that seem to be most relevant to this question right here. So for that, I'll do a results = store.search( I'm going to pass in the user embedding and I'm going to pass in another argument here of two because I want to find the two most relevant chunks. And

**04:14** — then I will print out for doc, distance in results: I'm going to print out the distance, a new line, and then the document's content. And because each chunk here is really, really large, I'm going to print out just the first 200 characters. And then another new line like so. And I'll run this. And there's our result. So we get back section two as our best result. We also see the cosine distance here. So it's 0.71. And the next closest chunk is at .72, and that was the

**04:51** — methodology section. So these were the two chunks that were found most relevant for the user query that we just submitted. All right, so that is our entire RAG workflow. Now all this works, but there is one or two scenarios where everything doesn't quite work as expected. So there are still a couple of improvements that we could add into our workflow, and let's start to discuss those in just a moment.

[← Precedente](047-the-full-rag-flow.md) · [Successiva →](049-bm25-lexical-search.md)
