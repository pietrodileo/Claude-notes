# 31/40 · Chapter 07 · DEPLOYMENT PROVIDERS AND INTEGRATED DESIGN

Target image filename: images/ch07-04-deployment-providers-and-integrated-design.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Three aligned provider columns labeled exactly Anthropic API, Google Vertex AI, and Amazon Bedrock above a shared adapter diagram. Four numbered callouts for compatibility, governance, workload and diagnosis. Show three small model-choice cards labeled only Candidate A, Candidate B, and Candidate C. Do not write the names of any other AI model or company.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 07 RECAP | 04/04
DEPLOYMENT PROVIDERS AND INTEGRATED DESIGN

1 · PROVIDER OPTIONS
Direct Anthropic API, Google Vertex AI and Amazon Bedrock expose different deployment contracts. Similar capabilities do not imply identical request formats or availability.
2 · USE A PROVIDER ADAPTER
Translate message and tool representations deliberately. Check model identifiers, authentication, supported features, quotas, regions and response handling for the chosen platform.
3 · GOVERN THE DEPLOYMENT
Evaluate residency, retention, access policy, credentials and observability. A cloud label alone does not establish compliance or security.
4 · ASSEMBLE THE IRIS ASSISTANT
Retrieve authorized evidence, use suitable models, preserve citations, execute calculations and cache stable prefixes where beneficial. Keep changing user data separate from reusable context.
DECISION CHECK
Quality problem → Inspect evidence and evaluation.
Repeated long input → Evaluate caching.
Large evidence collection → Evaluate RAG.
Numerical analysis → Use execution.
Reuse uploaded documents → Evaluate Files API.
REMEMBER
Measure quality, cost and latency end to end. Source examples and pricing simulations require deployment-specific verification before production use.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 5984–6221.
Place this image in the Chapter 7 recap group, in position 4/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 8 · Cloud Deployment: API, Vertex AI, Bedrock

Claude is the model; Anthropic API, Google Vertex AI and Amazon Bedrock are access methods illustrated in the course. Tool Use, prompting, RAG and orchestration principles remain, but authentication, endpoints, identifiers and contracts are not necessarily interchangeable.

![](assets/en/chapter-07/figure-24.png)

| Aspect | Anthropic API | Vertex AI | Bedrock |
| --- | --- | --- | --- |
| Identity | API key | Google IAM / ADC | AWS IAM |
| Course client | Anthropic | AnthropicVertex | boto3 |
| Demonstrated method | messages.create | messages.create | converse |
| Model ID | Anthropic | Vertex | Bedrock / profile |
| Tool result | tool_result | SDK adaptation | toolResult |

### Anthropic API (direct)

```
from anthropic import Anthropic
client = Anthropic()
response = client.messages.create(
    model=MODEL_ID, max_tokens=1024, messages=messages
)
```

The API key belongs in the backend, not the browser. Configure credentials, quotas and error handling. Provider identity does not replace end-user authorization.

### Google Vertex AI (Google managed)

```
from anthropic import AnthropicVertex
client = AnthropicVertex(project_id=PROJECT_ID, region=REGION)
response = client.messages.create(
    model=VERTEX_MODEL_ID, max_tokens=1024, messages=messages
)
```

Project, enabled model, location and IAM permissions are required. ADC (Application Default Credentials) is the runtime credential discovery mechanism. Logging in to the gcloud CLI does not automatically configure SDK ADC; use appropriate service identities in production. [S9]

CHAPTER 7 / FOUNDATIONS

## 8.1 · Amazon Bedrock and Provider Adapter

The course demonstrates boto3 and the Bedrock Runtime Converse API. Message and limit formats differ from the Messages API. Bedrock also offers other interfaces: do not generalize Converse syntax to all AWS access paths.

```
import boto3
client = boto3.client("bedrock-runtime", region_name=REGION)
response = client.converse(
    modelId=BEDROCK_MODEL_ID,
    messages=[{"role":"user", "content":[
        {"text":"Analyze this problem"}]}],
    inferenceConfig={"maxTokens":1024}
)
```

### Tool Use: same idea, different format

```
# Anthropic Messages API content block
{"type":"tool_use","id":"toolu_123","name":"get_order",
 "input":{"order_id":123}}
```

```
# Bedrock Converse content block
{"toolUse":{"toolUseId":"toolu_123","name":"get_order",
            "input":{"order_id":123}}}
```

