# The text editor tool

[← Indice del corso](../README.md)

**Sezione:** Tool use · **Lezione 41 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276767) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

**Important Note: Up-to-date tool ID's for the text editor tool can be found in the AWS documentation here:** [**https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-anthropic-claude-messages-tool-use.html#model-parameters-anthropic-anthropic-defined-tools**](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-anthropic-claude-messages-tool-use.html#model-parameters-anthropic-anthropic-defined-tools)

The Text Editor Tool is Claude's built-in capability that gives it file system access and text editing abilities. Unlike other tools where you write both the schema and implementation, Claude already knows how to request text editor operations - you just need to handle those requests.

## What the Text Editor Tool Does

This tool gives Claude the ability to work with files and directories like a software engineer would:

- View file or directory contents
- View specific ranges of lines in a file
- Replace text in files
- Create new files
- Insert text at specific line numbers
- Undo recent edits

## How It Works

The Text Editor Tool is different from custom tools because only the JSON schema is built into Claude. You still need to provide the actual implementation.

![](../../_assets/image/05b183469c24862aa949.png)

When you create custom tools, you write both sides - the schema that tells Claude about the tool, and the function that actually does the work. With the Text Editor Tool, Claude already has the schema, but you must write functions to handle Claude's requests to view, edit, or create files.

## Setting Up the Tool

To use the Text Editor Tool, you need to provide specific tool names that vary by Claude version:

```
# For Claude 3.7
text_editor = "text_editor_20250124"

# For Claude 3.5  
text_editor = "text_editor_20241022"
```

You'll also need to modify your chat function to accept the text editor parameter and include it in the model configuration.

## Tool Commands

When Claude wants to use the text editor, it sends back tool use requests with specific commands:

![](../../_assets/image/bb87a6c76b4f1539494b.png)

Your implementation needs to handle all five commands. Here's the basic structure for processing these requests:

```
def run_tool(tool_name, tool_input):
    if tool_name == "str_replace_editor":
        command = tool_input.get("command", "")
        if command == "view":
            path = tool_input.get("path", "")
            return text_editor_tool.view(path)
        elif command == "str_replace":
            path = tool_input.get("path", "")
            old_str = tool_input.get("old_str", "")
            new_str = tool_input.get("new_str", "")
            return text_editor_tool.str_replace(path, old_str, new_str)
        # ... handle other commands
```

## Example: File Analysis

Here's how the tool works in practice. When you ask Claude to "Write a one sentence description of the code in the ./main.py file", this happens:

![](../../_assets/image/aaa244913d4c667a57f6.png)

Claude sends a tool use request with `{"command": "view", "path": "./main.py"}`. Your server uses the TextEditorTool class to read the file and returns the contents. Claude then provides its analysis based on the code it read.

## Practical Applications

The Text Editor Tool essentially turns Claude into a code assistant that can:

- Read existing code and provide analysis
- Create new files and functions
- Modify existing code
- Set up test files
- Refactor code across multiple files

For example, you could ask Claude to "write a function to calculate pi to the 5th digit in main.py, then create a test.py file to test it." Claude will read the existing file, add the new function, create the test file, and write comprehensive tests - all automatically using the text editor commands.

This makes it possible to build AI-powered development tools similar to modern code editors with integrated AI features, where you can ask for code changes and have them implemented directly in your file system.

#### Downloads

- [005_text_editor_tool.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276767)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/a67a15fe4be38414f09a.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — As we saw earlier on inside this module, usually, you and I, as developers, author all the different tools that we want to pass off to Claude. But there is one tool that Claude has access to by default. This is called the text editor tool, and it is built directly into Claude. This tool gives Claude a wide variety of abilities related to just about everything you can do inside of a standard text editor. So for example, this tool gives Claude the ability to open up files or directories and read the contents. It can take a look at specific ranges of text inside of a file. It can add or replace text inside of a file. It can make new files.

**00:36** — It can do undo. Essentially, everything you would do inside of a normal text editor. So this dramatically expands Claude's abilities and almost right out of the gate kind of gives Claude the ability to act as a software engineer. Now, understanding the text editor tool is just a little bit confusing. So I want to walk you through a couple of different diagrams and clarify what this tool does for you and what you and I have to do to actually make use of it inside of a project. So the first thing to understand here is that only the JSON schema part is actually built into Claude. And let me clarify what I mean by that.

**01:12** — Remember that when we want to make use of tools, we really have to author two separate things. First, on the left-hand side, we have to write out that JSON schema spec. This gets provided off to Claude and tells Claude about some tool that it can make use of and all the different arguments that the tool requires. And then on the right-hand side, you and I had to write out a tool function implementation to pair up with that JSON schema. These were actual functions implemented inside of our codebase that would be called at some point in time when Claude wanted to use our tool. So we really had to write both sides here. We had to do both the JSON schema and the tool function implementation.

**01:48** — So when we make use of the text editor tool, the only thing that is actually kind of provided for us or built into Claude is the JSON schema, that set of instructions that tells Claude how to make use of this tool. You and I have to provide an actual implementation to handle all of Claude's requests to use the text editor tool. That does not exist. It is something that you and I have to write out inside of our codebase. So in other words, whenever Claude decides to say, maybe create a new file, and it sends back a tool use part to us that says, I want to create a new file, we have to provide an actual function that will actually make a new

