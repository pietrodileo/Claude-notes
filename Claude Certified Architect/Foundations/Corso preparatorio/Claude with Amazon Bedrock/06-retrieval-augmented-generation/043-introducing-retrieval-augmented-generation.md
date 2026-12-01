# Introducing Retrieval Augmented Generation

[← Indice del corso](../README.md)

**Sezione:** Retrieval Augmented Generation · **Lezione 43 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276780) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Retrieval Augmented Generation (RAG) is a technique that helps you work with large documents by breaking them into smaller pieces and only feeding Claude the most relevant chunks for each question. Instead of overwhelming the model with an entire 800-page financial report, RAG lets you extract just the sections that matter for answering specific queries.

## The Problem with Large Documents

When you have a massive document and want to ask Claude specific questions about it, you face a fundamental challenge: how do you get the right information to Claude without hitting limits or degrading performance?

![](../../_assets/image/053fd14261c0dbda9803.png)

Consider asking "What risk factors does this company have?" about a lengthy financial document. The document contains the answer, but Claude needs access to the relevant content to help you.

## Option 1: Include Everything in the Prompt

The straightforward approach is extracting all text from the document and stuffing it into a single prompt:

![](../../_assets/image/1ddf5f0147c2706ecea5.png)

This method has serious limitations:

- Hard token limits mean very long documents simply won't fit
- Claude becomes less effective with extremely long prompts
- Larger prompts cost more money and take longer to process
- Performance degrades when there's too much information to sift through

## Option 2: Break Documents into Chunks

RAG takes a smarter approach by preprocessing documents into manageable pieces, then retrieving only the relevant chunks for each question.

![](../../_assets/image/772f7d7f6b62e5327c73.png)

Here's how it works:

1. Split the document into smaller chunks (Strategy Outlook, Risk Factors, Balance Sheet, etc.)
2. When a user asks a question, analyze what they're looking for
3. Find the chunks most relevant to their question
4. Include only those relevant chunks in the prompt to Claude

![](../../_assets/image/a5ccfdb58bcba24ae8d9.png)

For a question about company risks, the system would identify and retrieve the "Risk Factors" chunk, giving Claude focused, relevant context instead of the entire document.

## Benefits of RAG

- Claude can focus on only the most relevant content
- Scales to very large documents and multiple documents
- Works across document collections, not just single files
- Smaller prompts mean faster processing and lower costs

## Challenges with RAG

RAG introduces complexity that you need to manage:

- Requires a preprocessing step to chunk documents
- Need a search mechanism to find relevant chunks
- Retrieved chunks might not contain all necessary context
- Many different ways to chunk text - which approach works best?

You can chunk documents by equal portions, by headers and sections, by semantic meaning, or other strategies. Each approach has tradeoffs you'll need to evaluate for your specific use case.

## When to Use RAG

RAG shines when you're working with large documents or document collections where users ask specific questions that only require portions of the content. The preprocessing complexity pays off when you need to scale beyond what fits in a single prompt, when you want faster responses, or when you're managing costs across many queries.

The key is analyzing whether the technical overhead of implementing chunking, search, and retrieval makes sense for your particular application. Sometimes the simple "dump everything in a prompt" approach works fine - other times, RAG becomes essential for making your system practical and performant.

## Copertura del video

Il player non espone una traccia di sottotitoli. La scheda testuale del corso è conservata sopra; il parlato e le dimostrazioni esclusivamente visive non sono trascritti. Consultare il video nella lezione originale.

[← Precedente](../05-tool-use/042-quiz-on-tool-use.md) · [Successiva →](044-text-chunking-strategies.md)
