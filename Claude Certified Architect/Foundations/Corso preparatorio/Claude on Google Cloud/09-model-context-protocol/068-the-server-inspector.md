# The server inspector

[← Indice del corso](../README.md)

**Sezione:** Model Context Protocol · **Lezione 68 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289207) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When building MCP servers, you need a way to test your functionality without connecting to a full application. The Python MCP SDK includes a built-in browser-based inspector that lets you debug and test your server in real-time.

## Starting the Inspector

First, make sure your Python environment is activated (check your project's README for the exact command). Then run the inspector with:

```
mcp dev mcp_server.py
```

This starts a development server and gives you a local URL (typically on port 6277) to access the inspector in your browser.

![](../../_assets/image/7efcf4bf0298676fb5a8.png)

## Using the Inspector Interface

The MCP inspector is actively being developed, so the interface may look different when you use it. However, the core functionality remains consistent.

![](../../_assets/image/4e053c7d6678ce3c642b.png)

After clicking "Connect" to start your MCP server, you'll see a navigation bar with sections for:

- Resources
- Prompts
- Tools
- Other server capabilities

## Testing Your Tools

The Tools section is where you'll spend most of your debugging time. Click "List Tools" to see all the tools your server provides.

![](../../_assets/image/be81d5d02c0d32d21e00.png)

When you select a tool, the right panel shows its details and provides input fields for testing. For example, to test the `read_doc_contents` tool:

1. Select the tool from the list
2. Enter a document ID (like "deposition.md")
3. Click "Run Tool"
4. Check the results for success and expected output

![](../../_assets/image/9ef3af8b31677b0b9ac8.png)

## Testing Tool Interactions

You can test multiple tools in sequence to verify they work together correctly. For instance, after using the `edit_document` tool to modify content:

![](../../_assets/image/9051902bd14b87a76624.png)

Run the `read_doc_contents` tool again with the same document ID to confirm your changes were applied:

![](../../_assets/image/163b01e97a086ba5ad7e.png)

## Development Workflow

The inspector creates an efficient development loop:

- Make changes to your MCP server code
- Test individual tools with various inputs
- Verify tool interactions work as expected
- Debug issues without needing a full application setup

This browser-based testing environment is essential for MCP server development. It saves time by letting you catch issues early and verify functionality before integrating with Claude or other applications.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/8ae854bffdde15f74fdd.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — We have put together some functionality inside of our MCP server, but we have no idea if it works, so it'd be really great if we could test this out somehow. It turns out that by using this Python SDK, we automatically get access to an in-browser debugger, so we can make sure that this server is working as expected. Let me show you how to use it really quickly. Back inside my terminal, I went to make sure that I have my Python environment activated. Remember, the ReadMe document goes into detail on the exact command to run to make sure that you have activated that environment. Once you are sure that it is activated, we'll run MCP,

**00:35** — Dev, and then the name of the file that contains our server. In this case, it is MCPServer.py. Once I run that, I'll then be told that I have a server listening on port 6277, and I'll be given a direct address to actually access it. I'm going to open up that address inside my browser. And once you go there, you'll see something that looks like this. This is the MCP Inspector. Now right away, there's something important I want you to understand here. This inspector is in active development. So by the time you are watching this video, what you see on the screen right now might be very, very different than what I am showing. Nonetheless,

**01:11** — it's probably still going to have some very similar functionality. On the left-hand side, you'll see a Connect button. That is going to start up your MCP server, so that file that we just edited. I'm going to click on Connect, and then right away, we'll see a couple of different things on the screen appear. I first want you to notice the top menu bar up here. It lists out resources, prompts, tools, and some other stuff. Again, the UI might change by the time you watch this video, so if you do not see this menu bar up here, all we are really looking for here is some Tools section. Once I click on Tools, I will click on List Tools,

**01:46** — and I'll see the name of the tools that we just put together. If I click on one, the right-hand panel is then going to change. And I can use this panel over here to manually invoke one of my tools to make sure that it is working as expected. So this is how we can do some live development on our MCP server without actually having to wire it up to a real application. In order to use the Read.Contents tool, all we have to do is put in a document ID. If I go back over to my editor and go up to the docs dictionary right here, I can copy one of these document IDs so I

**02:22** — will take out deposition.md. I will put it in as the doc ID and then click on run tool. I should then see run tool of success with the contents of the document. And that is it right there. I can verify it. So same exact string is what I see right there. We can use this same exact technique to test out the other tool as well. So I will change over to the edit document tool. Now I'll put in my document ID. My old string that I want to replace, how about replace the word deposition? Actually, I have an easier word to type out. How about just this? That'll be a little bit easier.

**02:58** — So my old string is this. Remember, that is going to be a capital sensitive, and I'm going to replace it with a report. And if I run the tool, I'll then be given a success. Remember, that tool does not actually return the document's contents. It just edits the document. So now to verify that the edit was done correctly, I can go back over to the redock contents tool, run that one again with the same document ID, and I should see a report deposition, and then blah, blah, blah. All right, so as you can see, this MCP inspector allows us to very easily debug a MCP

**03:35** — server that we are implementing without actually having to wire the server up to an actual application. As you start building your own MCP servers, I expect you'll be using this inspector tool quite a bit. And we'll probably use it a little bit more inside of this module, just to make sure that our server development is going along pretty well.

[← Precedente](067-defining-tools-with-mcp.md) · [Successiva →](069-implementing-a-client.md)
