# The server inspector

[← Indice del corso](../README.md)

**Sezione:** Model Context Protocol · **Lezione 65 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276796) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When building MCP servers, you need a way to test your functionality without connecting to a full application. The Python MCP SDK includes a built-in browser-based inspector that lets you debug and test your server in real-time.

## Starting the Inspector

First, make sure your Python environment is activated (check your project's README for the exact command). Then run the inspector with:

```
mcp dev mcp_server.py
```

This starts a development server and gives you a local URL (typically on port 6277) to access the inspector in your browser.

## Using the Inspector Interface

The MCP inspector is actively being developed, so the interface may look different by the time you use it. However, the core functionality remains consistent.

![](../../_assets/image/4e053c7d6678ce3c642b.png)

When you first open the inspector, you'll see a "Connect" button on the left side. Click this to start your MCP server and load your tools.

## Testing Your Tools

Once connected, look for a navigation bar with sections like Resources, Prompts, and Tools. Click on the Tools section to see your available tools.

Click "List Tools" to see all the tools your server provides. When you select a specific tool, the right panel updates to show a form where you can test that tool.

## Running Tool Tests

For example, to test a document reading tool:

- Select the `read_doc_contents` tool
- Enter a document ID (like "deposition.md")
- Click "Run Tool"

The inspector will execute your tool and show the results, including success status and any returned data.

![](../../_assets/image/163b01e97a086ba5ad7e.png)

## Testing Document Editing

You can also test more complex tools like document editing:

- Switch to the `edit_document` tool
- Fill in the document ID, old text to replace, and new text
- Run the tool to see if it succeeds
- Use the read tool again to verify the changes were applied

![](../../_assets/image/9051902bd14b87a76624.png)

## Development Workflow

The inspector shows a history of your tool calls on the left side, making it easy to track what you've tested and repeat previous operations. This creates an efficient development loop where you can:

- Make changes to your server code
- Restart the inspector
- Test your tools immediately
- Verify the results

This inspector tool becomes essential as you build more complex MCP servers. It eliminates the need to wire up your server to a full application just to test basic functionality, making development much faster and more reliable.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/f112d67972a3000e2bab.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — We have put together some functionality inside of our MCP server, but we have no idea if it works. So it'd be really great if we could test this out somehow. It turns out that by using this Python SDK, we automatically get access to an in browser debugger so we can make sure that this server is working as expected. Let me show you how to use it really quickly. Back inside my terminal, I want to make sure that I have my Python environment activated. Remember the read me document goes into detail on the exact command to run to make sure that you have activated that environment. Once you are sure that it is activated, we'll run MCP,

**00:35** — dev, and then the name of the file that contains our server. In this case, it is MCP server.py. Once I run that, I'll then be told that I have a server listening on port 6277 and I'll be given a direct address to actually access it. I'm going to open up that address inside my browser. And once you go there, you'll see something that looks like this. This is the MCP inspector. Now, right away, there's something important I want you to understand here. This inspector is in active development. So by the time you are watching this video, what you see on the screen right now might be very, very different than what I am showing.

**01:10** — Nonetheless, it's probably still going to have some very similar functionality. On the left hand side, you'll see a connect button that is going to start up your MCP server. So that file that we just edited, I'm going to click on connect, and then right away, we'll see a couple of different things on the screen up here. I first want you to notice the top menu bar up here. It lists out resources, prompts, tools, and some other stuff. Again, the UI might change by the time you watch this video. So if you do not see this menu bar up here, all we are really looking for here is some tools section. Once I click on tools, I will click on list tools, and we'll see the name of the tools that we just put

**01:48** — together. If I click on one, the right hand panel is then going to change. And I can use this panel over here to manually invoke one of my tools to make sure that it is working as expected. So this is how we can do some live development on our MCP server without actually having to wire it up to a real application. In order to use the read dot contents tool, all we have to do is put in a document ID. If I go back over to my editor and go up to the docs dictionary right here, I can copy one of these document IDs. So I will take out deposition.md. I will put it

**02:26** — in as the doc ID and then click on run tool. I should then see run tool of success with the contents of the document. That is it right there. I can verify it. It's the same exact string as what I see right there. We can use this same exact technique to test out the other tool as well. So I will change over to the edit document tool. Now I'll put in my document ID, my old string that I want to replace. How about we replace the word deposition actually about an easier word to type out about just this. That'll be a little bit easier. So my old string is this member that is going to be capital

**03:02** — sensitive. And I'm going to replace it with a report. And if I run the tool, I'll then be given a success. Remember that tool does not actually return the document's contents. It just edits the document. So now to verify that the edit was done correctly, I can go back over to the read doc contents tool, run that one again with the same document ID. And I should see a report deposition and then blah, blah, blah. All right, so as you can see, this MCP inspector allows us to very easily debug a MCP server that we are implementing without actually having to wire the server up to

**03:39** — an actual application. As you start building your own MCP servers, I expect you will be using this inspector tool quite a bit. And we'll probably use it a little bit more inside of this module, just to make sure that our server development is going along pretty well.

[← Precedente](064-defining-tools-with-mcp.md) · [Successiva →](066-implementing-a-client.md)