In both cases the model proposes an operation. The runtime validates and authorizes execution, then returns a result linked to the call according to the provider contract.

![](assets/en/chapter-07/figure-25.png)

```
# Pseudocode: provider interface
class LLMProvider:
    def generate(self, messages, tools=None):
        raise NotImplementedError
```

Adapters convert messages, schemas, results, errors, streaming and settings. They cannot create a feature unsupported by a provider: maintain a capability matrix for Files API, server tools, caching and Thinking. [S9–S10]

CHAPTER 7 / FOUNDATIONS

## 8.2 · Data residency, security and compatibility

Healthcare scenario: data may only be processed in approved European regions. Using Bedrock or Google Cloud does not automatically demonstrate compliance. Verify actual inference destinations, data residency and retention, logs, identity, authorization, contracts and ancillary services.

![](assets/en/chapter-07/figure-26.png)

For Bedrock, an inference profile can be passed as modelId to Converse: it does not mean any model from any region. Verify the profile’s destination list and each region’s IAM/SCP policies. The originating endpoint does not necessarily identify the inference location. [S10–S11]

### Deployment checklist

• Service identity, secrets and permissions for the model and resources.

• Model ID availability and quota in the actual region.

• Contract compatibility: blocks, tool use, streaming, errors.

• Actual support for documents, Files API, caching and Thinking.

• Verified data residency, retention, logging and enterprise controls.

• End-to-end evaluation with anonymized real cases and cost/latency measurements.

Technical extension · not an exam priority. Current documentation also includes other offerings, such as Claude Platform on AWS, Bedrock mantle and Anthropic-managed Claude Models on Google Cloud (AnthropicGoogleCloud client). The main comparison preserves the three handbook interfaces; it is not an exhaustive list of current options. [S9–S10, S12]

CHAPTER 7 / FOUNDATIONS

## 9 · Integrated scenario: AI assistant for IRIS

An enterprise assistant helps operators analyze interoperability errors, consult PDF manuals and generate reports. It has stable documentation, logs, SQL data and tools to query IRIS. The backend retains identity, state and authorization.

![](assets/en/chapter-07/figure-27.png)

| Scenario | Candidate solution and rationale |
| --- | --- |
| A. “What does INVALID OREF mean?” | Inexpensive model + relevant evidence; no Thinking or calculation<br>unless needed. |
| B. “Why are messages duplicated after<br>timeout?” | Capable model + Thinking, log access and tools; check hypotheses<br>against observed results. |
| C. “Chart by Business Operation over the<br>last 30 days” | Authorized data + SQL/Python or Code Execution; actual calculations<br>and verified artifacts. |
| D. Hundreds of questions about one<br>manual | Prompt Caching if it fits context; RAG if the corpus grows or<br>substantially reduces input. |

Do not use all components by default. Start with a simple workflow, evaluate errors and costs, and add complexity only when a measured requirement justifies it.

CHAPTER 7 / FOUNDATIONS

## 9.1 · How to assemble the assistant prompt

![](assets/en/chapter-07/figure-28.png)

For the next request, the backend resends everything and changes only case context and question. It does not use a cache_id. Tools must still check that the user can access the episode: caching and authorization are not equivalent. If tool definitions change based on permissions, the prefix may also change; never expose unauthorized tools just to obtain a hit.

### Handbook scenario: support pipeline

Compare Haiku, Sonnet and Opus on simple requests and policy exceptions. Measure cost per correct resolution including retries and human review. Cache stable definitions and policy, then inspect usage on real traffic. A file ID reduces transfer, not proof of a hit. If a map shows return zones, use a PDF or image rather than text alone; if the median resolution time from a CSV is needed, execute the calculation and check units and included rows.

Key principle. When changing provider, repeat end-to-end tests: identity, model, block format, geographic routing, caching, files and tools. Do not assume feature parity.

CHAPTER 7 / FOUNDATIONS

## 10 · Exam decision matrix

| Scenario or symptom | First solution to consider |
| --- | --- |
| Model too costly for simple requests | Model Selection / Routing |
| Insufficient result, detectable failure | Model Escalation |
| Complex reasoning problem | Extended Thinking |
| Same long document repeatedly queried | Prompt Caching |
| Document or corpus too large for Context Window | RAG |
| Same file transferred each time | Files API |
| Relevant charts, layout, diagrams | Multimodal Input |
| Need source traceability | Citations |
| Exact calculations on CSV | Code Execution / deterministic tool |
| Information or evidence missing | Retrieval / Tool Use |
| AWS identity and infrastructure | Amazon Bedrock |
| Google Cloud identity and infrastructure | Vertex AI |
| Multiple provider support | Provider Adapter + capabilities |
| Data residency requirements | Verify destinations, policies and contract |

