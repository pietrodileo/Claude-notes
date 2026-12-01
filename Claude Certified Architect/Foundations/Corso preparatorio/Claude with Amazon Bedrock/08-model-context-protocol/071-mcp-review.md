# MCP review

[← Indice del corso](../README.md)

**Sezione:** Model Context Protocol · **Lezione 71 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276794) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Now that we've built our MCP server, let's recap the three core server primitives and understand when to use each one. The key insight is that each primitive is controlled by a different part of your application stack.

![](../../_assets/image/2d55f6503b67459dd694.png)

## Tools: Model-Controlled

Tools are controlled entirely by Claude. The AI model decides when to call these functions, and the results are used directly by Claude to accomplish tasks.

Use tools when you want to give Claude additional capabilities. For example, if you ask Claude to calculate the square root of 3 using JavaScript, Claude will automatically decide to use a JavaScript execution tool to provide the answer.

![](../../_assets/image/8732be8b5870379b32fd.png)

The decision to use the tool was 100% model-controlled - Claude recognized it needed to execute code and chose the appropriate tool without any prompting from the application or user.

## Resources: App-Controlled

Resources are controlled by your application code. Your app decides when to fetch resource data and how to use it, typically for UI purposes or to add context to conversations.

Use resources when you need to get data into your app. Common examples include:

- Populating autocomplete options in your UI
- Fetching documents to display in a file picker
- Adding context to messages before sending them to Claude

In Claude's web interface, the "Add from Google Drive" feature demonstrates this perfectly. The application fetches a list of available documents and displays them in the UI, then injects the selected document's content into the chat context.

## Prompts: User-Controlled

Prompts are controlled by users. They decide when to trigger these predefined workflows through direct actions like clicking buttons, selecting menu options, or using slash commands.

Use prompts when you want to implement predefined workflows that users can easily access. In Claude's interface, you'll see workflow buttons below the chat input that let users quickly start common tasks like writing, learning, or coding.

## Choosing the Right Primitive

When building your MCP server, think about who needs to control each piece of functionality:

- **Need to extend Claude's capabilities?** Use tools
- **Need to get data into your app's UI?** Use resources
- **Need to offer users predefined workflows?** Use prompts

These are high-level guidelines to help you choose the right primitive based on your specific use case. Each serves a different part of the application stack - tools serve the model, resources serve the app, and prompts serve the users.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/953b2eec8c7b7e4085a8.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — We are all done with our project, but before we move on, I want to do a quick recap on the three server primitives that we learned about, so tools, resources, and props. In particular, I want to highlight something interesting about each of these, namely, what part of an app is really responsible for running each? In other words, in a typical application, who is really running each of these things and who benefits from them? Well, we would say that tools are model-controlled. This means that Claude alone is really responsible for deciding when to run a given tool. Resources are app-controlled, in other words, some code running inside of your app is going to decide that it needs some data

**00:36** — provided by a resource. It will be your app's code that decides to execute a resource and use the return data in some way, maybe by using that data in the UI or something like that. In our case, we fetched a resource and then used that data inside the UI to provide a list of auto-complete options. We also fetched a resource to augment a prompt, both those things were really application-related code that was authored by you and I to put together. And finally, prompts are really user-controlled, so a user decides when a prompt is going to run. A user might start the invocation of a prompt by clicking on some UI

**01:13** — element, like a button or a menu option, or they might make use of a slash command, which is what we did. The reason I highlight what is controlling each of these is to give you some idea of their purpose. So if you ever need to add capabilities to Claude, you're probably going to want to look at implementing some tools inside of your MCP server or consuming some server's tools through your MCP client. If you ever want to get some data into your app for the purposes of showing content in the UI or something similar, then you probably want to use a resource. And if you ever want to implement some kind of predefined workflow,

**01:49** — you probably want to look at prompts. Now, you can see examples of all these ideas inside of the official Claude interface at Claude.ai. So here's what it currently looks like for me. You'll notice that underneath the main chat input are some buttons right here. If I click on one and then click on one of these examples, you'll see that I immediately dive into a chat. So this was a user controlled action. I, as the user, decided to start up this particular workflow and I'm making use of a prompt that was probably already written ahead of time and probably has been optimized in some way. So to implement that list of buttons right there, we would probably

**02:27** — want to put together a series of different prompts inside of a MCP server. Likewise, if I go back and maybe click on this little tab right here, the plus button, you'll notice that I have a add from Google Drive button. Now, I'm not going to click on it because it's going to show some of my internal documents. But if I click on that button, I'm going to see some documents that I can add into this chat as some context knowing what documents to actually render in that list. And then whenever I click on one, automatically injecting its contents into the context of this chat, that is all application related code. So it is solely the application that needs to know the list of documents to render here. And that's, again, specifically UI related

**03:05** — elements. So to implement that listing of documents from Google Drive, I would probably look at implementing a resource inside of a MCP server. And then finally, if I enter in a message to this chat of something like what is square root three, use JavaScript to calculate the value and send it off. I'm clearly expecting Claude to somehow execute some JavaScript code, which would likely be done through the use of a tool. In this case, the decision to use a tool was 100% model controlled. It is the model that decided to use some JavaScript tool execution. To implement something like this inside of a MCP server, we'd likely

**03:41** — want to, you guessed it, provide a tool. So in total, that's our three different server primitives. And each one is really intended to be used by a different portion of your overall application. So we got tools which are generally going to serve your model, resources, which are generally going to serve your app and prompts, which are going to serve your users. And once again, these are high level guidelines. And the only reason I mention them is to just give you a sense of when you should use each of these primitives, depending upon what you are trying to put together.

[← Precedente](070-prompts-in-the-client.md) · [Successiva →](072-quiz-on-model-context-protocol.md)