**02:26** — file somewhere on our hard drive. So using the text editor tool is not free, so to speak. It requires a little bit of effort on our side, because we have to write out a couple of different functions. Now, let's go over to a Jupyter notebook, and we're going to demo the use of this tool and take a look at how we would write out some of these different functions. All right, so back inside of my editor, I have opened up a new notebook. This one is called 005 text editor tool. Inside of the first cell, I have some of our usual setup code. Now, to use the text editor tool, there is just a little bit of tricky setup here. Remember, we need to eventually provide the name of some different

**03:02** — tools that we want to allow Claude to use. In order to use the text editor tool, we must provide very specific string IDs when we make our request off to AWS bedrock. So there are different tool names for this text editor, depending upon the exact model version you are using. So if you are using Claude 3 Sonnet, you want the text editor variable to be set to exactly that string right there. If you're using Claude 3 Haiku, then you're going to comment that line out and uncomment the other one. If you are using a newer version of Claude than the two that I am showing right here, that's totally fine. Hopefully, I will be able to update this

**03:38** — notebook for you. Otherwise, you can do a quick search in the AWS bedrock documentation to find this new string that you should be using here. Now, for me, I'm using Claude 3 Sonnet, so I'm going to comment out that one and uncomment that one like so, and then I will run the cell. In the next cell down are some of the same helper functions we've been working with throughout this entire course. So stuff like add user message, add assistant message. I have modified the chat function just a little bit to accept in a new text editor keyword. So that's going to be the name or that idea of the text editor that we're just looking at a moment to go. If one is provided, then some extra configuration is included

**04:17** — inside of a additional model request fields inside of the params that we're sending off to the converse method. In the next cell down, there is a class called text editor tool. This class includes all the different methods that are required to use the text editor tool. So in other words, this class provides this piece of the puzzle over here. So remember, I just told you usually we have to write out some code to handle all of Claude's requests to actually use the text editor tool. I wrote out that code for you inside of this notebook. So there are methods inside this class to do things like, if I scroll

**04:52** — down a little bit, view the contents of a file or a directory. There are methods inside of here to replace a string inside of a file to create a file and so on. So everything has already been put together for you inside of this cell. Now, without further ado, I would like to give you a demonstration of how this tool works. So I'm going to open up my folder explorer on the left hand side. I'm going to find the directory that my current notebook is in. And then inside that same directory, I'm going to make a new file called main.py. And inside there, I'm going to write out a very simple function. I'll say def, hello, and inside

**05:28** — there, print out, hi there. I'm then going to save that file. I'll go back over to my notebook. And in the final cell down here, I'm going to add in a starting user message. Inside of that, I'm going to add a prompt of write a one sentence description of the code in the dot slash main.py file. And I'm going to run the cell. And let's see what kind of response we now get out of Claude. In this response, it is very clear that it successfully opened up the contents of that file and read the code that was inside of there. Because it says very

**06:04** — plainly, I opened up that file. And it looks like there is a function called hello, the prints are greeting high there. Now, to really understand what's going on behind the scenes, I would encourage you to read the message log down here. So the back and forth between Claude and our notebook. Let's take a look at a diagram to better understand what is really being exchanged here. So we send off that initial prompt, Claude asking it to write a one sentence description of the code inside that file. Claude is then going to immediately realize that it needs to read the contents of the file. Claude is then going to respond with an assistant message that has a tool use part with this kind of structure inside of it. So it will be

**06:40** — a dictionary that has a command of view and a path of dot slash main dot pie. The code running inside of our notebook is going to automatically take that little structure right there and realize that Claude wants to view the contents of the main dot pie file. So the code inside of our notebook is going to use that class that I just showed you the text editor tool class and a specific method in there called the view method to open up that file and read its contents. Once it reads the contents, we're then going to send back a user message that includes a tool result part that looks like this. So it'll have some text that includes the exact text out of that file that could sent

**07:18** — off to Claude. And now Claude has everything it needs in order to answer our original prompt, which was write a one sentence description of the code inside that file. So Claude will then send back some follow-up assistant message like this with a single text part inside of it. Now we can very easily verify this is what happens while taking a look at the message log. So right here, there 's the immediate follow-up assistant message with the tool use asking for a command of view and a path of dot slash main dot pie. We then respond with the tool result part that contains the contents of that file. And then

**07:53** — here's the final assistant message that says based upon this file, here's what the contents does. Now the thing that I really want to focus on here is this command structure. So what exactly is command? Well, as a part of implementing this function right here to implement everything that is required by the text editor tool, there are a series of different commands that we need to be able to respond to. So in total, there are five different commands that the text editor tool might send back to our application. So again, we need to write out code to handle each of these different cases. And you can very easily find the code that I wrote

**08:31** — for that in an earlier cell here

[← Precedente](040-flexible-tool-extraction.md) · [Successiva →](042-quiz-on-tool-use.md)
