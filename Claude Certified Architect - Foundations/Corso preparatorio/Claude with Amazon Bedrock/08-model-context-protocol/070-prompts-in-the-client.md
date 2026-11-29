# Prompts in the client

[← Indice del corso](../README.md)

**Sezione:** Model Context Protocol · **Lezione 70 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276795) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

The final step in building our MCP client is implementing prompt functionality. This allows us to list all available prompts from the server and retrieve specific prompts with variables interpolated into them.

## Implementing List Prompts

The `list_prompts` method is straightforward. We call the session's list prompts method and return the prompts:

```
async def list_prompts(self) -> list[types.Prompt]:
    result = await self.session().list_prompts()
    return result.prompts
```

## Getting Individual Prompts

The `get_prompt` method is more interesting because it handles argument interpolation. When we request a specific prompt, we pass arguments that get injected into the prompt function. For example, if our server has a "format" prompt that expects a `doc_id` parameter, that value gets passed through and interpolated into the actual prompt text.

```
async def get_prompt(self, prompt_name, args: dict[str, str]):
    result = await self.session().get_prompt(prompt_name, args)
    return result.messages
```

The method returns messages that form a conversation ready to be fed directly into Claude.

## Testing Prompts in Action

When you run the client and type a forward slash, you'll see available prompts as commands. Selecting a prompt like "format" will prompt you to choose from available documents. The system then:

- Takes the prompt with the document ID interpolated
- Feeds it directly to Claude as a user message
- Claude receives both the instructions and the document ID
- Claude uses available tools to fetch the document content
- Claude responds with the reformatted result

![](../../_assets/image/8055bb0bed363a5cb3eb.png)

## How Prompts Work

Prompts define a set of user and assistant messages that can be used by the client. These prompts should be high quality, well-tested, and relevant to the overall purpose of your MCP server.

![](../../_assets/image/2be200148002d3e4505c.png)

The workflow is:

1. Write and evaluate a prompt relevant to your MCP server's purpose
2. Define the prompt inside your MCP server using the `@mcp.prompt` decorator
3. Your client can request that prompt at any time
4. When requesting the prompt, provide arguments that get passed as keyword arguments to the prompt function
5. The function uses those arguments to customize the prompt content

This system creates reusable, parameterized prompts that can be shared across different clients and use cases, making your MCP server more versatile and powerful.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/c5487c51b763291a5ef7.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Our last major task is to implement some functionality inside of our MCP client and allow us to list out all the different prompts that are defined inside the MCP server and also get a particular prompt with some variables interpolated into it. So let's first implement list prompts. I will delete the comment and replace it with a result is await self session list prompts and then I will return result.props and that's pretty much it. And then get prompt. Now, to be clear, when we get an individual prompt, we're going to be given some number of arguments. These arguments will eventually show up inside of our prompt function.

**00:38** — So for example, inside a format document right here, we expect to receive a document ID. Inside of this our dictionary, the expectation is that there will be a document ID key and that will be passed in to the appropriate function over here and then we will get that value interpolated into the prompt itself. So inside of the get prompt function, I will get a result from self session, get prompt. I'm going to pass in the prompt name. That's the name of the prompt I want to retrieve and then I'll pass in the arguments and then I will return result.messages. So those are the messages coming back.

**01:15** — They form some kind of conversation that we want to feed directly into Claude. And that's it. That's all we have to do for our client. So now we can test this out inside of the CLI itself. I'll flip back over, run the project again. And now if I put in a slash right here, I'll see that I can access this format command. Now format is really just the name of the prompt that we're going to invoke. So if I select that and then hit space, I'll then be asked to select one of the different documents. You'll go with plan.MD, I'll hit enter and then we're taking that entire prompt, really just that single user message and feeding it

**01:53** — directly into Claude. So Claude now has the instructions to go and reformat a document into Markdown syntax. And it has also been given the ID of the document that we want to reformat. So the first thing it needs to do here is go and fetch that document 's contents. And it will do so by using the get document tool. And then finally, Claude is going to respond with the Markdown version of this document. So here is the document with a bunch of Markdown syntax inside of it. All right, since it looked like this worked as fine, let's do a quick recap on prompts and make sure we understand what they are all about. We begin by writing out and evaluating a prompt that has some relevancy

**02:30** — to our MCP server's purpose. In our case, we were making a document server. So having some functionality or something about rewriting a document in a different style, I think it kind of makes sense. Once we have put our prompt together, we'll define a Sonnet inside the MCP server and then our client can ask for that prompt at any point in time. When we ask for the prompt, we will put in some number of arguments that will be provided to this prompting function right here as keyword arguments. And then our function can make use of those keyword arguments inside the prompt itself.

[← Precedente](069-defining-prompts.md) · [Successiva →](071-mcp-review.md)
