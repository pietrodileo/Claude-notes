# PDF support

[← Indice del corso](../README.md)

**Sezione:** Features of Claude · **Lezione 55 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/308839) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Claude can read and analyze PDF documents just as easily as it handles images. This capability opens up powerful possibilities for document analysis, summarization, and question-answering workflows.

## Setting Up PDF Processing

To work with PDFs, you'll need to make a few key changes to the standard message structure. The process is similar to image handling, but with some important differences in the document specification.

First, read your PDF file as binary data:

```
with open("./earth.pdf", "rb") as f:
    file_bytes = f.read()
```

## Document Message Structure

The message structure for PDFs differs from images in several ways. Instead of an "image" object, you'll use a "document" object with these required fields:

```
add_user_message(
    messages,
    [
        {"document": {"format": "pdf", "name": "earth", "source": {"bytes": file_bytes}}},
        {"text": "Summarize this document in one sentence"},
    ],
)
```

Key points about the document structure:

- Use `"document"` instead of `"image"`
- Set `"format": "pdf"`
- Include a `"name"` field with the filename without extension
- The `"source"` contains the file bytes

When you run this code, Claude analyzes the entire PDF content and provides a comprehensive response. In this case, it successfully summarized the Earth Wikipedia article, demonstrating its ability to process multi-page documents with complex layouts, images, and structured information.

## What Claude Can Do with PDFs

Claude can handle various PDF processing tasks:

- Extract and summarize key information
- Answer specific questions about document content
- Analyze document structure and formatting
- Process multi-page documents efficiently
- Work with PDFs containing both text and images

The PDF processing capability becomes even more powerful when combined with other features like citations, which allow Claude to reference specific parts of the document in its responses. This makes it particularly useful for research, document analysis, and content extraction workflows.

#### Downloads

- [003_pdf.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/308839)
- [earth.pdf
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/308839)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/434d140efffead50bd4c.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Besides reading images, Claude can also very easily read the contents of a PDF document as well. Let me show you a quick example of this. First, attach this lecture. You'll find a PDF file named earth.pdf. This is a printout of the first three pages of the Wikipedia article on earth. So it just has a couple of different facts around earth and our entire planet and whatnot. Make sure you download this attachment and put it in the same directory as your notebook. So if my notebook is inside this directory right here, I should see earth.pdf right next to it. Then to read the contents of that PDF and chat with it, all we do is change a couple of different properties in

**00:37** — this exact same code that we have right here. So first, rather than opening up that image, I'm going to instead open up .slash.earth.pdf. Then just to kind of do things right here, we shouldn't really call this image bytes anymore, I'm going to rename it to be file bytes. And I'll make sure that I update the name down here as well. Now here's the only tricky part. We need to make a couple of updates to the structure right here, specifically the image part. So I'm going to first change image to document. I'm going to change the format to PDF. And then right after the format PDF, I'm going to add

**01:13** — in another key value pair with a name of Earth. So the idea here is that this is supposed to be the name of the file that you are attaching, but without any extension. So there should not be a earth.pdf. It's just earth by itself. Then we can update our prompt. I'm going to put in a hard code string right here. I'll ask Claude to summarize this document in one sentence. Then I'm going to run this and we'll see what we get. All right, so clearly, Claude was able to read that PDF,

**01:49** — take a look at all the content inside of it, and give us some reasonable response. Reading the contents of a PDF can be incredibly useful, especially when you combine it with another feature that we'll take a look at in just a moment called citations.

[← Precedente](054-image-support.md) · [Successiva →](056-citations.md)
