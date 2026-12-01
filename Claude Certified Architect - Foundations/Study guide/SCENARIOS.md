# Self-assessment scenarios

[← Guide](README.md) · [Decision matrix](DECISIONS.md)

Original exercises created for this guide. **These are not exam questions or questions extracted from repository quizzes.** Choose an intervention and justify it before opening each solution. Understanding includes explaining why the alternatives do not solve the problem.

## 1. The forgotten follow-up

The first answer analyzes a contract. Asked “And what are the exceptions?”, the model answers generically. A) Increase temperature. B) Send the relevant conversation context. C) Enable prompt caching without changing messages.

<details><summary>Solution</summary>

**B.** The Messages API does not implicitly retrieve the conversation. Temperature changes sampling; caching reuses resubmitted input without supplying missing information. Include the source and the follow-up's antecedent within budget. [Review](01-api-context-output.md).

</details>

## 2. Perfect JSON, wrong data

An extractor always returns the correct schema but assigns 0 to absent amounts. A) Another JSON parser. B) Lower temperature as the only change. C) An explicit missing-data rule, examples, and source-grounded semantic checks.

<details><summary>Solution</summary>

**C.** This confuses “zero” with “not present.” Parsing does not distinguish the meanings, and lower temperature may stabilize the same error. Define an allowed representation, such as `null` if the schema permits it, and evaluate absent-amount cases. [Review](01-api-context-output.md).

</details>

## 3. Two tools, one result

A response contains text and two `tool_use` blocks. The backend executes the first and sends only its result as an assistant string. A) Fix dispatch and the message contract. B) Change models. C) Remove explanatory model text.

<details><summary>Solution</summary>

**A.** Preserve assistant content, handle every call, and return user tool results with matching `tool_use_id` values. A different model or removing explanatory text does not fix missing IDs or incorrectly placed blocks. [Review](03-tool-use.md).

</details>

## 4. Payment timeout

A payment tool times out after contacting the provider. A) Repeat until success arrives. B) Assume failure. C) Verify state using identifiers/idempotency before retrying.

<details><summary>Solution</summary>

**C.** The timeout concerns observation; it does not prove the side effect never occurred. A can duplicate payment, and B can report false state. This is an engineering application of observation and error handling. [Review](03-tool-use.md).

</details>

## 5. Missing incident identifier

Vector search finds reliability discussions but misses the document containing the exact incident ID. A) Enable thinking only in the generator. B) Add lexical/BM25 search alongside vector retrieval. C) Add examples of the desired answer tone.

<details><summary>Solution</summary>

**B.** A rare identifier provides a useful lexical signal. Thinking and style do not repair missing evidence. Also inspect tokenization and filters: hybrid search cannot guarantee success if the document is not indexed. [Review](04-rag-search.md).

</details>

## 6. Different scoring scales

You need to combine BM25 and cosine-similarity results. A) Add the raw scores. B) Use whichever list has the largest maximum number. C) Fuse rankings with RRF and consistent chunk IDs.

<details><summary>Solution</summary>

**C.** The scales are not directly comparable. RRF combines positions; its damping parameter is not the number of results to show. A and B may merely favor one numerical scale. [Review](04-rag-search.md).

</details>

## 7. Correct evidence outside the top three

The useful candidate ranks 15th out of 30 retrieved chunks; generation receives only the top three. A) Rerank candidates before final selection. B) Increase only output tokens. C) Cache the inadequate prompt.

<details><summary>Solution</summary>

**A.** Evidence exists, but ordering does not sufficiently reflect intent. Evaluate the reranker's cost and improvement. B does not add input evidence, and C accelerates insufficient input. If the document were absent from the 30 candidates, reranking alone could not find it. [Review](04-rag-search.md).

</details>

## 8. A paragraph without a subject

A chunk says “this increase” without identifying the metric, period, or organization. A) Add document context before indexing and verify the enrichment. B) Only reorder equally ambiguous chunks. C) Always request longer answers.

<details><summary>Solution</summary>

**A**, or fix chunk boundaries if the context is adjacent. Contextual retrieval enriches chunks during ingestion; reranking instead works on query candidates. Longer answers cannot recover information never supplied. [Review](04-rag-search.md).

