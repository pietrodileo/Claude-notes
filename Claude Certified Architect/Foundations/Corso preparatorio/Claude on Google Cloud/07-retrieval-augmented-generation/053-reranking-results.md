# Reranking results

[← Indice del corso](../README.md)

**Sezione:** Retrieval Augmented Generation · **Lezione 53 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289192) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

The hybrid retrieval approach we've built works well, but it still has some rough edges. When we search for "what did the eng team do with INC-2023-Q4-011?", we'd expect the Software Engineering section to rank higher since it specifically mentions the engineering team and the incident. However, the Cybersecurity section still comes first.

This is where re-ranking comes in - a post-processing technique that can significantly improve retrieval accuracy.

## How Re-ranking Works

Re-ranking adds an extra step after your hybrid search process. Instead of just returning the merged results from your vector and BM25 indexes, you pass those results through an LLM for intelligent reordering.

![](../../_assets/image/2b80da4763973334c1ad.png)

The process is straightforward:

- Run your existing hybrid search (vector + BM25)
- Merge the results as before
- Send the merged results to Claude with a re-ranking prompt
- Get back a reordered list of the most relevant documents

## The Re-ranking Prompt

The prompt structure is simple but effective. You provide Claude with the user's question and all the candidate documents, then ask it to return the most relevant ones in order of decreasing relevance.

````
You are about to be given a set of documents, along with an id of each.
Your task is to select the {k} most relevant documents to answer the user's question.

Here is the user's question:
<question>
{query_text}
</question>

Here are the documents to select from:
<documents>
{joined_docs}
</documents>

Respond in the following format:
```json
{
  "document_ids": str[] # List document ids, {k} elements long, sorted in order of decreasing relevance
}
```
````

## Efficiency Considerations

A key optimization is using document IDs instead of asking Claude to return full text chunks. If you asked Claude to return the complete text of each relevant document, you'd waste time waiting for it to copy large amounts of text.

![](../../_assets/image/8406eef3b45dc9075e62.png)

Instead, assign each text chunk a unique ID ahead of time, then ask Claude to return just those IDs in the preferred order. This makes the re-ranking process much faster while still giving you the reordered results you need.

## Implementation

The re-ranker function gets called automatically after your initial hybrid search completes. Here's the basic structure:

```
def reranker_fn(docs, query_text, k):
    joined_docs = "\n".join([
        f"""
        <document>
        <document_id>{doc["id"]}</document_id>
        <document_content>{doc["content"]}</document_content>
        </document>
        """
        for doc in docs
    ])
    
    # Build prompt with user question and documents
    # Send to Claude with JSON response format
    # Parse and return reordered document IDs
```

You can integrate this into your retriever by passing the re-ranker function as a parameter:

```
retriever = Retriever(bm25_index, vector_index, reranker_fn=reranker_fn)
```

## Results

The re-ranking approach shows clear improvements. When testing the query "what did the eng team do with INC-2023-Q4-011?", the Software Engineering section now correctly appears first, ahead of the Cybersecurity section. Claude successfully identified that the user was specifically asking about the engineering team's involvement with the incident.

## Trade-offs

Re-ranking comes with trade-offs to consider:

- **Increased latency:** You now need to wait for an additional LLM call to complete
- **Improved accuracy:** The LLM can understand context and intent better than pure similarity scores
- **Cost considerations:** Each search now requires an LLM API call

For many applications, the accuracy improvement justifies the additional latency and cost, especially when precise retrieval is critical for your use case.

#### Downloads

- [006_reranking.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289192)
- [report.md
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289192)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/cf1938aef465d89c6c51.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — The hybrid-based retrieval approach that we have implemented is working pretty well. So as we saw at the end of the last video, if we search for what happened with this incident, we're going to get first the cybersecurity and then software engineering. However, there are still some weak points inside our retrieval process. Let me show you an example. I'm going to update the query here to be, what do the engineering team? And notice I put in not engineering, but just in abbreviation of ENG. What do the engineering team do with incident 2023? So now that I am asking specifically about the engineering team and the incident, I would kind of expect

**00:36** — to see section two pop up a little bit. Because remember, section two is about software engineering and the software engineering team and inside of the body of the section, there is mention of this incident. So now this query in my mind personally, I think this really is the most relevant section. But if I rerun this, we're going to see that we still end up getting section 10 and then section 2. So it's clear that even though we have added in a lot of complexity, well, again, still a couple of rough edges. So in this video, we're going to take a look at yet another technique that we can add in to improve our retrieval accuracy. This technique