### Common misconceptions

• “Prompt Caching expands the Context Window or caches responses.” No: it reuses prefix prefill.

• “Files API eliminates document tokens.” No: it reuses the file.

• “Extended Thinking fixes missing retrieval.” No: evidence is needed.

• “Opus is always better.” No: evaluate cost, quality and latency.

• “Citations and Code Execution guarantee truth.” No: verify conclusions, methodology and sources.

• “Bedrock is identical to the Anthropic API and guarantees compliance.” No: check identity, contract, capabilities and regions.

CHAPTER 7 / FOUNDATIONS

## 11 · Checkpoint and review

### Handbook checkpoint

You have an identical long document and frequently changing questions. Which optimization should you try? Prompt Caching, if the document fits the Context Window and reuse conditions hold. Inspect cache counters. Files API reduces transfer, Extended Thinking does not address prefill cost, and a stronger model does not solve the problem. RAG is an alternative if the document is too large or retrieval substantially reduces context.

| Question | Answer |
| --- | --- |
| What is cached? | Prefix processing, not the answer |
| Who sets the breakpoint? | Developer or automatic caching |
| How? Is the marked block included? | cache_control; yes |
| Can I cache a User Prompt? | Yes; role does not determine caching |
| Can system be dynamic? | Yes, after the breakpoint |
| Can I change the question? | Yes, after the breakpoint |
| Ephemeral? | Temporary, not permanent |
| Who decides TTL? | Developer among supported durations |
| Default / alternative? | 5m / 1h, where supported |
| Does a hit refresh TTL? | Yes, from request start |
| Must I resend the prompt? | Yes, or API-supported references |
| Does it enlarge context? Cache answers? | No / no |
| Redacted Thinking? | Opaque encrypted block; do not modify |

Key principle. Mental rule: everything up to and including the breakpoint must match the stored prefix to reuse it. Everything after it may change without invalidating that prefix, all else being equal.

These are instructional questions and a checkpoint adapted from the handbook, not actual Professional exam questions. The goal is to identify the cause and choose the simplest mechanism that meets the requirement.

RIFERIMENTI / REFERENCES

## Sources and version notes

Basis: Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, chapter 7, pp. 27–32. The four visual Foundations cards 09–12 were also used (models/Thinking, caching, files/code execution, cloud). The conversation’s explanations, IRIS examples, simulators and diagrams have been consolidated and translated.

Official documentation consulted on December 4, 2026 to distinguish principles from changing specifications. Snippets use fictitious IDs, partial payloads and placeholders; they were not executed against remote APIs. Cost examples are illustrative, not a commercial price list.

[S1] Prompt caching · https://platform.claude.com/docs/en/build-with-claude/prompt-caching

[S2] Thinking · https://platform.claude.com/docs/en/build-with-claude/thinking

[S3] Extended thinking · https://platform.claude.com/docs/en/build-with-claude/extended-thinking

[S4] Pricing · https://platform.claude.com/docs/en/about-claude/pricing

[S5] PDF support · https://platform.claude.com/docs/en/build-with-claude/pdf-support

[S6] Citations · https://platform.claude.com/docs/en/build-with-claude/citations

[S7] Files API · https://platform.claude.com/docs/en/build-with-claude/files

[S8] Code execution tool · https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool

[S9] Claude Models on Google Cloud · https://platform.claude.com/docs/en/build-with-claude/claude-models-on- google-cloud/overview

[S10] AWS – Inference using Converse API · https://docs.aws.amazon.com/bedrock/latest/userguide/conversation- inference.html

[S11] AWS – Inference profile destinations · https://docs.aws.amazon.com/bedrock/latest/userguide/inference- profiles-support.html

[S12] Claude API overview · https://platform.claude.com/docs/en/api/overview

Technical extension · not an exam priority. The Foundations handbook is not the Professional exam blueprint. Priority labels are instructional: consult the applicable Exam Guide for official domains, weights and objectives.

STUDY GUIDE

</source-material>
