# Introducing tool use

[← Indice del corso](../README.md)

**Sezione:** Tool use with Claude · **Lezione 31 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287747) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Tools allow Claude to access information from the outside world, extending its capabilities beyond what it learned during training. By default, Claude only knows information from its training data and can't access current events, real-time data, or external systems. Tool use solves this limitation by creating a structured way for Claude to request and receive fresh information.

## The Problem Without Tools

When users ask Claude for current information, it hits a wall. For example, if someone asks "What's the weather in San Francisco, California?" Claude has to respond with something like "I'm sorry, but I don't have access to up-to-date weather information."

![](../../_assets/image/4c27f92c808db6506879.png)

This creates a frustrating user experience when people need real-time data that Claude could theoretically help with if it just had access to current information.

## How Tool Use Works

Tool use follows a specific back-and-forth pattern between your application and Claude. Here's the complete flow:

![](../../_assets/image/638ca7296509f11809b7.png)

1. **Initial Request:** You send Claude a question along with instructions on how to get extra data from external sources
2. **Tool Request:** Claude analyzes the question and decides it needs additional information, then asks for specific details about what data it needs
3. **Data Retrieval:** Your server runs code to fetch the requested information from external APIs or databases
4. **Final Response:** You send the retrieved data back to Claude, which then generates a complete response using both the original question and the fresh data

## Weather Example in Practice

Let's see how this works with the weather question. The process becomes much more specific:

![](../../_assets/image/962cfb012172c4ed0c5c.png)

When a user asks about current weather, you include instructions in your prompt about how to retrieve weather data. Claude recognizes it needs current information and requests weather data for the specific location. Your server then calls a weather API to get real-time conditions and sends that data back to Claude. Finally, Claude combines the fresh weather data with the user's question to provide an accurate, current response.

## Key Benefits

- **Real-time Information:** Access current data that wasn't available during Claude's training
- **External System Integration:** Connect Claude to databases, APIs, and other services
- **Dynamic Responses:** Provide answers based on the latest available information
- **Structured Interaction:** Claude knows exactly what information it needs and how to ask for it

Tool use transforms Claude from a static knowledge base into a dynamic assistant that can work with live data. This opens up possibilities for building applications that need current information, whether that's weather data, stock prices, database queries, or any other real-time information your users might need.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/febe57c1af07d8e3c9d6.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — In this module, we are going to discuss tool use. Tools allow Claude to access information from the outside world. Now, understanding tool use can be a little bit challenging, so in this video, I'm going to give you a really soft introduction. We are going to walk through the entire flow of tool use and understand what it's all about. I want to first begin by giving you an example of where Claude can, unfortunately, sometimes hit its limits. Remember, by default, Claude only has access to information that was actually trained on. So in general, it doesn't really have any information about very recent current events. As an example of this, if we had a user making use of our chatbot, ask

**00:36** — a question of something like, what's the weather in San Francisco, California right now? And so if that off to Claude, we would probably get a response back of something like, I'm sorry, but I don't have access to up to date weather information like that. To fix this and give the user a better response, we can make use of tools. Let me show you a diagram that's going to break down tools with really simple terminology. And I'll show you another one that's going to give you an example of how we would solve this specific weather problem. OK, so here's the entire flow that we're going to eventually implement when we start to make use of tools. We're going to send off an initial request to Claude. We're going to ask a question or maybe

**01:13** — give Claude a task. And along with that, we're going to include instructions on how Claude can get some extra data from the outside world. Claude will then take a look at whatever question it was asked or whatever task it was given, and it might decide that it needs to ask for some extra data. So it'll send a response back to us where it asks for some extra data, and it's going to give us some details on exactly what information it needs. Then on our server, we are going to run a little bit of code that will go in, get the information that Claude asked for, and then respond with that on a follow-up request back to Claude. Now Claude has all the information it needs in theory

**01:49** — to give us a response. So it will generate a final response that will be hopefully augmented or improved by that extra data. Now I'm going to show you the same exact flow, but I'm going to customize each of these little steps for this scenario where a user asks us for some current weather in a particular location. So here's what happened. We would send an initial query off to Claude, and it would include a prompt where the user asks about the weather. And inside of that initial request, we're going to include details on specifically how to retrieve current weather data. Claude would take a look at the prompt and decide, hey, to answer this question, I need to get some current weather data. It

**02:25** — send response back to us, where we would then run some code that would reach out to some maybe third party weather API and actually get some live details on what the current weather is for a particular location. Once we have those details from that outside API, we would then make a follow-up request to Claude with that current weather data. And now, Claude has all the information it needs. It has the original prompt along with the up-to-date weather data so it can generate a final response and send it back to us.

[← Precedente](../05-prompt-engineering-techniques/030-quiz-on-prompt-engineering-techniques.md) · [Successiva →](032-project-overview.md)
