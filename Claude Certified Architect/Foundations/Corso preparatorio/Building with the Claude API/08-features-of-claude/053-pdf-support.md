# PDF support

[← Indice del corso](../README.md)

**Sezione:** Features of Claude · **Lezione 53 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287768) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Claude can read and analyze PDF files directly, making it a powerful tool for document processing. This capability works similarly to image processing, but with a few key differences in how you structure your code.

## Setting Up PDF Processing

To process a PDF file with Claude, you'll use nearly identical code to what you'd use for images. The main differences are in the file type specifications and variable names for clarity.

Here's how to modify your existing image processing code for PDFs:

```
with open("earth.pdf", "rb") as f:
    file_bytes = base64.standard_b64encode(f.read()).decode("utf-8")

messages = []

add_user_message(
    messages,
    [
        {
            "type": "document",
            "source": {
                "type": "base64",
                "media_type": "application/pdf",
                "data": file_bytes,
            },
        },
        {"type": "text", "text": "Summarize the document in one sentence"},
    ],
)

chat(messages)
```

## Key Changes from Image Processing

When adapting your image processing code for PDFs, you need to update several elements:

- Change the file extension from `.png` to `.pdf`
- Update the variable name from `image_bytes` to `file_bytes` for clarity
- Set the type to `"document"` instead of `"image"`
- Change the media type to `"application/pdf"` instead of `"image/png"`

## What Claude Can Extract from PDFs

Claude's PDF processing capabilities go beyond simple text extraction. It can analyze and understand:

- Text content throughout the document
- Images and charts embedded in the PDF
- Tables and their data relationships
- Document structure and formatting

This makes Claude essentially a one-stop solution for extracting any type of information from PDF documents, whether you need summaries, data analysis, or specific content extraction.

![](../../_assets/image/27ded37757cfae31297e.jpg)

The example above shows Claude successfully processing a Wikipedia article about Earth that was saved as a PDF, demonstrating how it can understand and summarize complex document content in a single sentence.

#### Downloads

- [earth.pdf
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287768)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/577c56a595c17812158c.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Besides images, Claude can also read content directly out of a PDF file. I'm going to show you how you do that in this video. Attached to this video, you will find a document called earth.pdf. If you open it up, you'll see that it's just a couple of pages out of the Wikipedia article on Earth. So make sure you download this PDF file and place it inside the same directory as your notebook. To read a PDF file, we use almost the exact same code that we use for reading an image and feeding the image into Claude. So I'm going to find where we are currently opening up an image right here, and I'm going to change it to earth.pdf. I'm going to rename this variable from image bytes to

**00:37** — how about file bytes, because no longer are we reading an image. I'm going to make sure I update the variable down here as well. I'm going to change the type right here from image to document, and then the media type will go from image slash png to application slash pdf. And then finally, the question that we're asking of Claude about this document, rather than feeding in our big prompt that we have in the previous cell, I'm going to ask Claude to summarize the document in one sentence. And let's see what we get out of Claude. So I'm going to run this. And there's the summary. It looks like it successfully read the contents of

**01:14** — that PDF file. Now, Claude has the ability to not only read text out of a PDF, it can also read images or charts, tables, and so on. So you should really think of Claude as being like a one stop shop for extracting just about any kind of information out of a PDF document.

[← Precedente](052-image-support.md) · [Successiva →](054-citations.md)
