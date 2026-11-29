# A Multi-index RAG pipeline

[← Indice del corso](../README.md)

**Sezione:** Retrieval Augmented Generation · **Lezione 52 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289193) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When you have both semantic search (vector embeddings) and lexical search (BM25) working independently, the next step is combining them into a unified search pipeline. This hybrid approach leverages the strengths of both methods to deliver more accurate results.

![](../../_assets/image/4c6938cb33e3833704ae.png)

## Creating a Unified Interface

Both search implementations share nearly identical APIs - they both have `add_document()` and `search()` methods that work the same way. This consistency makes it straightforward to wrap them in a single `Retriever` class.

![](../../_assets/image/ef3f1e167d88c81d038a.png)

The Retriever acts as a coordinator that forwards user queries to both indexes, collects their results, and merges them into a single ranked list.

![](../../_assets/image/9b639887eef558f6edd9.png)

## Reciprocal Rank Fusion

The challenge is merging results from different search methods that use different scoring systems. Vector search returns cosine similarity scores, while BM25 returns relevance scores - you can't simply combine these numbers directly.

Instead, we use a technique called Reciprocal Rank Fusion (RRF). This method focuses on the rank position of results rather than their raw scores.

![](../../_assets/image/edd3c47ed18c2e025841.png)

Here's how it works with an example. Say your vector search returns sections 2, 7, and 6 in that order, while BM25 returns sections 6, 2, and 7. To merge these:

![](../../_assets/image/d8573ed3d513dc055832.png)

First, create a table showing each text chunk and its rank from both search methods:

- Section 2: Rank 1 from vector, rank 2 from BM25
- Section 7: Rank 2 from vector, rank 3 from BM25
- Section 6: Rank 3 from vector, rank 1 from BM25

![](../../_assets/image/3a8089b09dd8d17f343a.png)

Then apply the RRF formula to calculate a combined score for each chunk:

```
RRF_score(d) = Σ(1 / (k + rank_i(d)))
```

