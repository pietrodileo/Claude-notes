# Using multiple tools

[← Indice del corso](../README.md)

**Sezione:** Tool use with Claude · **Lezione 40 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289185) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Adding multiple tools to your Claude implementation becomes straightforward once you have the core tool-handling infrastructure in place. This tutorial shows how to integrate additional tools by following a simple pattern.

![](../../_assets/image/0d719ffacf3b150b6eb9.png)

## The Tools We're Adding

We need three main capabilities for our reminder system:

- **Get current date time** - Claude needs to know the current date and time
- **Add duration to date time** - Claude isn't perfect with date time addition
- **Set a reminder** - Need a way to set a reminder

The good news is that most of the implementation work is already done. The `add_duration_to_datetime` function handles various time units (seconds, minutes, hours, days, weeks, months) and returns properly formatted datetime strings.

![](../../_assets/image/7e073f77a846eee1a839.png)

The `set_reminder` function is a simple placeholder that prints out confirmation details rather than actually setting system reminders.

## Adding Tools to the Conversation

The process follows the same pattern we established earlier. First, update the `run_conversation` function to include the new tool schemas:

```
response = chat(messages, tools=[
    get_current_datetime_schema,
    add_duration_to_datetime_schema,
    set_reminder_schema
])
```

![](../../_assets/image/7b7fcb62acd2bd7cc0df.png)

This tells Claude about all available tools it can use during the conversation.

## Handling Tool Execution

Next, update the `run_tool` function to handle the new tool calls:

```
def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    elif tool_name == "add_duration_to_datetime":
        return add_duration_to_datetime(**tool_input)
    elif tool_name == "set_reminder":
        return set_reminder(**tool_input)
```

![](../../_assets/image/3dbdfbbda88a9ffa1f62.png)

The pattern is consistent: check the tool name, call the corresponding function with the provided input, and return the result.

## Testing Multiple Tool Usage

Let's test with a complex request that requires multiple tools: "Set a reminder for my doctors appointment. Its 177 days after Jan 1st, 2050."

This request forces Claude to:

1. Calculate the date 177 days after January 1st, 2050
2. Set a reminder for that calculated date

![](../../_assets/image/025553c4f6cafc9cc8ee.png)

Claude handles this by first explaining what it needs to do, then using the `add_duration_to_datetime` tool to calculate June 27, 2050, and finally calling `set_reminder` with the correct date.

## Understanding the Message Flow

Looking at the conversation history reveals how Claude manages multiple tools in a single response. The assistant message contains both a text block explaining the process and a tool use block for the first calculation.

![](../../_assets/image/7bf6ca9e8be3fba55b6d.png)

After receiving the tool result, Claude continues with another message containing both text and another tool use block for setting the reminder. This demonstrates how Claude can chain multiple tool calls together to complete complex tasks.

## Key Takeaways

Once you have the basic tool infrastructure set up, adding new tools follows a simple three-step process:

- Add the tool schema to the tools list in `run_conversation`
- Add a case for the new tool in the `run_tool` function
- Implement the actual tool function

The framework handles all the message passing, tool result formatting, and conversation flow automatically. This makes it easy to build sophisticated AI assistants that can perform multiple related tasks in sequence.

#### Downloads

- [001_tools_009.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289185)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/393409990deceb6024fc.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — The last thing we need to do is add in the Add Duration to DateTime tool and the Set Reminder tool. This is going to be a little bit anti-climactic because last video was rather challenging. This one is going to be really easy, short and straightforward. Turns out I've already put together a lot of the code that we need for this inside of the Tools and Schemas cell. You'll find that I've already got an implementation of add\_duration\_to\_datetime, but together inside of here. And if you scroll down, you'll see I've also got our set\_reminder function put together. Now set\_reminder doesn't actually set a reminder or anything like that. It's just going to print out a statement that says, hey, we set a reminder at this time with some given content.

**00:35** — I've also provided us a add\_duration\_to\_datetime schema and a set\_reminder schema. So all we really need to do is pass these two schemas into Claude, and we also need to make sure that if Claude ever asks to use either tool, we call the appropriate tool function. So let's get to it. Should be pretty straightforward. First off, I'm going to find the run\_conversation function. Inside of here, I'm going to find the list of tools, and I'm going to add into it, add\_duration\_to\_datetime, schema and the set\_reminder schema as well. So now Claude is aware of the existence of these two other tools. Next, all I have to do is go up a little bit here to

**01:14** — the run\_tool function. So this is the function where we're going to get a tool name and some arguments. All we have to do is find the appropriate tool function call, call it, and return result. So adding into the thing is really easy. Let's add in an if case. So check and see if the tool name is add\_duration\_to\_datetime. And if it is, we'll return a call to add\_duration\_to\_datetime and \*\*tool\_input. I'll then repeat that for the other tool. So the tool name is set\_reminder, return set\_reminder with \*\*tool\_input.

**01:51** — And that's it. So as soon as you put together this run\_tool function and the run\_conversation function, after that initial difficulty, everything around tool use starts to become really easy and straightforward, because adding in additional tools is super simple. Just update run\_tool, add in a tool schema, add in an implementation for the actual tool function itself, and that's it. You're all done. So now let's test this out. I'm going to make sure I rerun that cell. I'm going to rerun run\_conversation. And then down here at the very bottom, let's update our

**02:28** — query. I'm going to ask Claude to set a reminder. And I'm going to say that the reminder needs to be set 177 days after January 1st, 2050. This is definitely going to result in more than one tool call. Claude is going to first have to add\_duration\_to\_datetime, and then set a reminder after that. Let's then run this and see how it does. Claude initially tells us that it needs to figure out 177 days after January 1st. Once it figures that out, it's then going to attempt to set the reminder. Then we see a log statement right here. This log statement is coming from the set\_reminder function. Remember, set\_reminder doesn't actually do anything, it just prints out the arguments that it's given. And then finally, we get a response from Claude

**03:04** — telling us that our appointment has been set on the correct date of Monday, June 27th of 2050. We can also go down to the message conversation history. So once again, we've got the user message, the assistant right here that has a text block. And in addition to the text block, once again, a tool use block. So yet again, we're seeing an example here of a message with multiple different blocks inside of it. We then respond with the tool results. We then get some follow up. And from there, I think you understand the process. All right, so that's it. We have wired in multiple different tools to our notebook. Excellent progress.

[← Precedente](039-implementing-multiple-turns.md) · [Successiva →](041-the-batch-tool.md)
