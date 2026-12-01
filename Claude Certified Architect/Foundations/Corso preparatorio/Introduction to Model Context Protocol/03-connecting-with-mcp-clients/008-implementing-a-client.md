# Implementing a client

[← Indice del corso](../README.md)

**Sezione:** Connecting with MCP clients · **Lezione 8 di 14**

[Lezione originale](https://anthropic-partners.skilljar.com/introduction-to-model-context-protocol/296696) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Now that we have our MCP server working, it's time to build the client side. The client is what allows our application code to communicate with the MCP server and access its functionality.

## Understanding the Client Architecture

In most real-world projects, you'll either implement an MCP client or an MCP server - not both. We're building both in this project just so you can see how they work together.

![](../../_assets/image/bd421f760d8766c133ca.png)

The MCP client consists of two main components:

- **MCP Client** - A custom class we create to make using the session easier
- **Client Session** - The actual connection to the server (part of the MCP Python SDK)

![](../../_assets/image/6bd18622e0b1ed912831.png)

The client session requires careful resource management - we need to properly clean up connections when we're done. That's why we wrap it in our own class that handles all the cleanup automatically.

## How the Client Fits Into Our Application

Remember our application flow diagram? The client is what enables our code to interact with the MCP server at two key points:

![](../../_assets/image/116e105103c58544d12a.png)

Our CLI code uses the client to:

- Get a list of available tools to send to Claude
- Execute tools when Claude requests them

## Implementing Core Client Functions

We need to implement two essential functions: `list_tools()` and `call_tool()`.

### List Tools Function

This function gets all available tools from the MCP server:

```
async def list_tools(self) -> list[types.Tool]:
    result = await self.session().list_tools()
    return result.tools
```

It's straightforward - we access our session (the connection to the server), call the built-in `list_tools()` method, and return the tools from the result.

### Call Tool Function

This function executes a specific tool on the server:

```
async def call_tool(
    self, tool_name: str, tool_input: dict
) -> types.CallToolResult | None:
    return await self.session().call_tool(tool_name, tool_input)
```

We pass the tool name and input parameters (provided by Claude) to the server and return the result.

## Testing the Client

The client file includes a simple test harness at the bottom. You can run it directly to verify everything works:

```
uv run mcp_client.py
```

This will connect to your MCP server and print out the available tools. You should see output showing your tool definitions, including descriptions and input schemas.

## Putting It All Together

Once the client functions are implemented, you can test the complete flow by running your main application:

```
uv run main.py
```

Try asking: "What is the contents of the report.pdf document?"

Here's what happens behind the scenes:

1. Your application uses the client to get available tools
2. These tools are sent to Claude along with your question
3. Claude decides to use the read_doc_contents tool
4. Your application uses the client to execute that tool
5. The result is returned to Claude, who then responds to you

The client acts as the bridge between your application logic and the MCP server's functionality, making it easy to integrate powerful tools into your AI workflows.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/64d8b6606ae0eed97327.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Now that our server is in a good place, we're going to shift gears a little bit and start working on our MCP client. The client can be found inside the MCP client.py file inside the root project directory. Now before we do anything inside this file, I just want to give you a very quick reminder here. Remember what I told you about earlier. Usually in a typical project, we are either making use of a client or we are implementing a server. It's just in this one particular project that we are working on that we are doing both. Again, just so you can see both sides of the puzzle. Now the MCP client itself inside of this file is consisting of a single class. You'll notice there is a lot of code inside of here and it doesn't look quite as

**00:36** — pretty as some of the code we just wrote out inside of the server. So let me tell you exactly what's going on inside this file and exactly why it is so large. Okay, so inside this file, we are making the MCP client class. This class is going to wrap up something called a client session. The client session is the actual connection to our MCP server. This client session is a part of the MCP Python SDK. So again, this session is what gives us this connection to the outside server. The session itself requires a little bit of resource cleanup. In other words, whenever we close down our program or decide that we don't need the server anymore, we have to go through a little bit of

**01:12** — a cleanup process. And I have already written out a lot of that cleanup code inside of the MCP client class. So that's really why this class exists at all, just to make that cleanup a little bit easier. You can see some of that cleanup code inside of the Connect function and down a little bit lower. at the cleanup, async enter, and async exit functions as well. So it's very common practice to not just make use of this client session directly, instead very common to wrap it up inside of a larger class that's going to manage some of this different resource stuff for you. The next thing I want to clarify is why this client exists

**01:49** — at all. So in other words, what is the client really doing for us here? Well, remember, this full that we looked at a little bit ago. So we had our code right here. And at certain points in time, we needed, say, a list of tools to send off to Claude. And then later on after that, we also needed to run a tool that was requested by Claude. In order to reach out to our MCP server and get this list of tools or to run a tool, that's where we are making use of the MCP client. So we can imagine that this client is exposing some functionality that belongs to the server to the rest of our codebase. So inside of our codebase, inside this project, specifically inside

**02:25** — of the core directory, there is a lot of code already inside there that I put together that is making use of this class. So there is some other code that's going to call Some of the different functions you see inside of here, like list tools, call tool, list prompts, get prompt, and so on. For right now, in this video, we're going to focus on implementing two functions, list tools and call tool. So as you just saw in the diagram, we looked at a moment ago, these two functions are going to be used in different parts of our code base to get a list of tools to provide off to Claude, and then eventually call a tool whenever Claude requests to call a tool. Implementing these two functions is going to be really simple and straightforward. So let me show you how we're going

**03:01** — to do it. We'll first begin with list tools. I'm going to remove the two do inside there and replace it with result is awaitself.session. I'm going to call that like a function list underscore tools. And then I will return result dot tools. And that's it. So this is going to get access to our session, which is our actual connection to the MCP server. It's going to call a built-in function to get a definition or a list of all the different tools that are implemented by that server. I'm going to get back result and then just return the tools and that's it. Then we can implement call

**03:36** — tool right here in a very similar fashion. So this will be return a waitself.session, call tool, tool name, and tool input. Once again, getting access to the session, that is our connection to the server, and I'm going to attempt to call a very specific tool, the name the tool we passed in, along with the input parameters or input arguments to it, that were provided by Claude. Now, at this point in time, I would like to test out these two functions really quickly. To do so, we're going to go down to the bottom of this file, where I put together a very small testing harness for us. So down here, you'll notice I put together this

**04:14** — testing block, so we can run this MCP client.py file directly. And if we do so, we're going to form a connection to our MCP server, and then we can just run some commands against it and just see what we get back. Notice that in your version of the code, there's a comment in there about changing the command and args right here in case you are not making use of Uvicorn. So if you're not using Uvicorn, make sure you take a look at that comment. Inside of this with block, I'm going to add in a little bit of testing code. So I'll say result is await underscore client list tools. And then I'm going to just print out the result that we get

**04:50** — back. So this should start up a copy of our MCP server, then attempt to get a list of all the different tools that are defined by it, and then just print out the result. To test this out, I will flip back over to my terminal and do a uvicorn run, MCP underscore client.py. And as usual, if you are not making use of uvicorn, you'll just do a Python MCP client.py. Okay, so I'll run that, and there is our list of tool definitions. So I can see inside of here that I have the read.contents tool, which we put together a little bit ago, and our edit

**05:27** — document tool as well. Each one has a description and an input schema as well. So this is our tool definition, which will eventually be passed off to Claude. Now before we move on, there's one other thing I want to test. Remember, we just implemented the function that's going to allow us to list out some tools and pass them off to Claude and the function that's going to allow us to call a tool that is implemented by the MCP server and then pass the result off to Claude as well. I have already implemented the code that is going to call list tools and call tool for us somewhere else inside this project. So now that we have added in this functionality, now that we have defined

**06:03** — these tools and the ability to call a particular tool, we can now run our CLI again and attempt to get Claude to make use of these tools. In other words, we can ask Claude to inspect the contents of some particular document and even edit a document. So let me show you how we do that. Inside of my MCP server, I just want to give you a reminder that there is a document with a ID of report.pdf, and it has some texture of something like a 20 meter condenser tower. I'm going to go back over to my terminal, and I'm going to run my project with a uvicorn run main.py.

**06:39** — And then I'm going to ask Claude what is the contents of the report.pdf document. And make sure you put in exactly report.pdf here. And when we run this, we're sending off along with the request our list of tools. Claude is going to decide to use the read document tool. And it's going to get the contents of the document. And then we will see that yes, Claude was able to get the contents of that document. We are told that the report is something about a 20 meter condenser tower. All right, so at this point, we have added in some functionality around our client. Remember, the client is what allows us to access some functionality that is implemented inside

**07:16** — of the MCP server. At this point in time, we have been able to list out some tools that are created by the server and execute a tool that has been implemented by the server.

[← Precedente](../02-hands-on-with-mcp-servers/007-course-satisfaction-survey.md) · [Successiva →](009-defining-resources.md)
