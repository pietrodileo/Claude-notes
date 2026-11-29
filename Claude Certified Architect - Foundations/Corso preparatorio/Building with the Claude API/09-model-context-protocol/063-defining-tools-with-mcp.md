# Defining tools with MCP

[← Indice del corso](../README.md)

**Sezione:** Model Context Protocol · **Lezione 63 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287797) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Building an MCP server becomes much simpler when you use the official Python SDK. Instead of manually writing complex JSON schemas for tools, the SDK handles all that complexity for you with decorators and type hints.

![](../../_assets/image/0ebc4cadaf0f94f3f96b.jpg)

In this example, we're creating an MCP server that manages documents stored in memory. The server will provide two essential tools: one to read document contents and another to update them through find-and-replace operations.

## Setting Up the MCP Server

The Python MCP SDK makes server creation incredibly straightforward. You can initialize a complete MCP server with just one line:

```
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")
```

For this implementation, documents are stored in a simple Python dictionary where keys are document IDs and values contain the document content:

```
docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditure",
    "outlook.pdf": "This document presents the projected future performance of the",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment"
}
```

## Tool Definition with Decorators

![](../../_assets/image/be9f8991e78d1ff6128f.jpg)

The SDK transforms tool creation from a verbose process into something clean and readable. Instead of writing lengthy JSON schemas, you use Python decorators and type hints.

## Creating the Document Reader Tool

The first tool allows Claude to read any document by its ID. Here's the complete implementation:

```
@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    
    return docs[doc_id]
```

The `@mcp.tool` decorator automatically generates the JSON schema that Claude needs. The `Field` class from Pydantic provides parameter descriptions that help Claude understand what each argument expects.

## Building the Document Editor Tool

The second tool performs simple find-and-replace operations on documents:

```
@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the documents content with a new string."
)
def edit_document(
    doc_id: str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, including whitespace."),
    new_str: str = Field(description="The new text to insert in place of the old text.")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)
```

This tool takes three parameters: the document ID, the text to find, and the replacement text. The implementation uses Python's built-in string `replace()` method for simplicity.

## Error Handling

Both tools include basic error handling to manage cases where Claude requests a document that doesn't exist. When an invalid document ID is provided, the tools raise a `ValueError` with a descriptive message that Claude can understand and potentially act upon.

## Key Benefits of the SDK Approach

- Automatic JSON schema generation from Python type hints
- Clean, readable code that's easy to maintain
- Built-in parameter validation through Pydantic
- Reduced boilerplate compared to manual schema writing
- Type safety and IDE support for development

The MCP Python SDK transforms what used to be a complex process of writing tool definitions into something that feels natural for Python developers. You focus on the business logic while the SDK handles the protocol details.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/c8a740f6fe31fba068a4.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Let's start to make an MCP server for our CLI chatbot. As you saw, the CLI itself already works, and we can already chat with Claude, but there's no additional functionality around the MCP server tied to it just yet. So we're going to work on adding in this MCP server that is going to have two tools in it for right now. It's going to have one tool to read a document and one tool to update the contents of a document. The implementation of the server is going to be placed into the MCP server.py file inside of the root project directory. Inside of here, I've already gone through a little bit of work to set up a basic MCP server. And then I defined a collection of documents that are going to exist

**00:37** — only in memory. And then finally, I put together some different to-do items. So these are different tasks that you and I are going to complete inside of this file. For right now, as I just mentioned, we're going to be working only on these first two items, writing out two tools. Now we have authored tools in the past, and we saw that, oh, there's a lot of syntax there. There's those big JSON schemas. But I got good news for you here. In this project, we're making use of the official MCP Python SDK. So that's what this MCP packages we're making use inside of here. This MCP package is going to create our MCP server

