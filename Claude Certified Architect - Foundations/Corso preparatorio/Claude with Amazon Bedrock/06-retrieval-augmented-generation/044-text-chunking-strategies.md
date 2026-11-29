# Text chunking strategies

[← Indice del corso](../README.md)

**Sezione:** Retrieval Augmented Generation · **Lezione 44 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276782) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Text chunking is one of the most critical steps in building a RAG (Retrieval Augmented Generation) pipeline. How you break up your documents directly impacts the quality of your entire system. A poor chunking strategy can lead to irrelevant context being inserted into your prompts, causing your AI to give completely wrong answers.

![](../../_assets/image/08a9e2c080da79ff712a.png)

Consider this example: you have a document with sections on medical research and software engineering. If you chunk poorly, a user asking "How many bugs did engineers fix this year?" might get information about medical research instead of software engineering, simply because the medical section happened to contain the word "bug" in a different context.

![](../../_assets/image/c67f0a3e2a4c10cbd0c9.png)

This demonstrates why chunking strategy matters so much. The goal is to create chunks that maintain semantic coherence and provide useful context when retrieved.

![](../../_assets/image/5815fac699e42c59d12f.png)

## Three Main Chunking Strategies

![](../../_assets/image/5d218f3342679dd68330.png)

There are three primary approaches to dividing text into chunks:

- **Size-based:** Divide text into strings of equal length
- **Structure-based:** Split based on document structure (headers, paragraphs, sections)
- **Semantic-based:** Group related sentences or sections using NLP techniques

## Size-Based Chunking

Size-based chunking is the most straightforward approach. You simply divide your document into chunks of roughly equal character or word count. It's easy to implement and works reliably across different document types.

![](../../_assets/image/b0909eb3832d7269ae6f.png)

However, this approach has clear downsides:

- Words get cut off mid-sentence
- Chunks lose important context from surrounding text
- Related content might be split across multiple chunks

![](../../_assets/image/78871fa58c1487abfc21.png)

## Adding Overlap

To address the context problem, you can implement an overlap strategy. Each chunk includes some characters from neighboring chunks, providing additional context and ensuring important information isn't lost at chunk boundaries.

![](../../_assets/image/9764bfcaff49db7b0c73.png)

While this creates some duplication, the trade-off is usually worth it for the improved context each chunk receives.

## Structure-Based Chunking

When your documents have consistent formatting (like markdown with clear headers), structure-based chunking can produce excellent results. You split on structural elements like headers, creating chunks that align with the document's natural organization.

![](../../_assets/image/204b0bdea798d56d61ef.png)

This works beautifully for well-formatted documents but requires guarantees about document structure. It won't work reliably with plain text files or inconsistently formatted documents.

## Implementation Examples

Here are three practical chunking functions you can implement:

### Character-Based Chunking

```
def chunk_by_char(text, chunk_size=150, chunk_overlap=20):
    chunks = []
    start_idx = 0
    
    while start_idx < len(text):
        end_idx = min(start_idx + chunk_size, len(text))
        chunk_text = text[start_idx:end_idx]
        chunks.append(chunk_text)
        
        start_idx = (
            end_idx - chunk_overlap if end_idx < len(text) else len(text)
        )
    
    return chunks
```

### Sentence-Based Chunking

```
def chunk_by_sentence(text, max_sentences_per_chunk=5, overlap_sentences=1):
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks = []
    start_idx = 0
    
    while start_idx < len(sentences):
        end_idx = min(start_idx + max_sentences_per_chunk, len(sentences))
        current_chunk = sentences[start_idx:end_idx]
        chunks.append(" ".join(current_chunk))
        
        start_idx += max_sentences_per_chunk - overlap_sentences
        
        if start_idx < 0:
            start_idx = 0
    
    return chunks
```

### Section-Based Chunking

```
def chunk_by_section(document_text):
    pattern = r"\n## "
    return re.split(pattern, document_text)
```

## Choosing the Right Strategy

Your choice of chunking strategy depends entirely on your specific use case:

- **Character-based:** Most reliable fallback, works with any document type
- **Sentence-based:** Good balance of context and meaning for prose
- **Section-based:** Excellent results when you have structured documents

For user-uploaded documents with no formatting guarantees, character-based chunking is often your safest bet. For well-structured internal documents, section-based chunking can provide superior results. Sentence-based chunking works well for most prose but can struggle with code or technical documents that use periods in unexpected ways.

Remember that chunking is often an iterative process. Start with a simple approach, test it with your specific documents and use cases, then refine based on the quality of results you're getting from your RAG system.

#### Downloads

- [001_chunking.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276782)
- [report.md
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276782)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/768e03065882a84ad459.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Inside of this video and the next couple of videos, we're gonna start to implement our own custom rag workflow inside of a series of different notebooks. We're gonna first focus on just making the most simple basic rag setup we can possibly make, and then we're going to add in some additional steps over time. Now, as a reminder, a typical rag pipeline looks a little bit like this to really simplify things. We're gonna take a source document, break it up into chunks of text, then whenever user asks us a question, we're gonna find some relevant chunk of text, put it into a prompt, and that's pretty much the entire thing. So step one of this entire flow is to take a source document and break it up into chunks of text.

**00:36** — Now, believe it or not, this process of taking a document and breaking it up into separate chunks is one of the more complex steps of the entire rag pipeline, simply because how we chunk our document up has a huge output on the quality of our rag pipeline. And I wanna give you an example right away to help you understand why that's the case. So take a look at this source document. It's just a couple of little lines, and it's supposed to kind of represent some kind of report from a company or something like that. And just reading through it really quickly, we can see there's really three general areas. We have a header, we have a section about medical research, and then a section about software engineering.

