# Accessing the API

[← Indice del corso](../README.md)

**Sezione:** Working with the API · **Lezione 3 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276716) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When building applications with AI models, you need to understand the flow of data from user input to AI-generated response. Let's walk through how this works with AWS Bedrock and see what happens behind the scenes of a typical chat application.

## How Chat Applications Work

Imagine you're building a web app with a simple chat interface. A user types "Define quantum computing" and clicks send. Here's what actually happens:

![](../../_assets/image/98cc58aac68ba0880ad0.png)

The user sees a clean interface, but there's a whole system working behind the scenes to generate that response.

![](../../_assets/image/3ce83dfad7695d92d98e.png)

## The Request Flow

When a user submits text, here's the journey that message takes:

![](../../_assets/image/6e762d0e6f0960f6fa99.png)

1. User submits their message through your web interface
2. Your server receives the request containing that text
3. Your server uses the Bedrock client to make a request to AWS Bedrock
4. The request includes the user message and a model ID (like Claude Haiku or Claude Sonnet)
5. The chosen model processes the request and generates text
6. AWS Bedrock sends back an assistant message containing the generated response
7. Your server forwards this response back to the user's browser

![](../../_assets/image/b3af5d925c76e41d9138.png)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/2219bdc4a01a10462dc7.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — In this module, we're going to understand how to access Claude models through AWS Bedrock and use them to generate some amount of text. To get started, I want to walk you through a small example app, a straightforward, standard chatbot application. So let's imagine that you are making a web app and you want to show a chat interface to a user, where a user can enter in some message and then click on send. Whenever they do so, their expectation is that some response is going to just magically appear. But let's examine what's going on behind the scenes to actually make this happen. Whenever user submits some text, a request containing that text is going to be made to your server. Your

**00:36** — server is then going to use the Bedrock client to make a request to the AWS Bedrock service, where the Anthropic models are actually hosted. In this request made to the Bedrock service, we'll include something called a user message, which contains the text the user submitted, and a model ID, which specifies which model we want to run. The chosen model is going to run, it's going to generate some text, and it's going to be sent back to your server inside of something called an assistant message. Your server can then take that generated text and send it back down to the browser where it can be rendered on the screen for the user to view. Now, in this section

**01:13** — of the course, we're going to be entirely focused on this communication layer between this bedrock client and the bedrock service. We're going to investigate how to make API requests, how to access generated text, and discover some common design patterns along the way. Before we move on, I want to clarify a common point of confusion, specifically the difference between the bedrock API and the Anthropic API. First, a very quick review. Earlier on inside this course, we discussed the Claude Sonnet and the Claude High-Q models. These models are responsible for the actual computational work that is done to generate some amount

**01:51** — of text. The Claude family of models are currently hosted through two different services, AWS Bedrock and the official Anthropic API. If you're inside this course, you're going to be using the Claude family models for the AWS Bedrock service. Now here's the point you really need to be aware of. These truly are different services. They're accessed through different SDKs. They have different sources of documentation. So whenever you are looking up documentation or trying to understand how to use a model, just be sure that you're looking at resources specifically for AWS Bedrock. So now that we've cleared

**02:26** — up that point of confusion, let's move on to making our first request to Bedrock in the next video.

[← Precedente](../01-course-introduction/002-overview-of-claude-models.md) · [Successiva →](004-making-a-request.md)