**01:13** — for us with just one line of code, like what you see right there. This SDK also makes it really easy to define tools. To define a tool, all we have to do is write out what you see on the right-hand side over here. This will make a tool named add integers with this description and two arguments that are going to be required to be passed into it. Once we write out a tool definition like this, behind the scenes, MCP is going to generate a tool JSON schema for us, which we can take and pass off to Claude. So right away, as you can see, it starts to get a lot easier to do some basic things like defined tools. Now, as I

**01:48** — mentioned, our first task is going to be to implement these two different tools. So let's go back over to our MCP server.py file right away, and we're going to start to implement the first tool of reading a document. So the only goal here is to take in the name of some document and return the contents of it. All of our documents are already placed inside of this docs dictionary. The keys are the IDs or essentially names of a document, and the value is a document's contents. So our tool is really simple. We're going to take in one of these strings, look up the appropriate value inside this docs dictionary, and then return it. That's all we need to do. So to implement this,

**02:25** — I'm going to find the first to do and right underneath it, I'm going to define a new tool by writing out at mcp.tool. I'm going to give this tool a name of read\_contents and a description of read the contents of a document and return it as a string. And remember, in a perfect world, we put in a really fleshed out description right here to make sure it's super clear to Claude, exactly when to use this tool. But right now, just as usual, to save a little bit of time and keep you from having to type out a bunch of text here, I'm just going to leave in a very simple description. then I will define my

**03:01** — actual tool function. So this is the function to run whenever we decide to run this tool. I will call it read\_document. It's going to take in a argument of doc\_id that is going to be a string. I'm going to set that to a field with a description of ID of the document to read. And then we need to make sure that we import this field class at the top. So I'm going to go up to the top and add an import from pydantic import field. then back down here inside of the function

**03:39** — body, I'm going to put in my actual implementation. So the first thing I'm going to do is just make sure I handle the case in which Claude asks for a document that doesn't actually exist. So I'll say if doc\_id not in docs. So in other words, if the provided document ID is not found as a key inside of this dictionary, then I'm going to raise a value error with an f-string of "doc with id {doc\_id} not found". ID not found. And then if we get past that check, I'll go ahead and return the actual document. So I'll return docs[doc\_id]. And that's it, that's all it takes to define a tool. So

**04:16** — we've specified the name of the tool, its description, the argument that is expected, its type, and a description for that argument as well. All these different decorators and field types and whatnot are all going to be taken together by this Python MCP SDK, and it's going to generate a JSON schema for us. Now that we've implemented this first tool, I'm going to remove the to-do right there. And then we will implement our other tool, the one to edit a document. So we're going to repeat the exact same process. I'll say MCP dot tool. I'll give it a name of edit\_document

**04:53** — with a description of edit a document by replacing a string in the documents context or semi content with a new string. Then for the implementation, I'll call this function edit\_doc. Or so we'll be consistent, call edit\_document. And then we're going to take in a couple of different arguments here. First is going to be a document ID and then a old string to find and then a new string to replace the old string with. So let's write this all out. We're going to have a doc\_id. That will be a string with a description

**05:30** — of ID of the document. that will be edited. old\_string will be a string with a description of the text to replace must match exactly including white space. And then our new\_string. the new text to insert in place of the old text. So our document editing here is just a very simple find and replace. That's it. Once again, inside of here, I'm going to make sure that Claude

**06:08** — is asking for a document that actually exists. So if doc\_id not in docs, raise value\_error with an f-string of "doc with id {doc\_id} not found". And then if we do find the correct document, here's how we will do our edit. We'll say docs [doc\_id] = docs[doc\_id]. replace(old\_string, new\_string). And that's it. All right. So just like that, we have put together two tool implementations

**06:43** — really, really quickly. I can't repeat it enough defining tools with this MCP Python SDK is a lot easier than writing out the schema definition manually. Now that we've got both tools put together, I'm going to delete the Tudu right there. Okay, so this is a good start. We have put together our MCP server and we've implemented two tools inside of it.

[← Precedente](062-project-setup.md) · [Successiva →](064-the-server-inspector.md)
