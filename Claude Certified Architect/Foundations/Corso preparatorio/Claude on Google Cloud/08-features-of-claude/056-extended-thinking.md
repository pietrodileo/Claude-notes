# Extended thinking

[← Indice del corso](../README.md)

**Sezione:** Features of Claude · **Lezione 56 di 93**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289197) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Extended thinking is Claude's advanced reasoning feature that gives the model time to think through complex problems before generating a response. When enabled, Claude produces a visible thinking process that users can examine to understand how the model approached their query.

![](../../_assets/image/6c4ff5c006ca75332670.png)

This feature significantly improves Claude's ability to handle complex tasks with greater accuracy, but it comes with important trade-offs. You'll be charged for all tokens generated during the thinking phase, and the additional processing time increases response latency. The key is knowing when the improved intelligence justifies the extra cost and wait time.

## When to Use Extended Thinking

The decision to enable extended thinking should be driven by your prompt evaluations. Here's the recommended approach:

- Write and test your prompt without extended thinking first
- Run evaluations to measure accuracy
- If results aren't meeting your standards after prompt optimization efforts
- Then consider enabling extended thinking as a solution

## How Extended Thinking Changes Responses

Without extended thinking, Claude's response flow is straightforward - you send a user message with a text block and receive an assistant message with a text block in return.

![](../../_assets/image/c1bfb0fa4e385605560c.png)

With extended thinking enabled, the response structure changes significantly. You'll receive an assistant message containing two distinct blocks:

![](../../_assets/image/7e9271613e307d6bd70d.png)

- A `thinking` block containing Claude's reasoning process
- A `text` block with the final response

## The Signature System

Each thinking block includes a cryptographic signature that serves an important security purpose. This signature ensures that the thinking text hasn't been modified when you include the message in future conversation turns.

![](../../_assets/image/80f4b7e51fe37ffa7615.png)

Claude relies heavily on the thinking content for response generation, so preventing tampering is crucial for maintaining safe and consistent behavior. If you modify the thinking text, the signature validation will fail.

## Redacted Thinking

Sometimes Claude's thinking process gets flagged by internal safety systems. When this happens, you'll receive a redacted thinking block instead of the raw thinking text.

![](../../_assets/image/8a26e466739397cd05a7.png)

The redacted content contains the actual thinking text in encrypted form. While you can't read it, you can still include this block in future conversation turns so Claude doesn't lose context from its previous reasoning.

## Implementation

To enable extended thinking in your code, you'll need to modify your chat function with two new parameters:

```
def chat(
    messages,
    system=None,
    temperature=1.0,
    stop_sequences=[],
    tools=None,
    thinking=False,
    thinking_budget=1024
):
```

The thinking budget represents the maximum tokens Claude can use for reasoning. The minimum allowed value is 1024 tokens. Importantly, your `max_tokens` parameter must exceed your thinking budget - if you set a thinking budget of 1024, `max_tokens` must be at least 1025.

In practice, you'll want a much larger buffer. For example, with a thinking budget of 1024 and `max_tokens` of 4000, Claude can use up to 1024 tokens for thinking and up to 2976 tokens for the actual response.

Add the thinking configuration to your API parameters when the feature is enabled:

```
if thinking:
    params["thinking"] = {
        "type": "enabled",
        "budget": thinking_budget
    }
```

## Testing Redacted Responses

During development, you may want to test how your application handles redacted thinking blocks. You can force Claude to return a redacted response by including this special trigger string in your message:

```
TRIGGER_REDACTED_THINKING_46C9A13E193C177646C7398A98432ECCCE4C1253D5E2D82641AC0E52CC2876CB
```

This ensures your error handling works correctly when encountering redacted content in production.

#### Downloads

- [001_thinking_complete.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289197)
- [001_thinking.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-with-google-vertex/289197)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/d2dbad2746692f87fe44.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — Let's examine one of Claude's more advanced features known as extended thinking. Extended thinking gives Claude time to reason about the user's query before generating a final response. In many chat UIs, this will be displayed as a separate thinking process, which the user can optionally look at to get better idea of how Claude is approaching their problem. Now in general, enabling extended thinking will allow Claude to tackle more complex tasks with greater accuracy, but there are some big trade-offs here. You are charged for tokens generated by Claude during the thinking phase, and the phase itself takes some amount of time to complete. So with increased

**00:36** — intelligence comes increased cost, and there's increased latency as well. Now a common issue around extended thinking is deciding when to enable it. And the answer to this is really simple. You're going to rely on your prompt eVals. So you're going to write out a prompt. You're going to run an eVal on it. And if the accuracy is not where you want it to be, and you've already spent some good amount of effort on improving your prompt in the first place, that is when you would want to consider enabling extended thinking. The use of extended thinking is fairly straightforward. Remember, when we normally use Claude, we send over a user message that might contain a text block. And then we're going to get back

