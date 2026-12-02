# 7. Models, caching, thinking, documents, and cloud

[← Architect guide](../../README.md) · [Decision matrix](../../DECISIONS.md) · [Sources](../../SOURCES.md)

[← Guide](README.md) · [Next: Claude Code →](08-claude-code.md)


**Illustrated study cards:**

![Foundations study card 09: Choose models and extended thinking](../../study-diagrams/full-course/images/09-foundations-models-and-thinking.png)

![Foundations study card 10: Reuse stable prompt prefixes](../../study-diagrams/full-course/images/10-foundations-prompt-caching.png)

![Foundations study card 11: Handle multimodal files and code execution](../../study-diagrams/full-course/images/11-foundations-multimodal-files-and-code.png)

![Foundations study card 12: Adapt to cloud provider boundaries](../../study-diagrams/full-course/images/12-foundations-provider-boundaries.png)

## Choose the model for the task

The courses position Opus for capability and complex tasks, Sonnet for balance and coding, and Haiku for speed and cost. This is family-level orientation, not a permanent specification: thinking availability, limits, and performance require a specific model ID and version.

Choose through task evaluations: the least expensive model meeting quality and latency requirements may suffice. An application can route simple and complex tasks to different models. Routing creates another component to evaluate; savings are not guaranteed if it produces errors and retries.

**Engineering application.** Measure cost per successfully completed task, not just price per token. Cheap calls can lose their advantage when they require many iterations or human corrections.

## Extended thinking: quality against budget

Thinking allocates additional processing before the answer. It can improve difficult tasks while adding latency, tokens, and response-handling complexity. The course recommends measuring baseline prompting first, then determining whether thinking provides enough improvement.

Responses may include thinking blocks, final text, and redacted blocks. Do not assume everything is readable text or that displayed content is a complete audit of internal processing. Preserve required blocks and signatures unchanged when resubmitting messages, especially around tool use.

Explicit-budget modes require coordinating the thinking budget with `max_tokens`; modes, fields, and compatibility vary by model. The notebook's `thinking_budget` helper and illustrative configuration are not signatures to copy without verification. The course flags prefill and temperature restrictions: do not combine features by analogy.

Thinking does not replace missing retrieval evidence, deterministic calculations, or output validation.

## Prompt caching: reuse the prefix

Caching reuses processing for previously processed input context. **It is not an answer cache, conversation memory, or a larger context window.** You still send the required context.

The course mental model is a prefix ordered as:

```text
tools → system → messages
     stable content → variable content
```

A breakpoint makes the prefix through that block, inclusive, a caching candidate. Changing early content can prevent reuse of subsequent content; changing only content after a still-valid prefix can preserve reuse of that prefix.

Useful candidates include stable tool schemas, long instructions, and a document repeatedly queried. A changing timestamp at the start of a system prompt can defeat reuse of later content. Do not add useless text merely to reach a caching threshold.

The courses apply `cache_control` to explicit blocks. Inspect `cache_creation_input_tokens` and `cache_read_input_tokens` to distinguish writes from reads; setting a flag is not evidence of a cache hit.

**Important version limitation:** the materials describe a one-hour lifetime, up to four breakpoints, and a 1024-token minimum as general rules. Do not assume these across models/providers. TTL, minimum length, pricing, invalidation, and caching modes require documentation for the actual deployment. This guide preserves the principle and identifies course values without certifying them as current specifications.

**Engineering application.** If cache creation costs more than ordinary input processing, its benefit depends on reuse before expiration. Compare write cost + reads + variable input against the uncached cost. Caching mainly helps repeated prefill processing; it does not remove the cost of newly generated tokens.

## Images, PDFs, and citations

An image is a multimodal block, not simply a string. The course shows base64 and URLs; PDFs use a `document` block and may provide text and visual information, depending on model/provider support.

Choose input for the problem: extracted text for purely textual questions, PDFs or images when tables, layout, and charts are evidence. Converting everything to text can discard exactly what you need. Dimensions, quality, and page count affect cost and quality; numerical limits and the illustrative image-token formula are not universal.

