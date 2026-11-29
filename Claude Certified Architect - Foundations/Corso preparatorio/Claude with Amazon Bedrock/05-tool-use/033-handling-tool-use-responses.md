# Handling tool use responses

[← Indice del corso](../README.md)

**Sezione:** Tool use · **Lezione 33 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276764) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When Claude decides to use a tool, it returns a special response structure that requires careful handling. Understanding this response format and implementing proper conversation management is crucial for building robust tool-enabled applications.

## Tool Choice Configuration

Before diving into responses, it's worth understanding how to control when Claude uses tools. The `toolChoice` parameter gives you three options:

![](../../_assets/image/2b1254223e47d605a630.png)

- **auto** - Claude decides whether to use a tool (default behavior)
- **any** - Claude must use a tool but can choose which one
- **specific tool** - Force Claude to use a particular tool by name

The third option is especially useful for testing when you want to ensure Claude calls a specific function.

## Multi-Part Message Structure

When Claude wants to use a tool, it returns an assistant message with multiple content parts instead of just text:

![](../../_assets/image/fa62613f8cb1dbebdd53.png)

The response contains two parts:

- **Text Part** - Human-readable explanation like "I can help you find out the current time. Let me find that information for you"
- **ToolUse Part** - Structured data telling you which tool to run and with what arguments

## Understanding the ToolUse Part

The ToolUse part contains three key pieces of information:

![](../../_assets/image/b42087e8990c457da3e5.png)

- **toolUseId** - A unique identifier you'll need when sending back the tool result
- **name** - The exact tool name from your JSON schema that Claude wants to call
- **input** - A dictionary of arguments Claude wants to pass to your tool function

## Conversation Flow with Tools

Tool usage follows a specific conversation pattern that requires maintaining complete message history:

![](../../_assets/image/46472d641394e0c2732a.png)

When you receive a tool use request, you need to:

1. Extract the tool information from the ToolUse part
2. Run your actual tool function
3. Send back a ToolResult message along with the complete conversation history
4. Include the original user message and the assistant's tool use message in your next request

## Updating Helper Functions

To handle multi-part messages properly, you'll need to update your message handling functions. Here's how to make your functions flexible enough to handle both simple text and complex multi-part content:

```
def add_user_message(messages, content):
    if isinstance(content, str):
        user_message = {"role": "user", "content": [{"text": content}]}
    else:
        user_message = {"role": "user", "content": content}
    messages.append(user_message)

def add_assistant_message(messages, content):
    if isinstance(content, str):
        assistant_message = {"role": "assistant", "content": [{"text": content}]}
    else:
        assistant_message = {"role": "assistant", "content": content}
    messages.append(assistant_message)
```

You'll also want to update your chat function to return both the text and the full parts list:

```
def chat(messages, system=None, temperature=1.0, stop_sequences=[], tools=None):
    # ... existing setup code ...
    
    response = client.converse(**params)
    
    text = response["output"]["message"]["content"][0]["text"]
    parts = response["output"]["message"]["content"]
    
    return text, parts
```

## Checking the Stop Reason

Always check the `stopReason` field in Claude's response. When it equals `"tool_use"`, you know Claude wants to call a tool rather than just providing a text response. This is your signal to extract the tool information and execute the requested function.

With these patterns in place, you're ready to handle Claude's tool use requests and maintain proper conversation flow throughout multi-turn tool interactions.

## Copertura del video

Il player non espone una traccia di sottotitoli. La scheda testuale del corso è conservata sopra; il parlato e le dimostrazioni esclusivamente visive non sono trascritti. Consultare il video nella lezione originale.

[← Precedente](032-json-schema-for-tools.md) · [Successiva →](034-running-tool-functions.md)
