# Multi-Turn conversations with tools

[← Indice del corso](../README.md)

**Sezione:** Tool use · **Lezione 36 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276759) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Building multi-turn conversations with tool use requires handling different response types from Claude. When Claude responds, it might need to use a tool, or it might provide a direct answer. Your code needs to handle both scenarios gracefully.

## The Problem with Simple Tool Integration

If you just add tool results to every conversation, you'll run into issues. When Claude answers a simple question like "What is 1+1?", it doesn't need any tools. But if your code always tries to process tool results, you'll end up adding empty messages to your conversation history.

The solution is to check the `stop_reason` that comes back with every Claude response. This tells you why Claude stopped generating - whether it finished naturally or because it wants to use a tool.

## Stop Reasons

![](../../_assets/image/920e10d8e6d1fa6a2dac.png)

Claude can stop for several reasons:

- `"tool_use"` - The model wants to call a tool
- `"end_turn"` - Model finished generating its response
- `"max_tokens"` - Hit the output limit
- `"stop_sequence"` - Encountered a stop sequence you provided

## Improving the Chat Function

First, update your chat function to return more information. Instead of just returning text and parts separately, return a dictionary with everything you need:

```
def chat(messages, tools=None, system=None, **kwargs):
    # ... existing code ...
    
    return {
        "parts": parts,
        "stop_reason": response["stopReason"],
        "text": "\n".join([p["text"] for p in parts if "text" in p])
    }
```

This approach extracts all text content from the response parts, which is more robust than assuming the first part is always text.

## Building a Conversation Loop

Create a function that handles the full conversation flow:

```
def run_conversation(messages):
    while True:
        result = chat(messages, tools=[get_current_datetime_schema])
        
        add_assistant_message(messages, result["parts"])
        print(result["text"])
        
        if result["stop_reason"] != "tool_use":
            break
            
        tool_result_parts = run_tools(result["parts"])
        add_user_message(messages, tool_result_parts)
    
    return messages
```

This loop continues until Claude stops for a reason other than tool use. Each iteration:

1. Sends the current messages to Claude
2. Adds Claude's response to the message history
3. Checks if Claude wants to use a tool
4. If so, runs the tools and adds results back to the conversation
5. If not, exits the loop

## Testing the Implementation

This approach handles both tool-requiring and simple questions:

```
# Tool-requiring question
messages = []
add_user_message(messages, "What time is it?")
run_conversation(messages)

# Simple question  
messages = []
add_user_message(messages, "What is 1+1?")
run_conversation(messages)
```

For time questions, Claude will use the datetime tool. For math questions, it responds directly without any tool calls. The conversation loop adapts automatically based on Claude's stop reason.

This pattern scales well when you add more tools - the same loop handles any combination of tool use and direct responses, making your conversational AI more robust and natural.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/9ecacee7b5ea6b715ddf.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — The next thing I want to show you is how to have a long running conversation that includes tool use you'll notice that I collapsed the cell that has our run tools implementation just make things a little bit easier to read. Now as we saw at the end of last video right now everything works just fine, but I want you to notice what happens if I change the original query right here and if I instead say something like what is one plus one. So if I run that I will get back it responds really quickly. I'll then add in the result of running tools to messages and print out messages and let's see what happens. So in this scenario we got back a response from the assistant that

**00:36** — did not include any tool use requests. So we kind of erroneously added in this completely empty message right here. In order to have a long running conversation that includes tools what we should really do is take a look at the stop reason that comes back inside response. Remember whenever we get a response back from Claude it's going to include a stop reason we should really consider the stop reason in deciding whether or not we need to process any tool use requests. So let's do a little refactor here back inside of my notebook. I'm going to first do a little bit of code cleanup. I'm going to find the example conversation we had right here. I'm going to delete that cell

**01:12** — . I'm going to delete this example one right here and this one right here. Next up I'm going to go up to the very top where we have our helper functions defined inside of here we can find the chat function. Now remember we did refactor here just a little bit ago to always return text in parts but now I also want to return the stop reason. We could add in another multiple return element right here so I could just put in stop reason if we wanted to but that's starting to get a little bit challenging to work with. So I'm going to change the return structure of this chat function

**01:47** — just a little bit. First I'm going to delete text right there. I'm still going to keep parts and now I'm going to return a dictionary that is going to have the list of parts. I'm going to return a stop reason which will come from response stop reason with a capital R and then I will still return text and I'm going to do a little fix here on text at the same time. You see what we had previously we always tried to access the first part of a message and we always assumed it was a text part. That's not necessarily always going to be true. So to fix things up just a little bit I'm going to scan through the list of parts.

**02:24** — I'm going to find all the text parts and just join all the text together. So I'll put in a new line and I'm going to join on a comprehension with P text for P in parts if text in P like so. All right so now we are getting a list of parts we got the text and our stop reason. We could at this point kind of just return the entire response object but doing this pre processing just kind of a nice little thing to add in. Now I'm going to rerun that cell and now let me show you how we are going to use that improved chat function.

**03:00** — I'm going to add a new code block here at the bottom and inside of here we are going to make a new function that's going to handle a multi turn conversation for us that involves tool use. So I'm going to make a new function called run conversation. It's going to take in a list of messages and inside of here I'll do a while true and I'll say result will come from calling chat with the list of messages and my list of tools. Right now we only have one tool schema which is get current date time

**03:37** — schema. Then I'm going to add assistant message to messages with result parts . So that's where we are taking all those tool use parts and potentially text parts and adding them into our message history as an assistant message. I'm then going to print out whatever result text we got back just so we can kind of monitor the conversation. If the results stop reason is not equal to tool use. Then I'm going to break out of the while loop.

**04:14** — So in other words if we're not asking for a tool that means we must have hit some other reason to stop the conversation and we don't need to continue inside this while loop anymore. Otherwise if we continue that means that we must have a need to run some tools. So I'm going to get my tool result parts by calling run tools and pass in those parts and add that as a user message to messages. And that's it. So now whenever we run this function we'll pass in a

**04:50** — list of messages. We're going to get back a result. If we have need of calling any tools we will do so and continue inside of the while loop again until we finally get a response back that does not ask us to do any kind of tool use. At the very bottom here outside of the while loop I will return messages. So I'm going to run this and let's do a test down here. I'll ask what we need to make our list of messages first my mistake. I'll add a user message of what time is it and call run conversation

**05:29** — with the messages. So now let's test this and see how we're doing and we should see the conversation kind of progress as Claude figures out what is going on. Okay so there we go we've got first I can help you figure out the current time let me use a tool to figure out the current time for you . I then get the current time and then I see my entire log of messages right here and you can absolutely go through this and just verify that we have the correct ordering of messages. We've got our original user we've got the tool use request we've got the tool result being sent back to Claude and then a final assistant message coming back that does not ask for any tools.

**06:05** — So the nice thing about this approach is it should very easily also support questions that don't require required tool use at all. So if I ask what is one plus one we should just about immediately see a response back and yes there we go. Alright so this is excellent the last thing we really have to do to finish up this section is go through adding in multiple tools because right now we just have one just adds in the current time not super useful so we're going to add in those last little pieces in just a moment.

[← Precedente](035-sending-tool-results.md) · [Successiva →](037-adding-multiple-tools.md)