Citations can be enabled for compatible documents. Results include structured source references, with PDF pages or text positions depending on document type. Preserve the association between claims and references in the UI rather than displaying only final prose.

A citation makes provenance verifiable; it does not itself establish a correct conclusion. Check that the passage actually supports the claim and that another relevant part of the document has not been omitted.

## Files API and code execution

The Files API uploads a file and lets you reuse its ID without resending the full payload. File reuse is distinct from computational reuse through prompt caching. A file ID does not imply that reading the document consumes no context or tokens.

In the course, code execution is server-side: Claude writes code, a sandbox runs it, and stdout, errors, and artifacts return. The demonstrated combination is `upload CSV → file ID / container upload → analysis → generated files → download`.

This supports calculations, analysis, and chart generation instead of asking the model to mentally simulate execution. You must still verify data, code, and interpretation.

The course describes a Docker sandbox without network access; treat that as a property of the demonstrated version rather than every future tool variant. Files API, server-side tools, and upload mechanisms may differ across providers.

## Direct API, Vertex AI, and Bedrock

The earlier architectural principles transfer; authentication, model IDs, endpoints, and block formats are not necessarily interchangeable.

| Aspect | Anthropic API in the course | Google Vertex AI in the course | Amazon Bedrock in the course |
| --- | --- | --- | --- |
| Demonstrated client | `Anthropic` | `AnthropicVertex` | `boto3` Bedrock Runtime |
| Identity | Backend API key. | Google credentials / ADC, project, and location. | AWS credentials with IAM permissions. |
| Demonstrated request | `messages.create` | Vertex client's `messages.create`. | `converse`, not a verbatim Messages payload. |
| Model | Anthropic ID. | Vertex ID and model/location availability. | Supported ID or inference profile. |
| Tool result | Anthropic `tool_use` / `tool_result` blocks. | Supported client adaptation. | Converse structures such as `toolUse` / `toolResult`. |

Vertex requires model enablement in the project. The tutorial distinguishes gcloud login from Application Default Credentials: configuring the CLI does not automatically establish the SDK's credentials. Interactive notebook setup is not an identity design to copy automatically into production.

Bedrock requires consistency among region, model, access, and inference mode. Cross-region inference profiles can route to supported destinations; they do not mean “any model from any region.” If data location matters, verify actual destinations and policies before choosing them.

**Engineering application.** Maintain provider adapters and explicit capabilities for streaming, tools, documents, thinking, and caching. Verify features and versions before promising parity. Do not infer residency or compliance solely from a cloud name or endpoint.

## Checkpoint

You have one large, identical document and frequent changing questions. What optimization should you try? Cache the stable prefix and inspect counters; if the document is too large or retrieval can substantially reduce context, compare RAG as well. Uploading the file once reduces transfer but is not itself a cache hit.

## Sources

- [Overview of Claude models](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/02-anthropic-overview/002-overview-of-claude-models.md)
- [Extended thinking](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/051-extended-thinking.md)
- [Image support](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/052-image-support.md)
- [PDF support](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/053-pdf-support.md)
- [Citations](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/054-citations.md)
- [Rules of prompt caching](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/056-rules-of-prompt-caching.md)
- [Prompt caching in action](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/057-prompt-caching-in-action.md)
- [Code execution and the Files API](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/058-code-execution-and-the-files-api.md)
- [Vertex AI Setup](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/03-accessing-claude-with-the-api/004-vertex-ai-setup.md)
- [Making a request](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/03-accessing-claude-with-the-api/005-making-a-request.md)
- [Making a request](../Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/02-working-with-the-api/004-making-a-request.md)

Source pages include captions and time references where available.

## Professional extension

[Model selection prompting and output format](../../Professional/01-guide.md#4-model-selection-prompting-and-output-format) · [Prompt caching](../../Professional/01-guide.md#6-prompt-caching) · [Optimisation and experimental comparison](../../Professional/01-guide.md#12-optimisation-and-experimental-comparison) · [Compliance and data boundaries](../../Professional/01-guide.md#14-compliance-and-data-boundaries). Read these sections for the additional architectural conditions and version clarifications; the prerequisite mechanics above are not repeated there.
