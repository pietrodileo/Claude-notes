# Chapter-section coverage

Every numbered chapter heading and subsection is mapped to a recap prompt. This is a topic and source map. The cards summarize the concepts rather than reproduce every source sentence or code listing. Source passages are included in each prompt for verification. The two learning-path supplements are outside the nine-chapter image set.

| Source line | Source heading | Prompt |
| --- | --- | --- |
| 38 | 1. API, context and structured outputs | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 42 | 01 API, context and structured outputs | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 44 | Replacement chapter for the Foundations handbook | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 54 | Chapter map | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 72 | 02 The Messages API contract | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 98 | Instructions, data and controls | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 113 | 03 Stateless API and multi-turn conversations | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 117 | First request (fragment) | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 133 | Incorrect second request | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 146 | Correct second request | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 174 | 04 Persistence, Context Window and management | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 210 | 05 Manual summary: creation and submission | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 230 | Summarizer output | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 237 | Next call with the summary | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 272 | 06 Compaction and structured state | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 289 | Native alternatives, not essential to this chapter | [01](prompts/ch01-01-messages-memory-and-verified-state.md) |
| 310 | 07 Prompt Caching: the mental model | [02](prompts/ch01-02-prompt-caching-reuses-prefix-computation.md) |
| 326 | HL7 scenario: three requests on the same manual | [02](prompts/ch01-02-prompt-caching-reuses-prefix-computation.md) |
| 338 | 08 Prompt Caching: Python requests and usage | [02](prompts/ch01-02-prompt-caching-reuses-prefix-computation.md) |
| 340 | Without caching | [02](prompts/ch01-02-prompt-caching-reuses-prefix-computation.md) |
| 354 | With an explicit breakpoint | [02](prompts/ch01-02-prompt-caching-reuses-prefix-computation.md) |
| 387 | 09 Prefixes and breakpoints: design | [02](prompts/ch01-02-prompt-caching-reuses-prefix-computation.md) |
| 395 | Incorrect: timestamp before the document | [02](prompts/ch01-02-prompt-caching-reuses-prefix-computation.md) |
| 405 | Correct: dynamic data after the breakpoint | [02](prompts/ch01-02-prompt-caching-reuses-prefix-computation.md) |
| 425 | 10 Multiple breakpoints and automatic caching | [03](prompts/ch01-03-cache-lifetime-cost-and-context-strategy.md) |
| 442 | Automatic caching: chat example | [03](prompts/ch01-03-cache-lifetime-cost-and-context-strategy.md) |
| 467 | 11 Multi-turn cache, TTL and diagnostics | [03](prompts/ch01-03-cache-lifetime-cost-and-context-strategy.md) |
| 487 | Why might caching fail? | [03](prompts/ch01-03-cache-lifetime-cost-and-context-strategy.md) |
| 495 | 12 Economics of Prompt Caching | [03](prompts/ch01-03-cache-lifetime-cost-and-context-strategy.md) |
| 524 | 13 Summary, caching, RAG and Files API | [03](prompts/ch01-03-cache-lifetime-cost-and-context-strategy.md) |
| 557 | 14 The response: Message and Content Blocks | [04](prompts/ch01-04-content-blocks-budgets-and-sampling.md) |
| 605 | 15 Budget, Context Window and Stop Reason | [04](prompts/ch01-04-content-blocks-budgets-and-sampling.md) |
| 636 | 16 Temperature and Softmax | [04](prompts/ch01-04-content-blocks-budgets-and-sampling.md) |
| 668 | 17 Tool Use: declaration and call | [05](prompts/ch01-05-tool-use-mcp-and-dynamic-exposure.md) |
| 708 | Response with two blocks | [05](prompts/ch01-05-tool-use-mcp-and-dynamic-exposure.md) |
| 735 | 18 Tool Use Loop: execution and results | [05](prompts/ch01-05-tool-use-mcp-and-dynamic-exposure.md) |
| 789 | 19 MCP, harness and the tool catalog | [05](prompts/ch01-05-tool-use-mcp-and-dynamic-exposure.md) |
| 797 | MCP discovery and invocation (JSON-RPC fragments) | [05](prompts/ch01-05-tool-use-mcp-and-dynamic-exposure.md) |
| 844 | 20 Dynamic exposure and authorization | [05](prompts/ch01-05-tool-use-mcp-and-dynamic-exposure.md) |
| 882 | 21 Streaming: responsiveness and integrity | [06](prompts/ch01-06-stream-events-into-a-complete-message.md) |
| 890 | Python SDK example | [06](prompts/ch01-06-stream-events-into-a-complete-message.md) |
| 913 | 22 Blocks and deltas: full SSE sequence | [06](prompts/ch01-06-stream-events-into-a-complete-message.md) |
| 962 | 23 Stream assembly and fine-grained streaming | [06](prompts/ch01-06-stream-events-into-a-complete-message.md) |
| 979 | Standard Tool Streaming vs Fine-Grained | [06](prompts/ch01-06-stream-events-into-a-complete-message.md) |
| 993 | 24 Fine-grained tool streaming: configuration | [06](prompts/ch01-06-stream-events-into-a-complete-message.md) |
| 1033 | Received incomplete fragment | [06](prompts/ch01-06-stream-events-into-a-complete-message.md) |
| 1047 | 25 Structured outputs: three quality layers | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1068 | Three wrong responses, for different reasons | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1085 | 26 Prompting, assistant prefilling and stop | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1087 | sequences | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1089 | Basic technique: prompt instructions | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1138 | 27 JSON Outputs: schema and constrained | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1140 | decoding | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1201 | 28 Strict tool use and JSON Schema | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1263 | 29 Tool choice and extraction tools | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1332 | 30 Extraction, required and missing values | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1334 | extract\_refund reply and backend consumption | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1360 | Validation: schema with optional reason | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1384 | 31 Tool choice and strict: independent controls | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1424 | Which mechanism should you choose? | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1439 | 32 Integrated scenario: from chat to refund | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1478 | 33 Revision: diagnosis and decision matrix | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1499 | Four questions to keep separate | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1512 | 34 Sources, compatibility and study priorities | [07](prompts/ch01-07-structured-outputs-and-independent-controls.md) |
| 1524 | 2. Prompt Engineering and Evaluation | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1528 | Prompt Engineering and Evaluation | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1536 | 1.1 • Clear and Direct: state the task | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1544 | 1.2 • Specificity: specify output and constraints | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1562 | Separate data, instructions and examples | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1564 | 1.3 • XML Tags | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1587 | 1.4 • Zero-shot, One-shot, Few-shot (Multi-shot) | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1612 | JSON, JSON Schema and the output contract | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1616 | 2.1 • Requesting JSON is not enough | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1629 | 2.2 • Define a JSON Schema | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1652 | Structured Outputs and Strict Tool Use | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1656 | 2.3 • JSON Outputs in the Claude Messages API | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1682 | 2.4 • JSON Outputs vs Strict Tool Use | [08](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) |
| 1695 | Evaluation: build a repeatable pipeline | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1715 | 3.1 • Baseline and success criteria | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1729 | Datasets and test execution | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1731 | 3.2 • Design an evaluation dataset | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1751 | 3.3 • Execution | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1767 | Graders: code, models and people | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1771 | 4.1 • Code-based Grading | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1794 | 4.2 • Model-based Grading (LLM-as-a-Judge) | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1813 | Rubrics, calibration and human grading | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1815 | 4.3 • Rubric: define the criterion | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1829 | 4.4 • Human Grading | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1833 | 4.5 • Compare grader types | [09](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) |
| 1848 | Syntax, schema and semantic evaluation | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1852 | 5.1 • Example: incorrect deadline | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1876 | 5.2 • Examples of technical checks | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1898 | Hard gates and results by category | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1900 | 6.1 • Do not hide failures in an average | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1919 | 6.2 • Inspect segments, not just totals | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1933 | Holdout set and dataset contamination | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1945 | 7.1 • Development set and holdout set | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1954 | 7.2 • A practical improvement sequence | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1968 | Error analysis: identify the bottleneck | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 1983 | 8.1 • Example: relative deadline | [10](prompts/ch02-03-gate-releases-and-diagnose-errors.md) |
| 2007 | AI Fluency: the 4D framework | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2017 | 9.1 • Delegation | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2021 | 9.2 • Description | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2025 | 9.3 • Discernment | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2029 | 9.4 • Diligence | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2033 | 9.5 • Automation, Augmentation, Agency | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2045 | Case study: complete simulation | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2049 | Prompt V1 | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2055 | Prompt V2 | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2087 | End-to-end case and exam decision matrix | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2089 | 10.1 • From extraction to release | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2093 | 10.2 • Decision matrix | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2118 | Checkpoint, sources and chapter scope | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2120 | 11.1 • Reasoned checkpoint | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2126 | 11.2 • How to use this chapter for certification | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2132 | 11.3 • Sources consulted | [11](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) |
| 2149 | 3. Tool Use: contract, execution and errors | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2153 | 3. Tool Use: contract, execution and errors | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2159 | 1. Why do we need tools? | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2181 | 2. The tool contract | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2215 | OpenAPI analogy | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2229 | 2.1 Descriptions and arguments | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2233 | Example: patient lookup | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2255 | Unambiguous arguments | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2269 | 3. Tool Use Loop: first request | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2273 | Step 1 – Backend request | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2292 | Step 2 – Claude response | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2326 | 3.1 Execution and second request | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2328 | Step 3 – The backend executes | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2346 | Step 4 – The Tool Result | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2367 | Step 5 – Final response | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2386 | 4. The full loop and subsequent turns | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2396 | Example: finding an earlier visit | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2410 | 4.1 Dispatcher: Python pseudocode | [12](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) |
| 2456 | 5. Tool Choice | [13](prompts/ch03-02-tool-choice-parallelism-and-batching.md) |
| 2482 | When to choose each mode? | [13](prompts/ch03-02-tool-choice-parallelism-and-batching.md) |
| 2488 | 5.1 Structured extraction with Tool Use | [13](prompts/ch03-02-tool-choice-parallelism-and-batching.md) |
| 2529 | Strict Tool Use and Structured Outputs | [13](prompts/ch03-02-tool-choice-parallelism-and-batching.md) |
| 2544 | 6. Parallel Tool Use: multiple calls | [13](prompts/ch03-02-tool-choice-parallelism-and-batching.md) |
| 2599 | 6.1 Dependencies and latency | [13](prompts/ch03-02-tool-choice-parallelism-and-batching.md) |
| 2630 | 6.2 Custom Batch Tool and Message Batches | [13](prompts/ch03-02-tool-choice-parallelism-and-batching.md) |
| 2664 | Inconsistency in the original tutorial | [13](prompts/ch03-02-tool-choice-parallelism-and-batching.md) |
| 2678 | 7. Error Handling and recovery | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2728 | 7.1 Classifying errors | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2730 | Useful versus generic errors | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2739 | Recovery strategy | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2756 | 8. Timeout, Retry and Idempotency | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2770 | Idempotency Key | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2788 | 9. Security, validation and authorization | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2809 | Tool Allowlist: explicit dispatcher | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2821 | Authorization: identity from the runtime | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2833 | 9.1 Business rules and trust boundaries | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2848 | Tool results as untrusted data | [14](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) |
| 2856 | 10. Fine-grained Tool Streaming | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 2888 | 11. Client Tools and Server Tools | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 2906 | Computer Use | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 2910 | Web Search and Code Execution | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 2916 | 12. Tool Use and deterministic calculations | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 2938 | Handbook example: returning an order | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 2944 | 13. End-to-end example: rescheduling a visit | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 2970 | 14. Study decision matrix | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 2990 | 15. Handbook checkpoint | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 2998 | 16. Review sheet | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 3018 | Connection to other chapters | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 3033 | Sources and chapter scope | [15](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) |
| 3073 | Chapter 4 — RAG, Hybrid Search and context quality | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3079 | 1. RAG: the problem to solve | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3089 | 1.1 Full Context or RAG? | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3102 | 2. Two pipelines: offline and online | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3110 | 2.1 Ingestion | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3139 | 2.2 Query Time: a concrete API message | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3159 | 3. Chunking | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3163 | 3.1 Example: rule and exception | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3173 | 3.2 Strategies | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3188 | 4. Embeddings and Vector Search | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3198 | 4.1 Voyage AI: who does what? | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3226 | 4.2 Cosine Similarity and Cosine Distance | [16](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) |
| 3243 | 5. Lexical Search and BM25 | [17](prompts/ch04-02-lexical-hybrid-and-contextual-retrieval.md) |
| 3267 | 6. Hybrid Search, Deduplication and Fusion | [17](prompts/ch04-02-lexical-hybrid-and-contextual-retrieval.md) |
| 3294 | 7. Reciprocal Rank Fusion (RRF) | [17](prompts/ch04-02-lexical-hybrid-and-contextual-retrieval.md) |
| 3333 | 8. Reranking | [17](prompts/ch04-02-lexical-hybrid-and-contextual-retrieval.md) |
| 3349 | 8.1 Claude as a Reranker | [17](prompts/ch04-02-lexical-hybrid-and-contextual-retrieval.md) |
| 3384 | 9. Contextual Retrieval | [17](prompts/ch04-02-lexical-hybrid-and-contextual-retrieval.md) |
| 3457 | 10. Contextual Retrieval vs Reranking | [18](prompts/ch04-03-rag-agentic-search-and-evidence-metrics.md) |
| 3471 | 11. RAG and Agentic Search | [18](prompts/ch04-03-rag-agentic-search-and-evidence-metrics.md) |
| 3522 | 12. Evaluation and diagnosis | [18](prompts/ch04-03-rag-agentic-search-and-evidence-metrics.md) |
| 3532 | 12.1 Precision@K, Recall@K, MRR and Faithfulness | [18](prompts/ch04-03-rag-agentic-search-and-evidence-metrics.md) |
| 3550 | 12.2 Precision, Recall and Accuracy are not synonyms | [18](prompts/ch04-03-rag-agentic-search-and-evidence-metrics.md) |
| 3571 | 12.3 Trade-off and static Top-K simulator | [19](prompts/ch04-04-top-k-access-and-the-index-lifecycle.md) |
| 3588 | 13. Security, authorization and index lifecycle | [19](prompts/ch04-04-top-k-access-and-the-index-lifecycle.md) |
| 3603 | 14. Exam-oriented decision matrix | [19](prompts/ch04-04-top-k-access-and-the-index-lifecycle.md) |
| 3622 | 15. Checkpoint and exam-style exercise | [19](prompts/ch04-04-top-k-access-and-the-index-lifecycle.md) |
| 3636 | 16. Architectural summary | [19](prompts/ch04-04-top-k-access-and-the-index-lifecycle.md) |
| 3660 | Sources and scope | [19](prompts/ch04-04-top-k-access-and-the-index-lifecycle.md) |
| 3674 | Workflows and agents: how much autonomy is useful? | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3678 | From components to architecture | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3692 | 1. Workflow vs agent: IRIS example | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3694 | Workflow: code defines the steps | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3706 | Agent: goal and tools | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3736 | 2. The core patterns | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3754 | 3. Prompt chaining: from contract to report | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3758 | A monolithic prompt | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3770 | First call: extraction | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3792 | 3.1 Gates, context and independent calls | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3794 | Second call: analysis | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3809 | Third call: report | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3820 | Gate: intermediate check | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3841 | 4. Parallelization: independent reviews | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3876 | 4.1 Latency, costs and variations | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3892 | Further study: sectioning and voting | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3905 | 5. Routing: choose the right branch | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3938 | 5.1 Model routing and model selection | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3948 | Routing vs parallelization | [20](prompts/ch05-01-workflow-patterns-and-control-flow.md) |
| 3961 | 6. Evaluator-optimizer: feedback at runtime | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 3969 | Example: REST API technical documentation | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 3996 | 6.1 Revision, CAD and evaluation | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4015 | Handbook example: image → CAD | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4034 | 7. Agent loop: decide, act, observe | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4042 | Example: HL7 Production error | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4062 | 7.1 API messages: HL7 investigation | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4064 | Iteration 1 — read the trace | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4086 | Iteration 2 — inspect the code | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4109 | 7.2 From diagnosis to the application loop | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4111 | Iteration 3 and final response | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4122 | Pseudocode: agent loop with client tools | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4150 | 8. Tool design and observations | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4152 | Specific or composable tools? | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4164 | Environmental feedback and ground truth | [21](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) |
| 4185 | 9. Streaming: what does end_turn really mean? | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4189 | Case 1 — simple conversation | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4216 | 9.1 One user message, five API calls | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4238 | 10. Stop reasons and end of the agent run | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4250 | Basic loop: end_turn as the normal exit | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4266 | Further study: server tools and pause_turn | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4272 | 11. Stop conditions: two layers of control | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4276 | Layer 1 — communicate them in the system prompt | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4298 | Layer 2 — runtime configuration | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4316 | 11.1 If Claude returns end_turn too early | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4351 | 11.2 Robust loop and observable criteria | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4384 | Deterministic verification of success conditions | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4404 | 11.3 Run states, recovery and escalation | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4418 | Repeated failures and writes with unknown outcomes | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4426 | Further study: stop_sequences are not stop conditions | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4439 | 11.4 Who controls what? | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4452 | How to choose the conditions | [22](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) |
| 4462 | 12. Hybrid architecture: workflow + agent | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4472 | RAG as an agent tool | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4486 | 12.1 Handbook example: returns and complaints | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4488 | Standard path | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4502 | Exception: contradictory documents | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4525 | 13. Orchestrator-workers and multi-agent systems | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4545 | 14. Decision matrix and pattern selection | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4566 | 15. Common mistakes and checkpoint | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4581 | Handbook checkpoint (p. 22) | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4585 | Connection to earlier chapters | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4591 | 16. Summary and sources | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4605 | Sources and study scope | [23](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) |
| 4618 | MCP: integration, primitives and responsibilities | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4624 | 1. Why MCP exists | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4636 | 2. Host, Client and Server | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4642 | 2.1 MCP Host | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4646 | 2.2 MCP Client | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4650 | 2.3 MCP Server | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4662 | 3. Tool Use and MCP | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4666 | Without MCP | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4675 | With MCP | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4685 | Responsibility boundaries | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4689 | 4. Worked example: message sequence | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4699 | Step 1 — Initialization / discovery | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4705 | 4.1. Tool discovery and model request | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4707 | Step 2 — Client lists Tools | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4746 | Step 3 — Host sends Tools to Claude | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4768 | 4.2. From model decision to backend | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4770 | Step 4 — Claude requests the Tool | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4791 | Step 5 — Client invokes the MCP server | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4809 | Step 6 — Server returns the result | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4829 | 4.3. Returning to Claude and handling results | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4831 | Step 7 — Host builds tool_result | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4848 | Step 8 — Claude generates the final response | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4865 | If something goes wrong | [24](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) |
| 4878 | 5. The three MCP primitives | [25](prompts/ch06-02-mcp-tools-resources-and-prompts.md) |
| 4886 | 6. MCP Tools — Model-controlled | [25](prompts/ch06-02-mcp-tools-resources-and-prompts.md) |
| 4913 | 7. MCP Resources: selected context | [25](prompts/ch06-02-mcp-tools-resources-and-prompts.md) |
| 4963 | 7.1. Direct Resources and Resource Templates | [25](prompts/ch06-02-mcp-tools-resources-and-prompts.md) |
| 4982 | When to choose a Resource or a Tool? | [25](prompts/ch06-02-mcp-tools-resources-and-prompts.md) |
| 4988 | Handbook checkpoint | [25](prompts/ch06-02-mcp-tools-resources-and-prompts.md) |
| 4992 | 8. MCP Prompts: reusable procedures | [25](prompts/ch06-02-mcp-tools-resources-and-prompts.md) |
| 5037 | 9. Same document, three interfaces | [25](prompts/ch06-02-mcp-tools-resources-and-prompts.md) |
| 5054 | Can they coexist in the same conversation? | [25](prompts/ch06-02-mcp-tools-resources-and-prompts.md) |
| 5060 | 10. Implementing with FastMCP | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5102 | 11. Transport: stdio and HTTP | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5112 | 11.1 stdio | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5120 | 11.2 Streamable HTTP | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5133 | 12. MCP Inspector and troubleshooting | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5137 | Example test | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5155 | 13. Security: authorization and Least Privilege | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5164 | 13.1 Authentication vs Authorization | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5173 | 13.2 Least Privilege | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5187 | 13.3. Prompt Injection, trust boundaries, and routing | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5189 | Prompt Injection through MCP | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5206 | 13.4 Tool name conflicts | [26](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) |
| 5227 | 14. MCP, RAG, Tool Use, and agents | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5252 | 15. Practice scenarios | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5256 | 1. A user selects a document through autocomplete and wants it included in the context. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5260 | 2. Claude must independently select which documents to search during an investigation. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5264 | 3. A company wants a standardized ticket-review procedure. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5268 | 4. An MCP tool always returns an error. The team proposes a more powerful model. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5272 | 5. An agent must query the production database without being able to modify it. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5276 | 6. Three AI applications must use the same enterprise integration. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5280 | 7. Two MCP servers expose a tool with the same name. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5284 | 16. Revision and key principles | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5301 | Five principles to remember | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5303 | MCP and Tool Use are complementary. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5307 | Claude is not the MCP client. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5311 | Primitives differ by control. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5315 | MCP does not guarantee security. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5319 | Diagnose before changing the model. | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5323 | 17. Glossary, versions, and sources | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5339 | Sources and scope | [27](prompts/ch06-04-mcp-in-the-complete-application.md) |
| 5361 | Models, Thinking, Prompt Caching, documents and cloud | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5378 | How to use this chapter | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5388 | 1 · Model Selection | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5398 | Example: InterSystems IRIS assistant | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5422 | 1.1 · Model Escalation and real cost | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5430 | Static version of the chat simulator | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5450 | 2 · Extended Thinking | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5456 | IRIS example: duplicate HL7 messages | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5460 | Explicit-budget configuration (historical) | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5477 | 2.1 · Thinking and Redacted Thinking blocks | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5512 | 2.2 · Thinking with Tool Use | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5532 | Diagnose the problem before enabling Thinking | [28](prompts/ch07-01-model-selection-and-extended-thinking.md) |
| 5546 | 3 · Prompt Caching: the mechanism | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5552 | Prefill and Decode | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5558 | Numerical example | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5573 | 3.1 · Why is it a stable prefix? | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5590 | Logical order in the Messages API | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5600 | 3.2 · Explicit Cache Breakpoint | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5636 | 3.3 · Multiple breakpoints and Automatic Caching | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5651 | Automatic Caching | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5670 | 3.4 · Ephemeral and Time To Live | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5682 | TTL refreshes on reuse | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5699 | 3.5 · System and User Prompt: where to put the time? | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5723 | A User Prompt can also be stable | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5739 | 3.6 · Cache Hit, Miss and static simulator | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5757 | 3.7 · Verify caching and estimate costs | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5793 | 3.8 · Cost simulator and comparison with RAG | [29](prompts/ch07-02-design-and-measure-prompt-caching.md) |
| 5821 | 4 · Multimodal Input: images and PDFs | [30](prompts/ch07-03-documents-citations-files-and-code-execution.md) |
| 5855 | 5 · Citations: provenance and correctness | [30](prompts/ch07-03-documents-citations-files-and-code-execution.md) |
| 5883 | 6 · Files API: reuse files | [30](prompts/ch07-03-documents-citations-files-and-code-execution.md) |
| 5919 | 7 · Code Execution: execute, do not simulate | [30](prompts/ch07-03-documents-citations-files-and-code-execution.md) |
| 5925 | CSV example: IRIS message durations | [30](prompts/ch07-03-documents-citations-files-and-code-execution.md) |
| 5961 | 7.1 · Data, results and artifacts | [30](prompts/ch07-03-documents-citations-files-and-code-execution.md) |
| 5984 | 8 · Cloud Deployment: API, Vertex AI, Bedrock | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 5998 | Anthropic API (direct) | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6010 | Google Vertex AI (Google managed) | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6024 | 8.1 · Amazon Bedrock and Provider Adapter | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6039 | Tool Use: same idea, different format | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6068 | 8.2 · Data residency, security and compatibility | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6076 | Deployment checklist | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6094 | 9 · Integrated scenario: AI assistant for IRIS | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6111 | 9.1 · How to assemble the assistant prompt | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6117 | Handbook scenario: support pipeline | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6125 | 10 · Exam decision matrix | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6144 | Common misconceptions | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6160 | 11 · Checkpoint and review | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6162 | Handbook checkpoint | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6188 | Sources and version notes | [31](prompts/ch07-04-deployment-providers-and-integrated-design.md) |
| 6222 | Claude Code: context, enforcement and automation | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6228 | Study roadmap | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6248 | How to use this chapter | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6258 | 1. Claude Code as an agentic runtime | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6262 | Example: an IRIS REST endpoint | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6268 | Four complementary mechanisms | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6281 | 2. CLAUDE.md: instructions, not permissions | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6285 | Project example | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6304 | Why it is not a security boundary | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6312 | 3. Instruction scopes and imports | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6318 | Organizational examples | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6329 | @path imports | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6344 | 4. Skills and Progressive Disclosure | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6350 | Example: Pull Request verification | [32](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) |
| 6375 | 5. Hooks: the lifecycle | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6388 | Results and responsibilities | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6396 | 6. PreToolUse and PostToolUse | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6402 | Simplified Hook JSON input | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6412 | Illustrative JSON response | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6432 | 7. Stop and SessionStart | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6438 | Stop is not an absolute completion guarantee | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6442 | SessionStart: reinject important decisions | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6459 | 8. Permission Modes and Bypass Permissions | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6489 | 9. Isolation, verification and Plugins | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6495 | Plugins: component distribution | [33](prompts/ch08-02-hooks-permissions-and-real-isolation.md) |
| 6513 | 10. Long sessions and Context Compaction | [34](prompts/ch08-03-long-sessions-compaction-and-rewind.md) |
| 6539 | Goals and repetition | [34](prompts/ch08-03-long-sessions-compaction-and-rewind.md) |
| 6547 | 11. Rewind, checkpointing and Prompt Cache | [34](prompts/ch08-03-long-sessions-compaction-and-rewind.md) |
| 6551 | Simulation: three states and one external side effect | [34](prompts/ch08-03-long-sessions-compaction-and-rewind.md) |
| 6565 | What does not roll back | [34](prompts/ch08-03-long-sessions-compaction-and-rewind.md) |
| 6573 | 12. Git Worktrees: the mental model | [35](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) |
| 6581 | Example: two terminals in the same repository | [35](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) |
| 6598 | 13. Worktrees on disk: branches, setup and cleanup | [35](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) |
| 6623 | Which commit do they start from? | [35](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) |
| 6631 | Listing and manual removal | [35](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) |
| 6644 | 14. Worktrees: push and merge | [35](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) |
| 6656 | Option A: completely local merge | [35](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) |
| 6676 | 15. Conflicts and coordination between agents | [35](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) |
| 6688 | Independent sessions or Subagents? | [35](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) |
| 6706 | 16. Headless Mode (-p) and Bare Mode (--bare) | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6721 | Three IRIS examples | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6741 | 17. Bare Mode: operational details and risks | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6745 | Two decisive consequences | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6756 | Script-friendly output | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6768 | 18. Choosing an automation runtime | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6791 | 19. Code Review, CI and independent verification | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6807 | Trust, but verify | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6821 | 20. Integrated example: automated IRIS diagnosis | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6843 | 21. Decision matrix and checkpoint | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6865 | Handbook checkpoint (p. 37) | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6873 | 22. References, limits and final model | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6877 | Remember | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6881 | Sources and scope | [36](prompts/ch08-05-headless-bare-and-automated-verification.md) |
| 6905 | Architecture Walkthrough: designing a complete AI application | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 6911 | 1. The scenario: customer support | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 6917 | 2. Overall architecture | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 6925 | 3–4. Identity and state management | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 6939 | Authentication and authorization (chapter 1) | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 6963 | 4. Application State vs Conversation Context | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 7002 | 5. Workflow or Agent? | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 7022 | 6. When to use a Bounded Agent | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 7044 | 7–8. Evidence: Full Context or RAG? | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 7060 | Hybrid Search, RRF and Reranking (chapter 4) | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 7070 | 8–9. Complete evidence and tool contracts | [37](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) |
| 7076 | Tool Use (chapters 3 and 6) | [38](prompts/ch09-02-tools-business-rules-and-approved-actions.md) |
| 7087 | Message 1 – Application → Claude | [38](prompts/ch09-02-tools-business-rules-and-approved-actions.md) |
| 7110 | 9. The Tool Loop: messages and runtime | [38](prompts/ch09-02-tools-business-rules-and-approved-actions.md) |
| 7112 | Message 2 – Claude → Application | [38](prompts/ch09-02-tools-business-rules-and-approved-actions.md) |
| 7135 | Message 3 – Application → Claude | [38](prompts/ch09-02-tools-business-rules-and-approved-actions.md) |
| 7173 | 10. Where does MCP fit? | [38](prompts/ch09-02-tools-business-rules-and-approved-actions.md) |
| 7202 | 11. Business Rules and deterministic calculation | [38](prompts/ch09-02-tools-business-rules-and-approved-actions.md) |
| 7242 | 12–13. Structured Outputs and approval | [38](prompts/ch09-02-tools-business-rules-and-approved-actions.md) |
| 7267 | Human-in-the-loop: information vs action | [38](prompts/ch09-02-tools-business-rules-and-approved-actions.md) |
| 7284 | 14. Error handling: timeout and idempotency | [39](prompts/ch09-03-reliability-release-gates-and-cost.md) |
| 7311 | 15–16. Evaluation and regressions | [39](prompts/ch09-03-reliability-release-gates-and-cost.md) |
| 7333 | Overall accuracy: A 92% · B 95% | [39](prompts/ch09-03-reliability-release-gates-and-cost.md) |
| 7343 | 17–18. Model Selection and Prompt Caching | [39](prompts/ch09-03-reliability-release-gates-and-cost.md) |
| 7358 | Prompt Caching (chapter 7) | [39](prompts/ch09-03-reliability-release-gates-and-cost.md) |
| 7377 | 19. Claude Code: implementation and release | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7401 | 20. Diagnose before optimizing | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7411 | Case A — The exception is not retrieved | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7419 | Case B — The exception is a candidate but not in context | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7432 | 20. Diagnose before optimizing (continued) | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7434 | Case C — Claude receives the exception but ignores it | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7443 | Case D — Claude understands the policy, the backend rejects it | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7464 | 21. How all chapters fit together | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7478 | Fundamental principle of Foundations | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7488 | 22. Decision matrix for exam review | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7516 | 23. Checkpoint: exam-style question | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7530 | Answer and reasoning | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
| 7536 | Sources and exam scope | [40](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) |