**01:12** — an assistant message that contains a text block as well. When we start to enable extended thinking, the response we get back is going to contain a new block type that we have not seen before called a thinking block. Inside of this thinking block is going to be the text that was generated while Claude was thinking. There's something really interesting around this thinking block that I want to show you right away, because you're going to see it really quickly as soon as you start writing out some code and making requests with extended thinking turned on. On the right-hand side, I've got an example of an assistant message that includes a thinking block and a text block. Inside the thinking block, you'll notice that there is something called a signature. The

**01:47** — signature is a cryptographic token, and here's what it does. If you want to take this message and send it back to Claude as a piece of the conversation in the future, Claude wants to make sure that you did not modify the text in the thinking block in any way. The signature is used to make sure that you did not change the text. Claude doesn't want you changing that text at all because it is relied upon very heavily during response generation. And if developers were allowed to modify that text, they could possibly steer Claude in an unsafe direction. There's one other aspect of thinking related to this idea. In some cases, you might get back a thinking block that has a field of redacted

**02:23** — content without any thinking text at all. This occurs whenever Claude generates some thinking text that gets flagged by some internal safety system. The redacted content is the actual thinking text, but in a fully encrypted form. It is provided to you so you can give this full message back to Claude in the future as part of a conversation without Claude losing any context on his previous thinking. To really understand extended thinking, we need to write out a little bit of code. So let's go back over to our Jupyter notebooks. I've made a new notebook called 001 thinking. Once again, it has a lot of the similar code that we've been working on throughout the course, but I've added one or two very special

**02:59** — things. So I would encourage you to make sure you download this notebook. It is attached to this lecture. In order to enable thinking, we need to find our chat function. We're going to provide some additional arguments to the chat function that will eventually be added into this params object. So I'm going to add in thinking\_with\_ a default value of false, and then a thinking\_budget of 1024. The thinking budget is the number of tokens that we want to allow Claude to use in generating a thinking portion of the response. The minimum value here is 1024, so we cannot have a thinking budget less than 1024. It's entirely possible that Claude

**03:37** — will not spend 1024 tokens on thinking, but again, this is the minimum that we can specify as the budget. There's one other very important fact you need to understand around the thinking budget. And that is, that max\_tokens must be greater than your thinking budget. So for example, if we have a thinking budget of 1024, max\_tokens must be at least 1025. And that's only going to leave one token remaining to actually apply to generating some text. So usually you're going to want to have a max\_tokens value that is generally significantly larger than your thinking budget. So in my case, I'm going to increase my max\_tokens here to 4,000. And now I've got a pretty big buffer. This

**04:14** — means that I can generate a response that has 1,000 tokens allocated to thinking, and then a remaining 3,000 tokens can be allocated to actually generating some text. Once we have added in these two keyword arguments, we're then going to add in some additional parameters to the params dictionary. So scroll down a little bit and down here. I'll say if thinking\_with\_ is enabled, then I want to add in a new key to my params dictionary, specifically thinking. This is going to be a nested dictionary with a type of enabled and a budget\_tokens

**04:50** — of whatever we passed in as the thinking budget, like so. And that's it. So I'm going to run the cell, I'll then scroll down to the bottom so we can test this out. I'm going to ask Claude to write out a one paragraph guide to recursion. I'll then make sure that I update my chat function call right here to enable thinking by passing in thinking\_with\_true. I'll then run this and let's see how we do. And here's our response. So in the response, I get two separate blocks. First, I have my thinking block, and then a little bit lower down right there is the start of my text block. Inside the thinking block, I do in fact have a signature. And along with it, I've got my thinking

**05:27** — text. Remember, the goal of the signature is to make sure that we don't tap or tamper with the thinking text in any way. And of course, our text block right here contains the actual guide that we ask Claude to write. Now the last thing I want to show you is something that you might use when you are initially building and testing out your application. As a reminder, there might be some scenarios where Claude sends back a redacted thinking block. As you are building out your application, you might want to make sure that your code works correctly whenever a redacted thinking block is sent to you. So we can actually force Claude to send us back a redacted thinking block. All we have to do is send in a message that includes

**06:02** — a very, very specially formatted string. So if you scroll up to the very top of the second cell inside of here, you'll notice I put in thinking\_test string. And then it has a value of Anthropic, magic\_string\_triggered\_redacted\_thinking, and then a bunch of special numbers and letters after it. If you send exactly this string into Claude, you are guaranteed to get back a redacted thinking block. Again, we would just do this for testing purposes to make sure that we can handle that kind of response. So let me just show you this to you really quickly. I'm going to go back down to the bottom cell. I'm going to add in a user message that contains just that thinking\_test

**06:37** — string. I'll then send this in. And now we should be getting back a response that's going to have a redacted thinking block inside of it. There we go. So I've got my redacted thinking block and it has nothing but a data and a type of redacted thinking. So now, like I said, we could just use this to make sure that our application doesn't crash when receiving this kind of unexpected thinking block in response.

[← Precedente](../07-retrieval-augmented-generation/055-quiz-on-retrieval-augmented-generation.md) · [Successiva →](057-image-support.md)
