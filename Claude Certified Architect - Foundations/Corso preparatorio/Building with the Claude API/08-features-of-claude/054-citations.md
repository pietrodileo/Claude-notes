# Citations

[← Indice del corso](../README.md)

**Sezione:** Features of Claude · **Lezione 54 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287771) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When Claude answers questions based on documents you provide, users might assume it's just drawing from its training data. But what if Claude could show exactly where it found specific information? That's where citations come in - a powerful feature that lets Claude reference specific parts of your source documents and show users exactly where each piece of information comes from.

## Why Citations Matter

Imagine asking Claude about how Earth's atmosphere formed and getting a detailed answer. Without citations, users have no way to verify the information or understand that Claude is actually referencing a specific document you provided. Citations solve this transparency problem by creating a clear trail from Claude's response back to your source material.

![](../../_assets/image/0f779834ee5605219b54.jpg)

## Enabling Citations

To enable citations, you need to modify your document message structure. Add two new fields to your document block:

```
{
    "type": "document",
    "source": {
        "type": "base64",
        "media_type": "application/pdf",
        "data": file_bytes,
    },
    "title": "earth.pdf",
    "citations": { "enabled": True }
}
```

The `title` field gives your document a readable name, while `citations: {"enabled": True}` tells Claude to track where it finds information.

## Understanding Citation Structure

When citations are enabled, Claude's response becomes more complex. Instead of simple text, you get structured data that includes citation information for each claim.

![](../../_assets/image/a026e7746bc63911445a.jpg)

Each citation contains several key pieces of information:

- **cited_text** - The exact text from your document that supports Claude's statement
- **document_index** - Which document Claude is referencing (useful when you provide multiple documents)
- **document_title** - The title you assigned to the document
- **start_page_number** - Where the cited text begins
- **end_page_number** - Where the cited text ends

![](../../_assets/image/0243938946967d1b3273.jpg)

## Building User Interfaces with Citations

The real power of citations comes from building user interfaces that make this information accessible. You can create interactive elements where users can hover over citation markers to see exactly where information came from.

![](../../_assets/image/e3c97a25540b8d0c721a.jpg)

This creates a transparent experience where users can:

- See that Claude's answers are grounded in actual source material
- Verify the information by checking the original document
- Understand the context around each cited piece of information

## Citations with Plain Text

Citations aren't limited to PDF documents. You can also use them with plain text sources. When working with text, modify your document structure like this:

```
{
    "type": "document", 
    "source": {
        "type": "text",
        "media_type": "text/plain",
        "data": article_text,
    },
    "title": "earth_article",
    "citations": { "enabled": True }
}
```

With plain text sources, instead of page numbers, you'll get character positions that pinpoint exactly where in the text Claude found each piece of information.

## When to Use Citations

Citations are particularly valuable when:

- Users need to verify information for accuracy
- You're working with authoritative documents that users should be able to reference
- Transparency about information sources is critical for your application
- Users might want to explore the broader context around specific facts

By implementing citations, you transform Claude from a "black box" that provides answers into a transparent research assistant that shows its work. This builds user trust and enables them to dive deeper into your source materials when needed.

#### Downloads

- [002_citations_complete.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287771)
- [earth.pdf
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287771)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/122961ae9048d64a430a.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — In the PDF file that we were just working with, I'm going to scroll down to the very bottom page. And done here at the bottom, you'll notice that it mentions that Earth's atmosphere in oceans were formed by volcanic activity and outgassing. Now, as a little exercise, I want to try to ask Claude a very simple question. I want to ask it how Earth's atmospheres and oceans were formed. And I would probably expect to see some kind of answer that says something like volcanic activity and outgassing. So I'm going to copy this right here and put it into my prompt, and ask Claude. Power, Earth's atmosphere and oceans formed. Now, I'm going to run this really quick. And for me at least, I'll notice that in the very first sentence here, I'm given

**00:37** — a very appropriate answer. I'm told that these were formed by volcanic activity and outgassing. So that's really exactly what I would expect. But I want you to imagine getting this answer from the perspective of a user. When a user sees this generated text, they might think that it's just Claude speaking directly from memory here. And the user might not really understand that we are actually citing some kind of source here. In this case, the source is not perfect. It is Wikipedia, but at least it is something. So what would be really fantastic is if there was some kind of way to somehow inform the user or tell them how we are getting this information. Luckily, Claude has access to a feature called Citations. Citations

**01:13** — allow Claude to refer to some outside source of information directly and say that it got its answer by looking at some other document or some other source of text. Now, let me show you how citations work because once you see it in action, I think you'll have a really good idea of what's going on. I'm going to scroll up to our prompt right here, and I'm going to make a little modification to the first block that we're putting into this message. Right after the source field, I'm going to add in a title of earth.pdf because that is the name of the PDF file that we are opening and a citations field that will be a dictionary with enabled true, like so.

**01:50** — Now I'm going to send off this request again. And let's see what we get back now. Now we're going to see that our response is much more complicated than it was previously. Our content field right here is a list that has some text blocks and some of these text block things have a citations list with something called a citation page location. So let's focus on exactly what a citation page location is for just a moment. Let's show you a diagram. A citation page location is Claude's way of telling us exactly where it got some fact or some piece of information from. So in our case, we got back a structure that has a cited text, document index, document title,

**02:26** — start page, and end page. The cited text is the text out of the source document, in our case, earth.pdf, that is somehow supporting Claude's statement. The document index and the document title tell us exactly where this statement was made, and the start and end page tell us exactly where inside of that document that statement was made. Now, the real intent behind giving you these citations is to allow you to build up a user interface that looks something like this out of Claude's answer. So I took the response that we just got out of Claude. I fed it back into Claude and asked it to render that entire response in a nicely formatted document and give me some popups to represent all the different citations.

**03:03** — But now if I mouse over the one or the two or the three, I'll see a nicely formatted popup appear. This popup contains all the information out of that citation page location object. It is meant to inform the user that Claude's response here, specifically this sentence, really, is being informed by some outside document. So in this case, this sentence is coming from earth.pdf, specifically some text on pages four to five, and the actual text that we're citing is earth's atmosphere was, et cetera, et cetera. So this entire citations feature allows you to build up interfaces like this where a user can be assured that the information being presented by Claude

**03:38** — is coming from some actual outside source. The user can then go and refer to that source and make sure that Claude is correctly interpreting the information inside that outside document. This citations feature is not restricted to only being used with PDF documents. You can also use it with plain text as well. So as a very quick example, in the cell right above, I manually copy pasted in some text out of the PDF document, and I assigned it to a variable of article text. Now I can go back down to where I'm making my request down here, and I'm going to make a big update to this block. I'm going to leave the type of document. I'm going to leave this source, but I'm going to change the type to be text.

**04:16** — I'm going to change the media type to be text slash plain, and then the data. to be article. So that is the text. That was, oh, sorry, it's article text. There we go. So that's the text that I assigned to that variable up there. I'm then going to change the title to how about something like earth article, since it's not really directly a PDF file anymore. And then I can leave the enabled true with citations in there. So now if I run this again, and take a look at the response, we will see that instead of a citation page location, now we get a citation chart location. So this is going to give us a position inside of that big block

**04:53** — of text that Claude is citing from. We can now use this to build up a very similar interface to the one I just showed you inside the browser. So again, you can cite from plain text or PDF documents. Either way, I really recommend you make use of the citations feature anytime that it's critical to make sure that users can somehow investigate how Claude is building up its response and ensure that Claude is drawing information from some source documents, either a PDF or plain text.

[← Precedente](053-pdf-support.md) · [Successiva →](055-prompt-caching.md)
