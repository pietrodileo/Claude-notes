# Batch tool use

[← Indice del corso](../README.md)

**Sezione:** Tool use · **Lezione 38 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276766) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Claude can natively run multiple tools at the same time, but some versions don't take advantage of this as much as you might wish. You can greatly increase the chances of Claude making multiple tool calls in a single message by implementing a batch tool.

![](../../_assets/image/49c14c7f6575de65ae29.png)

When Claude sends back tool use parts in a message, there can be more than one tool request in a single response. For example, if you ask "What is March 12th, 2025 + 50 days? Also, what is March 12th, 2025 + 100 days?", Claude could theoretically send back two separate tool use parts - one for each calculation. These operations are completely parallelizable since they don't depend on each other.

However, Claude doesn't always try to parallelize tool calls as much as you'd expect. Instead of making both calls simultaneously, it often makes them sequentially, which is less efficient.

## How the Batch Tool Works

The batch tool is implemented just like any other tool - you need a tool specification and a function to handle when it gets called. The key idea is to create a tool that can invoke multiple other tools simultaneously.

Here's the basic structure of the batch tool specification:

```
{
  "name": "batch_tool",
  "description": "Invoke multiple other tool calls simultaneously",
  "input_schema": {
    "type": "object",
    "properties": {
      "invocations": {
        "type": "array",
        "description": "The tool calls to invoke",
        "items": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string",
              "description": "The name of the tool to invoke"
            },
            "arguments": {
              "type": "string", 
              "description": "The arguments to the tool, encoded as a JSON string"
            }
          },
          "required": ["name", "arguments"]
        }
      }
    },
    "required": ["invocations"]
  }
}
```

The tool takes a list of invocations, where each invocation contains the name of a tool to call and its arguments (encoded as a JSON string).

## Implementation

The batch tool implementation involves two main functions:

### The run_batch Function

```
def run_batch(tool_input):
    batch_output = []
    for invocation in tool_input["invocations"]:
        tool_name = invocation["name"]
        args = json.loads(invocation["arguments"])
        
        tool_output = run_tool(tool_name, args)
        batch_output.append({"tool_name": tool_name, "output": tool_output})
    
    return batch_output
```

This function loops through each invocation, extracts the tool name and arguments, calls the appropriate tool using the existing `run_tool` function, and collects all the results.

### Adding to run_tool

You also need to add a case to your main `run_tool` function:

```
elif tool_name == "batch_tool":
    return run_batch(tool_input)
```

Note that unlike other tools, you pass `tool_input` directly without using the splat operator (`**`), since the batch tool needs to handle the raw input structure.

## Results

When you implement the batch tool and run the same date calculation query, instead of seeing two separate tool calls in the message log, you'll see a single call to the batch tool. This single call contains both date calculations as sub-invocations, effectively parallelizing the operations.

The batch tool is particularly useful when you have multiple independent operations that can be executed simultaneously. By "tricking" Claude into using this pattern, you can significantly improve the efficiency of your tool-calling workflows.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/661369fc31d5508e2f0a.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — In this video, we're going to take a look at how we can parallelize tool calls by implementing something called a batch tool. Now, I first want to begin by reminding you something I told you about earlier on inside this module. Whenever Claude sends us back some tool use parts inside of a message , so essentially tool requests, there can potentially be more than one tool use part inside of one single message. So take this example I have on the right hand side really quickly. If I sent in an initial query of something like what is March 12 plus 50 days, also what is March 12 plus 100 days, then Claude in theory could send us

**00:35** — back two separate tool use parts inside of one single message. The first one might try to calculate March 12 plus 50 days and the second one March 12 plus 100. These are two operations or two tool calls that are absolutely parallelizable. They can be executed at the same time without any issue whatsoever. Now Claude, sometimes we'll try to do this in parallel, but it turns out that some versions of Claude don't try to call tools in parallel quite as much as you might wish. So there's a way that we can kind of trick Claude and that is by implementing another