</details>

## 9. Known process, expensive autonomy

A report always requires extraction, numerical checks, and writing in the same order. An agent keeps exploring tools without improving the result. A) Use a workflow with explicit steps and gates. B) Add more generic tools and remove limits. C) Allow more turns per request.

<details><summary>Solution</summary>

**A.** The path is known; dynamically choosing steps adds variability without a demonstrated need. B and C broaden action space and cost. A bounded agentic phase remains possible for genuinely unpredictable research. [Review](05-workflows-agents.md).

</details>

## 10. Fan-out or routing?

Requests belong to known categories: technical support or billing, each with different tools. You want to avoid unnecessary work. A) Always send to every specialist and aggregate. B) Classify and choose the relevant pipeline, handling ambiguity. C) Give every tool to one generic request.

<details><summary>Solution</summary>

**B.** This is routing. A is parallelization, appropriate when multiple independent analyses are actually needed. C may work, but does not inherently provide the required specialization and boundary. Evaluate the router, including uncertain cases. [Review](05-workflows-agents.md).

</details>

## 11. User-selected document

The UI offers `@document` and inserts selected content into the prompt. A) Application-managed MCP resource. B) Mandatory MCP tool call on every turn. C) MCP prompt that automatically reads all documents.

<details><summary>Solution</summary>

**A.** The application controls context acquisition. B fits model-controlled selection instead. C confuses a message template with automatic execution and data acquisition. [Review](06-mcp.md).

</details>

## 12. The MCP server does not call Claude

`get_prompt('format', args)` returns messages but the document does not change. A) This can be expected: the host must send the messages to the model and handle any tools. B) The protocol is broken because every prompt must modify data. C) Calling `list_tools` is sufficient.

<details><summary>Solution</summary>

**A.** Fetching a template is distinct from executing its task. B attributes an effect the protocol does not guarantee; C discovers capabilities without invoking them. [Review](06-mcp.md).

</details>

## 13. Caching without hits

A long, otherwise identical system prompt begins with a different timestamp each time. Counters show writes rather than reads. A) Move variable content after a stable prefix and verify other caching rules. B) Upload a file and assume the issue is resolved. C) Lower temperature.

<details><summary>Solution</summary>

**A.** Reuse applies to a prefix under version-specific threshold and lifetime rules. Uploading and caching are separate mechanisms. Temperature does not make input identical. [Review](07-performance-cloud.md).

</details>

## 14. Action classifier versus bugs

A run in auto mode modifies only authorized files but introduces a bug. A) Impossible if auto mode works. B) Separate intent checks from behavioral verification through tests and diffs. C) Switch to bypass to improve correctness.

<details><summary>Solution</summary>

**B.** Permitting an action does not establish that resulting code is correct. A confuses two properties; C removes a control without adding verification. [Review](08-claude-code.md).

</details>

## 15. A prohibition in instructions

`CLAUDE.md` says “Do not publish to main.” You want a robust boundary. A) Repeat it in uppercase. B) Add only a PostToolUse hook reporting publication. C) Use relevant permissions/protections and preventive checks, retaining the instruction as guidance.

<details><summary>Solution</summary>

**C.** An after-the-fact check cannot prevent the effect. Enforcement must cover actual write paths; prompt repetition does not replace those controls. [Review](08-claude-code.md).

</details>

## 16. Migrating to Bedrock

A team copies a Messages API payload directly into `boto3.converse` and assumes server-tool parity. A) Add an adapter and explicitly verify capabilities. B) Change only the model ID. C) Increase the timeout.

<details><summary>Solution</summary>

**A.** Converse has its own fields and block structures. Verify identity, regions, inference profiles, and features. B and C do not fix a wrong contract or unsupported feature. [Review](07-performance-cloud.md).

</details>

## Self-assessment criteria

For each scenario, check whether you can choose the intervention, explain its mechanism, identify why the other options fail, and name a cost or additional verification. If you only know the letter, revisit the chapter. This exercise measures review of the guide; it does not estimate your chance of passing the exam.
