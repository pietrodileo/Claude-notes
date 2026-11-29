# Prompts in the client

[← Indice del corso](../README.md)

**Sezione:** Model Context Protocol · **Lezione 73 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289209) · Fonte acquisita il 29 novembre 2026.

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

The `get_prompt` method is more interesting because it handles argument interpolation. When we request a specific prompt, we pass arguments that get injected into the prompt function. For example, if our server has a "format" prompt that expects a `doc_id` parameter, we provide that value in the arguments dictionary:

```
async def get_prompt(self, prompt_name, args: dict[str, str]):
    result = await self.session().get_prompt(prompt_name, args)
    return result.messages
```

The method returns messages that form a conversation ready to be fed directly into Claude.

## How Prompt Arguments Work

When you define a prompt function in your MCP server, any parameters become available as interpolation variables. The arguments dictionary you pass to `get_prompt` provides values for these parameters. The server then generates the complete prompt with your values substituted in the appropriate places.

![](../../_assets/image/564d16dc10392edcd263.png)

## Testing the Implementation

Once implemented, you can test prompts through the CLI. When you type a forward slash, available prompts appear as commands. Selecting a prompt like "format" will prompt you to choose values for any required arguments (like selecting a document to format). The system then:

1. Retrieves the prompt with your arguments interpolated
2. Sends the complete prompt to Claude
3. Claude executes any necessary tool calls to fulfill the request
4. Returns the formatted result

![](../../_assets/image/2be200148002d3e4505c.png)

## Prompts in Practice

Prompts define reusable sets of user and assistant messages that clients can invoke. They should be high-quality, well-tested, and relevant to your MCP server's purpose. Think of them as pre-built workflows that combine your server's tools and resources to accomplish specific tasks.

The prompt system creates a clean separation between the prompt logic (defined on the server) and the execution (handled by the client and Claude). This makes it easy to create sophisticated, multi-step workflows that users can trigger with simple commands.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/724b6825ae1e159e4c54.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Our last major task is to implement some functionality inside of our MCP client and allow us to list out all the different prompts that are defined inside the MCP server and also get a particular prompt with some variables interpolated into it. So let's first implement list prompts. I will delete the comment and replace it with a result is await, self, session, list prompts, and then I will return result dot prompts. And that's pretty much it. And then get prompt. Now to be clear, when we get a individual prompt, we're going to be given some number of arguments. These arguments will eventually show up inside

**00:37** — of our prompt function. So for example, inside a format document right here, we expect to receive a document ID. Inside of this args dictionary, the expectation is that there will be a document ID key. And that will be passed in to the appropriate function over here. And then we will get that value interpolated into the prompt itself. So inside the get prompt function, I will get a result from self session, get prompt. I'm going to pass in the prompt name. That's the name of the prompt I want to retrieve. And then I'll pass in the arguments. And then I will return result dot messages. So those are the messages coming

**01:14** — back. They form some kind of conversation that we want to feed directly into Claude. And that's it. That's all we have to do for our client. So now we can test this out inside of the CLI itself. I'll flip back over, run the project again. And now if I put in a slash right here, I'll see that I can access this format command. Now format is really just the name of the prompt that we're going to invoke. So if I select that and then hit space, I'll then be asked to select one of the different documents and you'll go with plan.md. I'll hit enter. And then we're taking that entire prompt, really just

**01:51** — that single user message, and feeding it directly into Claude. So Claude now has the instructions to go and reformat a document into Markdown syntax. And it has also been given the ID of the document that we want to reformat. So the first thing it needs to do here is go and fetch that document's contents. And it will do so by using the Git document tool. And then finally, Claude is going to respond with the markdown version of this document. So here is the document with a bunch of markdown syntax inside of it. All right, since it looked like this work just fine, let's do a quick recap on prompts and make sure we understand what they are all about. We begin by writing out an

**02:28** — evaluating a prompt that has some relevancy to our MCP server's purpose. In our case, we were making a document server. So having some functionality or something about rewriting a document in a different style, I think it kind of makes sense. Once we have put our prompt together, we'll define a prompt inside the MCP server. And then our client can ask for that prompt at any point in time. When we ask for the prompt, we will put in some number of arguments that will be provided to this prompting function right here as keyword arguments. And then our function can make use of those keyword arguments inside the prompt itself.

[← Precedente](072-defining-prompts.md) · [Successiva →](074-mcp-review.md)
