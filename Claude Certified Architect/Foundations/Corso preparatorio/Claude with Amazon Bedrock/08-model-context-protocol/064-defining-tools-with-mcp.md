# Defining tools with MCP

[← Indice del corso](../README.md)

**Sezione:** Model Context Protocol · **Lezione 64 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276800) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Building an MCP server becomes much simpler when you use the official Python SDK. Instead of manually writing complex JSON schemas for tools, you can define them with decorators and let the SDK handle the heavy lifting.

![](../../_assets/image/50f74c80eed8781fce79.png)

In this example, we're creating an MCP server that manages document operations. The server will have two main tools: one to read document contents and another to update them. All documents exist in memory as a simple dictionary where keys are document IDs and values are the content strings.

## MCP Python SDK Benefits

The MCP project provides official SDKs for building servers and clients across multiple programming languages. Using the Python SDK offers several advantages:

- Creates MCP servers with minimal boilerplate code
- Automatically generates JSON schemas from Python function signatures
- Simplifies tool definition through decorators
- Handles type validation and error handling

![](../../_assets/image/e1172c8d97d45121f415.png)

Here's how easy it is to define a tool with the SDK. The `@mcp.tool` decorator, combined with type hints and field descriptions, automatically creates the proper tool schema that Claude can understand and use.

## Setting Up the Server

The basic server setup requires just a few lines:

```
from mcp.server.fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("DocumentMCP", log_level="ERROR")

docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures",
    "outlook.pdf": "This document presents the projected future performance of the system",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment"
}
```

## Implementing the Read Tool

The first tool allows Claude to read document contents by providing a document ID:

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

The tool definition includes:

- A clear name that describes the action
- A description explaining what the tool does
- Typed parameters with field descriptions
- Error handling for invalid document IDs

## Implementing the Edit Tool

The second tool performs simple find-and-replace operations on document content:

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

## Key Implementation Details

When defining tools with the MCP SDK, remember these important points:

- Import `Field` from pydantic to add parameter descriptions
- Use type hints to specify parameter types
- Include error handling for edge cases
- Write clear, descriptive tool names and descriptions
- The SDK automatically converts your function signature into the proper JSON schema

The MCP Python SDK dramatically reduces the complexity of creating tools compared to manually writing JSON schemas. What used to require dozens of lines of schema definition now takes just a few lines of decorated Python functions.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/596c0f4f77c71785a1bb.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Let's start to make an MCP server for our CLI chatbot. As you saw, the CLI itself already works, and we can already chat with Claude, but there's no additional functionality around the MCP server tied to it just yet. So we're gonna work on adding in this MCP server that is gonna have two tools in it for right now. It is gonna have one tool to read a document and one tool to update the contents of a document. The implementation of the server is gonna be placed into the MCP server.py file inside of the root project directory. Inside of here, I've already gone through a little bit of work to set up a basic MCP server. And then I defined a collection of documents

**00:36** — that are going to exist only in memory. And then finally, I put together some different to-do items. So these are different tasks that you and I are gonna complete inside of this file. For right now, as I just mentioned, we're gonna be working only on these first two items, writing out two tools. Now we have authored tools in the past, and we saw that, well, there's a lot of syntax there. There's those big JSON schemas, but I got good news for you here. In this project, we're making use of the official MCP Python SDK. So that's what this MCP packages that we're making use inside of here. This MCP package is going to create our MCP server for us

**01:13** — with just one line of code, like what you see right there. This SDK also makes it really easy to define tools. To define a tool, all we have to do is write out what you see on the right-hand side over here. This will make a tool named Add integers with this description and two arguments that are going to be required to be passed into it. Once we write out a tool definition like this, behind the scenes, MCP is gonna generate a tool JSON schema for us, which we can then take and then pass off to bedrock. So right away, as you can see, it starts to get a lot easier to do some basic things like define tools. Now, as I mentioned, our first task is going to be

**01:50** — to implement these two different tools. So let's go back over to our MCP server.py file right away, and we're gonna start to implement the first tool of reading a document. So the only goal here is to take in the name of some document and return the contents of it. All of our documents are already placed inside of this docs dictionary. The keys are the IDs or essentially names of a document and the value is a document's contents. So our tool is really simple. We're gonna take in one of these strings, look at the appropriate value inside this docs dictionary and then return it. That's all we need to do. So to implement this, I'm gonna find the first to do

**02:27** — and right underneath it, I'm going to define a new tool by writing out @mcp.tool. I'm going to give this tool a name of read doc contents and a description of read the contents of a document and return it as a string. And remember, in a perfect world, we put in a really fleshed out description right here to make sure it's super clear to Claude exactly when to use this tool. But right now, just as usual to save a little bit of time and keep you from having to type out a bunch of text here, I'm just gonna leave in a very simple description. Then I will define my actual tool function.

**03:03** — So this is the function to run whenever we decide to run this tool. I will call it read document. It's going to take in a argument of doc ID that is going to be a string. I'm going to set that to a field with a description of ID of the document to read. And then we need to make sure that we import this field class at the top. So I'm going to go up to the top and add an import from pydantic import field. Then back down here, inside of the function body,

**03:39** — I'm gonna put in my actual implementation. So the first thing I'm going to do is just make sure I handle the case in which Claude asks for a document that doesn't actually exist. So I'll say if doc ID not in docs, so in other words, if the provided document ID is not found as a key inside of this dictionary, then I'm going to raise a value error with a F string of doc with ID, doc ID not found. And then if we get past that check, I'll go ahead and return the actual document. So I'll return docs at doc ID. And that's it, that's all it takes to define a tool.

**04:16** — So we've specified the name of the tool, its description, the argument that is expected, its type and a description for that argument as well. All these different decorators and field types and whatnot are all gonna be taken together by this Python MCP SDK and it's going to generate a JSON schema for us. Now that we've implemented this first tool, I'm going to remove the to-do right there and then we will implement our other tool, the one to edit a document. So we're going to repeat the exact same process. I'll say MCP.tool, I'll give it a name of edit document

**04:52** — with a description of edit a document by replacing a string in the document's context or semi-content with a new string. Then for the implementation, I'll call this function edit doc, actually we'll be consistent called edit document. And then we're going to take in a couple of different arguments here, first is going to be a document ID and then a old string to find and then a new string to replace the old string with. So let's write this all out, we're going to have a doc ID that will be a string with a description of ID

**05:31** — of the document that will be edited. Old string will be a string with a description of the text to replace, must match exactly including white space. And then our new string, the new text to insert in place of the old text. So our document editing here is just a very simple find and replace, that's it. Once again inside of here, I'm going to make sure

**06:10** — that Claude is asking for a document that actually exists. So if doc ID not in docs, raise value error with a f string of doc with ID not found. And then if we do find the correct document, here's how we will do our edit, we'll say docs at doc ID is docs at doc ID, replace old string with the new string. And that's it. All right, so just like that, we have put together two tool implementations really, really quickly. I can't repeat it enough.

**06:46** — The finding tools with this MCP Python SDK is a lot easier than writing out the schema definition manually. Now that we've got both tools put together, I'm going to delete the to-do right there. Okay, so this is a good start. We have put together our MCP server and we've implemented two tools inside of it.

[← Precedente](063-project-setup.md) · [Successiva →](065-the-server-inspector.md)
