# Project setup

[← Indice del corso](../README.md)

**Sezione:** Model Context Protocol · **Lezione 62 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287785) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

We're going to build a CLI-based chatbot to better understand how MCP clients and servers work together. This hands-on project will give you practical experience with both sides of the MCP architecture.

## What We're Building

Our chatbot will allow users to interact with a collection of documents through a command-line interface. The system consists of two main components:

- An MCP client that handles user interactions
- A custom MCP server that manages document operations

![](../../_assets/image/33b13721907959ba6eb0.jpg)

The server will provide two essential tools: one for reading document contents and another for updating them. All documents will be stored in memory for simplicity - no database required.

## Important Architecture Note

In real-world projects, you typically implement either an MCP client or an MCP server, not both. You might create:

- An MCP server to expose your service to other developers
- An MCP client to connect to existing MCP servers

![](../../_assets/image/c831b0c3c50f807da6b8.jpg)

We're building both components in this project purely for educational purposes - to understand how they communicate and work together.

## Project Setup

Download the `cli_project.zip` file attached to this lesson and extract it to your preferred development directory. Open your code editor in the project folder.

The project includes a comprehensive README file with setup instructions. Follow these steps:

1. Add your Anthropic API key to the `.env` file
2. Install dependencies using either UV (recommended) or pip
3. Run the starter application to verify everything works

## Running the Application

Navigate to your project directory in the terminal. You'll see the main project files including `main.py`, `mcp_client.py`, and `mcp_server.py`.

To start the application, use one of these commands:

```
# If using UV (recommended)
uv run main.py

# If using standard Python
python main.py
```

When the application starts successfully, you'll see a chat prompt. Test it by asking a simple question like "what's 1+1?" - you should get a quick response from Claude.

With the basic setup complete, we're ready to start implementing MCP features and exploring how clients and servers communicate through the Model Control Protocol.

#### Downloads

- [cli_project.zip
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287785)
- [cli_project_COMPLETE.zip
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287785)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/9dc720e206b099569bd2.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — To better understand some aspects of MCP, we are going to start to implement our own CLI-based chatbot. This is going to give us a better idea of how Claude and servers actually work together. In this video, I want to do a little bit of project setup and just help you understand exactly what we're going to make. I've got a lot of project description over here of what we're going to build. We're going to go through all this over time. Right now, I just want you to get a high-level understanding. So as I mentioned, it's going to be a CLI-based chatbot. We're going to allow users to work with a collection of documents. These are going to be fake documents. They're just going to be stored in memory. We're going to build out a small MCP client

**00:36** — that is going to connect to our own custom MCP server. For right now, the server is going to have two tools implemented inside of it. One tool to read the contents of a document, and one tool to update the contents of a document. Again, these documents are here on the right-hand side. They're all fake, so they are going to be persisted only in memory. That's it. Now, before we go any further, there is a very important note, something I really want you to understand around this entire process. And that is that on a normal project, typically we would be implementing either a client or an MCP server. So on a real project,

**01:12** — we might be authoring just an MCP server to distribute to the world and allow developers to access some service that we have built up. Alternatively, we might be building a project where we make only a MCP client. And the intent here would be that we would be connecting to some outside MCP servers that have already been implemented by some other engineers. So in this project, we are making both a client and a server. And we're just doing that in one project so you get a better understanding of how this stuff actually works together. All right, now that we have this disclaimer out of the way, let's go through just a little bit of setup. Attached to this video, you should find a file named

**01:49** — CLIproject.zip inside there is some starter code for our project. Make sure you download that zip file, extract it, and then open up your code editor inside of that project directory. Just to save a little bit of time, I have already done so. So I've already got my code editor open inside of that small project. Inside this project, I would encourage you to take a look at the readme.md file. Inside here, I've placed some setup directions. So it's going to walk you through the process of making sure you put your API key into the .env file inside this project. And it's also going to walk you through the process of installing dependencies, either with uv or without uv. Once you

**02:25** — have gone through all this setup, you can then run the starter project right away. To do so inside of your terminal, make sure that you are inside of your project directory. So I called my project MCP. And inside there, I've got all my different project files and folders. To run the project, we will run uv run main.py if you're making use of uv. If you are not making use of uv, then it'll be just python main.py. Now I'm making use of uv. So I'm going to do a uv run main.py. And then when I run that, I should see a chat prompt appear. And if I ask what's one plus one,

**03:01** — I should see a response rather quickly. That is it for our setup. So now we can start to focus on adding in some new features to this application.

[← Precedente](061-mcp-clients.md) · [Successiva →](063-defining-tools-with-mcp.md)