**01:13** — Now, there are many ways in which we could divide this thing up into separate chunks, but I'm just gonna suggest one way. I'm gonna say for every kind of distinct line inside this document, we're gonna make a separate chunk. So we'd end up with about five separate chunks like the ones you see right here. If you consider each of these different chunks now, you'll notice something really interesting. The third chunk of text right here is all about medical research. That's what this text is about. It was inside of the medical research section, but it contains the word bug. So at kind of a high level, if you just glanced at this paragraph alone, it is almost like it's kind of about software engineering, just because it contains the word bug.

**01:48** — And then likewise, down here, we have the software engineering section, and inside of it is the word infection vectors. Infection vectors is a little bit more of a medical term. So once again, we have a section that is about software engineering, but the language inside of it is kind of about medical research. So now we want you to think about what would happen if we took these chunks and we add them into our rag pipeline. Let's imagine that a user asked a question of something like how many bugs did engineers fix this year? So now our job as a part of the rag pipeline would be to find the chunks of texts we have that are most relevant for the user's question.

**02:24** — Well, the user said something about bugs. So, well, at first glance, this chunk of text right here seems relevant, just because it contains the word bug. So we might decide to take this chunk of text and add it as context into the overall prompt. And as you can tell right away, this is a huge error. The user wants to understand something about software engineering from the report. So we definitely wanted this section, but we erroneously got something about medical research instead. So this is an example where a chunking strategy can easily introduce huge errors and very bad context inserts into your prompt.

**03:01** — So to solve this problem, we're gonna spend a lot of time thinking about how we're going to take our original source document and break it up into different chunks of text. In this video, we're going to cover three different chunking strategies or methods to divide our document into separate chunks of text, each of which have some feature or some technique meant to address the problem that we just saw. So we are going to discuss size-based chunking, structure-based, and semantic-based. The first one we're going to cover is size-based chunking. This is where we take our big old document, so a big chunk of text, and we just divide it into a number of strings of equal length.

**03:37** — This is by far the easiest technique to implement, and it's also probably the one you're gonna see most often in production implementations. So let's take a look at how size-based chunking is done. With size-based chunking, we're going to take our original document and divide it into some number of strings of more or less equal length. In our particular case, we have a source document with about 325 characters. So we could decide just completely arbitrarily to divide that into three separate chunks, and that means each chunk would have about 108 characters or so. So we might take the first 108 characters, put them in the chunk one,

**04:13** — the next 108, put them in the chunk two, and just repeat for the entire document. Now, very simple technique, but right away, it has a big downside, and that is that each chunk is probably gonna end up with some number of cut-off words inside of it. You could see right away, the first chunk has the word significant cut-off. So it's just significant key in the first chunk, and then it ends the word in the next one. In addition, each chunk ends up lacking context. So for example, the third chunk down here, unfortunately does not really include the section header that was right above it, and this section header would have provided a lot of context on what this text right here is really talking about.

**04:51** — So to solve this problem that starts to come up right away if you use size-based chunking, we can implement a overlap strategy. An overlap strategy is where we are still going to do size-based chunking, but we're also going to include a little bit of overlap from the neighboring chunks. So for example, we have the original chunk one right here, but we might decide to include just a number of characters from the next chunk down. So in this case, we might include the rest of the word significant plus the end of that entire sentence. So we would end up with a chunk that looks like this that just has a little bit more meaning to it. And then for chunk two, we would still have the body

**05:26** — be this area right here, but we'd include an overlap of some number of characters from before the chunk and after the chunk. So with the strategy, we are going to end up with a decent amount of duplicated text. For example, in this case, we have section one medical research inside the second chunk, and that was also included inside the first one as well. So there is duplication of text, but the upside here is that each chunk of text has in general a little bit more context provided for it. The next kind of strategy that you're going to see is structure-based chunking. This is where we are going to divide up the text based upon the overall structure of our document.

**06:01** — So we might try to find headers, or paragraphs, or general sections and use those as our dividing lines for each chunk. Implementing this strategy of chunking with our document would be really easy because our document is written with markdown syntax. We know that because it has the little pounds right here, the double hashes for each section. So we might look for these little pound symbols and then say that every time we see this kind of symbol, that means we must be starting a brand new section. So we could very easily write out some code to programmatically split on the double hash characters, and we would end up with some pretty well-formed sections, like what you see right here. Now this might sound like a fantastic strategy, but unfortunately, reality just doesn't favor it

**06:38** — quite so often. In many cases, you are going to be trying to ingest documents that are not formatted with markdown syntax at all. They might be plain PDF documents that just contain plain text, in which case you will not get these very clearly delineated sections. So again, even though this seems like a great technique, implementing it can be really challenging, especially if you do not have any guarantees around the structure of your different documents. The last chunking strategy that we are going to discuss is semantic-based chunking. This is where you might take all of your text, divide it up into sentences or sections, and then use some kind of natural language processing technique

**07:14** — to figure out how related each consecutive sentence is. You'll then build up your chunks out of groups of these somehow related sentences or sections. Now, as you can tell just by the description, this is by far definitely more advanced technique, so we're not going to look too closely into the actual implementation. The only reason I mention it at all is just to make it clear that there's really no set finite

[← Precedente](043-introducing-retrieval-augmented-generation.md) · [Successiva →](045-text-embeddings.md)