**01:10** — tool called the batch tool. This is another tool that we implemented in the exact same way as the others. That means that we still have to write out a tool spec and we also have to make some kind of function to handle whenever that tool gets called. Now the easiest way to understand the batch tool is to just walk through the implementation. So let's do that right away. The first thing I want to do is show you what happens if we put in that exact query that I just wrote out inside of that diagram. So what happens if we put in that March 12 plus 50 and plus 100. If I run this, I sometimes might see two parallel calls, but almost

**01:46** — always I'm going to see two separate calls. So when I get some output back, if I scroll down a little bit and look at the message log, I will see in fact that I've got roll of assistant right here. So this contains one tool use request where it put in March 12 plus 50 days, I then sent back a tool result and then right underneath that is a separate second call for the same tool this time with a hundred days. So very clear that Claude did not try to parallelize these calls, even though it absolutely could. All right, so now that we've seen that, yeah, doesn't always work

**02:23** — quite as expected. Let's take a look at how we implement that batch tool. So first thing we would need is a spec. Once again, I have provided a spec for you inside of an earlier code cell. So if you scroll way up to that code cell that starts off with the date time imports, expand that thing and then go all the way down to the bottom. And here's the spec for the batch tool. And I'm providing these for you because it would just be a ton of typing if we were to walk through it together. So this tool is super simple in nature. It just tells Claude that it can run other tool calls simultaneously. And the input arguments to it is a list called invocations.

**03:03** — Inside this list, there will be a variety of different objects and each object is going to have the name of some other tool to invoke and the arguments to pass to it. So we need to take each of these different invocation objects. We need to loop through it. We need to find each of the listed tools and call each one with the provided arguments. One other thing to notice here, the arguments are encoded as a JSON string. So we will have to do a little bit of JSON parsing as well. Once we call each of these different tools, we'll then assemble all the results and pass it back as though it were a single call to a single tool called the

**03:39** — batch tool. Let me show you how we implement that. All right. So to get started, I'm going to go to the very bottom of the notebook once again and scroll up a little bit and find where we put together all the run tools code. At the top of the cell, I'm going to find the run tool function and I 'm going to add in another case here, I'll say if tool name is batch tool, then I want to return the result of calling run batch and I'm going to pass in the tool input and this time I'm not going to use the splat. So I'm not going to put in the star star, I'm just going to pass in

**04:15** — the tool input directly. I'm then going to define this new run batch function right above run tool. And this will receive that tool input argument. Then inside of here, we're going to loop over all the different inv ocations. So for invocation in tool input invocations, remember invocation, we just saw the structure of this object or what this thing should really be inside of our tool spec. So inside of there, we should have a tool name, which will be the

**04:50** — name property and some list of arguments, which should be invocation arguments. Remember what I told you just a moment ago, arguments is designated inside of that JSON spec as being a JSON encoded string. So we need to parse that with a JSON load string. So now we have everything we need to run the correct tool with the appropriate arguments. And we can do so by just reusing the run tool function. So watch how we're going to do this going to be going to be surprisingly simple, we'll say tool output and that will be run tool and we will pass in the

**05:27** — tool name that we want to run and the arguments for it. And then finally, we need to collect all these different tool outputs . So I'm going to make a list up here, I'll call it batch output. And I'm going to append into that. Then we will add in tool name with the tool name and the output that we got from it. And then finally down here at the bottom, I will return batch output like so. Okay, so that should be it.

**06:03** — We've now got a function to run a bunch of other tools by just deleg ating to the function we already had. So it was not that hard to implement. test function. So run conversation right here. We just need to make sure that we add in the run batch schema. So it was actually called batch tool schema, I believe. There we go. And now it's time for us to do a test. And now if we take a look at the message log output, hopefully we're going to see one single tool request.

**06:40** — And in fact, we do. So take a look at this. It really is quite interesting. We've got the initial user message. We then have our assistant message where it asked to use a tool. And in this case, it asked to use the batch tool and the invocations that it wants to run. So kind of the sub tools is going to be a call to ad duration to date time and ad duration to date time. The first one has the duration of 50 second has a hundred. So by just adding in this tool, we've kind of trick Claude into calling multiple tools in parallel. So this is a technique that I highly recommend you keep in mind anytime that you need to run multiple tools at the same time.

[← Precedente](037-adding-multiple-tools.md) · [Successiva →](039-structured-data-with-tools.md)