Where `k` is a constant (typically 60, but we'll use 1 for clearer results) and `rank_i(d)` is the rank of document `d` in the i-th search result.

![](../../_assets/image/cd9de9bb03043db966b9.png)

For our example:

- Section 2: 1.0/(1+1) + 1.0/(1+2) = 0.833
- Section 7: 1.0/(1+2) + 1.0/(1+3) = 0.583
- Section 6: 1.0/(1+3) + 1.0/(1+1) = 0.75

![](../../_assets/image/269c1627fd1a5355b8de.png)

The final ranking becomes: Section 2 (0.833), Section 6 (0.75), Section 7 (0.583). This makes intuitive sense - Section 2 performed well in both searches, Section 6 had mixed results, and Section 7 ranked lower overall.

![](../../_assets/image/fb0ea15b2cb79f128396.png)

## Implementation

The Retriever class implementation is straightforward:

![](../../_assets/image/b440c426870fd3c8df0c.png)

```
class Retriever:
    def __init__(self, *indexes):
        self._indexes = list(indexes)
    
    def add_document(self, document):
        for index in self._indexes:
            index.add_document(document)
    
    def search(self, query_text, k=1, k_rrf=60):
        # Get results from all indexes
        all_results = [index.search(query_text, k) for index in self._indexes]
        
        # Apply reciprocal rank fusion
        # ... merge logic here ...
```

![](../../_assets/image/14dfa7893201f507dd01.png)

The merge logic tracks document ranks across all search results, calculates RRF scores, and returns the top-k documents sorted by their combined scores.

## Testing the Hybrid Approach

When testing with the query "what happened with INC-2023-Q4-011?", the hybrid approach delivers much better results than vector search alone:

![](../../_assets/image/7b2692d6bba92d84e167.png)

The results now correctly prioritize:

1. Section 10: Cybersecurity Analysis (the actual incident report)
2. Section 2: Software Engineering (relevant context)
3. Section 5: Legal Developments (less relevant but still related)

![](../../_assets/image/d0fdab1f0875f8a523ec.png)

## Benefits of the Hybrid Architecture

This design offers several advantages:

- **Modular design**: Each search index is implemented independently with the same API
- **Easy extensibility**: You can add new search methods by implementing the same `search()` and `add_document()` interface
- **Better accuracy**: Combines semantic understanding with exact keyword matching
- **Flexible fusion**: The RRF algorithm works regardless of how many search indexes you combine

![](../../_assets/image/0326881a312c51f3b848.png)

The consistent API means you could easily add a third search index - perhaps one that specializes in named entity recognition or handles specific document types - and the Retriever would automatically incorporate its results into the final ranking.

![](../../_assets/image/515a0601cb9f54875bb5.png)

This hybrid search foundation provides significantly more robust retrieval than either method alone, setting up your RAG pipeline for better performance across a wider range of query types.

#### Downloads

- [report.md
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289193)
- [005_hybrid.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289193)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/5d3dde8187ab2ca27f90.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — We now have an implementation for semantics search and an implementation for lexical search. So now we need to wire these things up together. Let me show you how we're going to do that. The first thing to notice is that the implementation for both these searching functionalities have the almost exact same public API. So we have a vector index class on the left hand side that has methods like add document and search, and we have almost identical methods inside of our BM25 index as well. So to connect these two things together into a single search pipeline, we're going to wrap them up inside of a new class that we will call retriever. This retriever is going to receive a user's question and

**00:37** — then forward it on to the search methods of vector index and BM25 index. The retriever will then receive the results from both them and figure out some way of actually merging the results together. Now it turns out that the merge operation is actually a little bit tricky. So I want to go into all bit of detail on how you can merge results that are coming out of these different search methodologies. To combine the results together, we're going to use a technique known as reciprocal rank fusion. The easiest way to understand this technique is to go through an example. So let's do that right now. Let's imagine that we run a search on the vector index and we get outputs of section 27 and

**01:13** — then 6. And then we do the same exact search on BM25 and we get 6, 2, and 7. So now we need to take these two list of results and combine them together in some way. To do so, I'm going to take all the search results and put them together on a single table, like so. So now I've got text chunk 27 and 6 and I've recorded the rank from the vector index output and the rank from the BM25 index output. And to be clear, when I'm talking about rank, I just mean kind of search output position. So rank 1, 2, 3, rank 1, 2, 3, I'm just kind of putting those same exact numbers on this chart down here. Once

**01:49** — I have all those ranks in place, I'm then going to apply a formula. Here's the exact formula right here, and I know it looks really terrible, but don't worry, it's not as complicated as it looks. Here's how it works. For every rank column we have, so like that column right there and that column right there, we're going to write out a separate term. So here's the term for the first column, here's the term for the second column. In the first term, we're going to write out 1 over 1 plus whatever number is right there. So we end up with 1 over 1 plus 1. And then the second term will be 1 over 1 plus whatever number is right there. So 1 over 1 plus 2.

**02:26** — Once we have calculated the score for each text chunk, we're then going to sort the table based upon score from greatest to least. So we're going to end up with something like this. So we'd end up with text chunk for section 2 as being the most relevant search result. Section 6 would be the second most and section 7 would be the least relevant. And this kind of makes sense. We can kind of visually confirm that these outputs make sense if you just look at the individual rank outputs from each search methodology. So section 2 was rank 1 and 2. That means, hey, in general, it's trending up towards the top. Section 6 is 1 and 3. That's kind

**03:03** — of like in the middle. It has a good score in a bad score. And then section 7 is 2 and 3. And so it trends down towards the bottom. So with a visual inspection, the results, I think, do make a decent amount of sense. All right. So now that we understand how we're going to combine the results together, let's go back over to our Jupyter notebook. And we're going to take a look at a sample implementation of a retriever class and a sample implementation of merging the results. Okay, so back over here, I move on to the next notebook, which is 005 hybrid. Once again, there's a lot of setup up here. So I've got the vector database implementation, the VM25 implementation,

**03:40** — and now I've added in a implementation for the retriever class as well. The retriever has method of add document. And if you call add document, it's just going to take whatever document you pass in and pass it off to each of the different indexes that are contained inside the retriever. So in our case, our indexes are the vector index and the BM25 index. Then the retriever also has a search function. If you pass in some query text to it, that query text will be passed off to each of the different indexes that are contained inside the retriever. We then take all the results that come back and combine them together. So here is the merge logic that

**04:16** — implements that reciprocal rank fusion. All right, so time to do a little test here. Now, I want you to recall what led us down this entire path was back on our vector database implementation. So this notebook over here, we found that if we search for something like what happened with incident 2023, we got back some unexpected results where we had section 10, which was good as the first result. And then section three was the second result. And that was really unexpected. We want that second result to be software engineering. So when we now run this hybrid approach that combines together multiple different indexes, my

**04:53** — hope is that we're going to get first section 10 and then whatever section the software engineering one is. I think it's section two. So let's test this out inside of our new notebook. I'm going to go down to the bottom. And I'll do a results is retriever, search what happened with incident 2023 Q4011. And I'm going to get the first three search results. And then once again, I'm going to print them all out like so. And I'll do the score, a new line, the

**05:30** — content of the document, but just the first 200 lines. And then just a little separator between each chunk. So I'm going to run this. And now we get, hey, some much better search results than what we had before. So I've got section 10, and then section 2, exactly what we wanted. And then section 5, but that one's not super relevant here. So we now have a much better output by combining together these two different search techniques. And the nice thing about this is we were able to author each of these indexes kind of in isolation. They're their own separate classes. And because we made each implementation have the same exact

**06:06** — API with that search function and the add document function, we were able to easily wrap them up into this larger retriever class. So if you wanted to, we could absolutely add in some additional search index here that maybe implements some other completely different searching functionality. And as long as it has that search function and the add document function, we can very easily add it, have it generate some results, and then merge the results along with the results coming from the other search methodologies as well. Okay, so let's say this is a good success, but we're not quite done yet. There's still some other techniques that we're going to go over to improve the accuracy of

**06:43** — our RAG pipeline.

[← Precedente](051-bm25-lexical-search.md) · [Successiva →](053-reranking-results.md)