**01:11** — is referred to as re-ranking. And the idea behind this is super simple. After going through everything that we just covered in the last video, so we're going to still run our vector index and the BM25 index and merge the results, we're then going to add in another post-processing step. Something called a re-ranker. The re-ranker is going to take some number of our search results and pass them off to Claude inside of a prompt. So here's a sample prompt that we might use for a re-ranker. We are going to ask Claude to take a look at the user's question, specifically what happened with incident so and so, and then we're going to provide all the different documents that we have currently found

**01:48** — that seem to be somehow related to the user's question. And then we're going to give Claude a very simple task. We're going to ask Claude to return the three most relevant. And it doesn't have to be three, just me some number of the most relevant documents in order of decreasing relevance. So in other words, go through all the supposedly relevant documents and just reorder them or re-rank them so that the most relevant document is at the top. So Claude is going to take in the instructions and of course it's going to execute the task perfectly and send us back a reorder list of relevant documents. To understand how this really works, let's take a look at a notebook

**02:25** — where I have implemented this reranking strategy. So back over here, I've opened up a new notebook called 006 underscore reranking. There is a ton of setup code inside of here, and then eventually we get to the implementation of a function called re-rankerfn. This function is going to be called automatically by the retriever, after we have ran the initial search process with the vector index and the BM25 index. So we've already gotten back the initial results, we've already merged them, and now we're going to take these merge results and pass them into this re-ranker function. So we are going to iterate over all those documents that we found.

**03:01** — We're going to print them up in a nicely formatted XML structure. We're then going to insert that list into a larger prompt, the one you see right here. This prompt is asking Claude to take a look at the user's question and take a look at the documents that we have found already. We are then going to ask Claude to return a list of documents in order of decreasing relevance. So the first documents we get back should be the most relevant results. Then as usual, we're going to go ahead and use a Assistant Message Prefill and a Stop Sequence just to ensure that we get back some well-formatted JSON. Remember, we could use tools here to ensure that we get back well-structured

**03:38** — JSON, but in this case, it would be a lot of extra work just to get some structured data back. And I think using this Prefill with the Stop Sequence is definitely appropriate. Now, before I say anything else, there's something I want to clarify that might be a little confusing. You'll notice that in this prompt, I'm referring to some document IDs all over the place. But in the diagram I showed you just a moment ago, there is no mention of any IDs whatsoever. So what are these document IDs exactly? Well, it really comes down to efficiency. If we use the prompt I showed you in that diagram just a moment ago and asked Claude to just give us back the most relevant documents or text chunks, we're essentially asking

**04:15** — Claude to send us back the full text of every single text chunk. This would be extremely inefficient because we would just be sitting around and waiting for Claude to copy the text out of each individual chunk. So a better solution would be to generate some random IDs ahead of time and assign them to each document or essentially text chunk. And then ask Claude to just return those IDs. This will be significantly more efficient because Claude can return just a very simple little bit of text that's going to tell us the exact order of chunks that we should be making use of. Well, now that we understand how everything is working, let's actually run the notebook and see if we get some reasonable results.

**04:53** — Now, I've already ran all the different cells inside of here. Make sure you run all the cells as well. I'll go down a little bit and get down to the very bottom here. We're going to ask that same question as before. What happened with incident 2023? So I'll run that and I'll get back same results we had previously back when we had the just hybrid approach. So I got section 10 and then section two. So nothing bad. But now I'm going to update the query. to the one that gave us just a little bit of trouble a moment ago with the hybrid approach. So what did the engineering team do with Incident 2023? And again, my expectation here, my

**05:29** — real hope is to see section two pop up to the top. There's no guarantee that's going to happen. You might get different results than I, but that's personally what I'm going to hope for. So I'm going to run this. And then sure enough, we do, in fact, get software engineering popped up to the top. So that's definitely a good result. Claude has noticed that the user query here really cared about specifically the software engineering team and their relationship to this incident. Well, adding in this re-ranker was definitely a success. On the downside, it increases the latency of our search pipeline, because now we have to wait for a Claude to resolve. But on the plus side, it also

**06:06** — without a doubt increases the accuracy of our search pipeline.

[← Precedente](052-a-multi-index-rag-pipeline.md) · [Successiva →](054-contextual-retrieval.md)
