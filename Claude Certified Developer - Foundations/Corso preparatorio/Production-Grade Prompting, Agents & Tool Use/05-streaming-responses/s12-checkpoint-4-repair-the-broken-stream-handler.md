# Checkpoint 4 · Repair the broken stream handler

*Module 2 · Screen 12 of 29 · S12*

Checkpoint Streaming Responses · 4 min

The handler below streams a response and appends the assistant turn to conversation history. It contains one defect that only surfaces when a stream is interrupted. Identify the defect and write the corrected version.

### Broken handler

```
blocks = {}
stop_seen = False
with client.messages.stream(model=model, max_tokens=4096, messages=messages, tools=tools) as stream:
 for event in stream:
     if event.type == "content_block_start":
         blocks[event.index] = init_block(event)
     elif event.type == "content_block_delta":
         apply_delta(blocks[event.index], event.delta)
     elif event.type == "message_stop":
         stop_seen = True
messages.append({"role": "assistant", "content": assemble(blocks)})
```

[Free-response field: Write the corrected handler here…]
---

[← Previous](../05-streaming-responses/s11-the-stream-that-left-a-half-written-tool-call-in-the-history.md) · [Module index](../README.md) · [Next →](../06-context-engineering/s13-model-selection-and-keeping-multi-turn-sessions-in-budget.md)
