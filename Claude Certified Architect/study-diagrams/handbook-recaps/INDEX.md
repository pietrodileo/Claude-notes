# Architect handbook recap prompts

40 standalone English image-generation prompts and 40 generated PNG cards for the nine updated handbook chapters. Each prompt includes the visual specification, composition, exact visible copy, source passage and placement notes. All images are 1536 × 1024 pixels and passed a first visual layout scan. The full-size copy should be proofread against each prompt before publication.

## Generation handoff

1. The 40 PNGs are ready in `images/`, with matching generation prompts for reproducibility.
2. The supplied release-gates infographic is preserved as [style-reference.png](style-reference.png).
3. Before publication, proofread each rendered word and technical label against the approved copy. Then add the chapter groups to both Markdown handbooks and regenerate the PDFs. The same English artwork is intended for both language editions.

Each chapter has 4 images, except Chapter 1 with 7 and Chapter 8 with 5. All 40 cards use the user's reference palette, icon style and dense illustrated-page layout. Core concepts and handbook teaching extensions are summarized from the updated English handbook. API details and historical examples remain tied to its source edition. These prompts are original study aids and make no claim about official exam questions or weighting.

[Complete section-to-prompt map](COVERAGE.md)

| Overall | Chapter | In chapter | Standalone prompt | Generated image | Source lines |
| --- | --- | --- | --- | --- |
| 01 | 1 | 1/7 | [MESSAGES, MEMORY AND VERIFIED STATE](prompts/ch01-01-messages-memory-and-verified-state.md) | [PNG](images/ch01-01-messages-memory-and-verified-state.png) | 38–309 |
| 02 | 1 | 2/7 | [PROMPT CACHING REUSES PREFIX COMPUTATION](prompts/ch01-02-prompt-caching-reuses-prefix-computation.md) | [PNG](images/ch01-02-prompt-caching-reuses-prefix-computation.png) | 310–424 |
| 03 | 1 | 3/7 | [CACHE LIFETIME, COST AND CONTEXT STRATEGY](prompts/ch01-03-cache-lifetime-cost-and-context-strategy.md) | [PNG](images/ch01-03-cache-lifetime-cost-and-context-strategy.png) | 425–556 |
| 04 | 1 | 4/7 | [CONTENT BLOCKS, BUDGETS AND SAMPLING](prompts/ch01-04-content-blocks-budgets-and-sampling.md) | [PNG](images/ch01-04-content-blocks-budgets-and-sampling.png) | 557–667 |
| 05 | 1 | 5/7 | [TOOL USE, MCP AND DYNAMIC EXPOSURE](prompts/ch01-05-tool-use-mcp-and-dynamic-exposure.md) | [PNG](images/ch01-05-tool-use-mcp-and-dynamic-exposure.png) | 668–881 |
| 06 | 1 | 6/7 | [STREAM EVENTS INTO A COMPLETE MESSAGE](prompts/ch01-06-stream-events-into-a-complete-message.md) | [PNG](images/ch01-06-stream-events-into-a-complete-message.png) | 882–1046 |
| 07 | 1 | 7/7 | [STRUCTURED OUTPUTS AND INDEPENDENT CONTROLS](prompts/ch01-07-structured-outputs-and-independent-controls.md) | [PNG](images/ch01-07-structured-outputs-and-independent-controls.png) | 1047–1523 |
| 08 | 2 | 1/4 | [WRITE A CLEAR PROMPT AND OUTPUT CONTRACT](prompts/ch02-01-write-a-clear-prompt-and-output-contract.md) | [PNG](images/ch02-01-write-a-clear-prompt-and-output-contract.png) | 1524–1694 |
| 09 | 2 | 2/4 | [BUILD A REPEATABLE EVALUATION PIPELINE](prompts/ch02-02-build-a-repeatable-evaluation-pipeline.md) | [PNG](images/ch02-02-build-a-repeatable-evaluation-pipeline.png) | 1695–1847 |
| 10 | 2 | 3/4 | [GATE RELEASES AND DIAGNOSE ERRORS](prompts/ch02-03-gate-releases-and-diagnose-errors.md) | [PNG](images/ch02-03-gate-releases-and-diagnose-errors.png) | 1848–2006 |
| 11 | 2 | 4/4 | [AI FLUENCY AND END-TO-END VERIFICATION](prompts/ch02-04-ai-fluency-and-end-to-end-verification.md) | [PNG](images/ch02-04-ai-fluency-and-end-to-end-verification.png) | 2007–2148 |
| 12 | 3 | 1/4 | [TOOL CONTRACTS AND THE COMPLETE LOOP](prompts/ch03-01-tool-contracts-and-the-complete-loop.md) | [PNG](images/ch03-01-tool-contracts-and-the-complete-loop.png) | 2149–2455 |
| 13 | 3 | 2/4 | [TOOL CHOICE, PARALLELISM AND BATCHING](prompts/ch03-02-tool-choice-parallelism-and-batching.md) | [PNG](images/ch03-02-tool-choice-parallelism-and-batching.png) | 2456–2677 |
| 14 | 3 | 3/4 | [TOOL ERRORS, SAFE RETRIES AND AUTHORIZATION](prompts/ch03-03-tool-errors-safe-retries-and-authorization.md) | [PNG](images/ch03-03-tool-errors-safe-retries-and-authorization.png) | 2678–2855 |
| 15 | 3 | 4/4 | [EXECUTION RUNTIMES AND END-TO-END TOOLS](prompts/ch03-04-execution-runtimes-and-end-to-end-tools.md) | [PNG](images/ch03-04-execution-runtimes-and-end-to-end-tools.png) | 2856–3072 |
| 16 | 4 | 1/4 | [RAG INGESTION, CHUNKING AND VECTOR SEARCH](prompts/ch04-01-rag-ingestion-chunking-and-vector-search.md) | [PNG](images/ch04-01-rag-ingestion-chunking-and-vector-search.png) | 3073–3242 |
| 17 | 4 | 2/4 | [LEXICAL, HYBRID AND CONTEXTUAL RETRIEVAL](prompts/ch04-02-lexical-hybrid-and-contextual-retrieval.md) | [PNG](images/ch04-02-lexical-hybrid-and-contextual-retrieval.png) | 3243–3456 |
| 18 | 4 | 3/4 | [RAG, AGENTIC SEARCH AND EVIDENCE METRICS](prompts/ch04-03-rag-agentic-search-and-evidence-metrics.md) | [PNG](images/ch04-03-rag-agentic-search-and-evidence-metrics.png) | 3457–3570 |
| 19 | 4 | 4/4 | [TOP-K, ACCESS AND THE INDEX LIFECYCLE](prompts/ch04-04-top-k-access-and-the-index-lifecycle.md) | [PNG](images/ch04-04-top-k-access-and-the-index-lifecycle.png) | 3571–3673 |
| 20 | 5 | 1/4 | [WORKFLOW PATTERNS AND CONTROL FLOW](prompts/ch05-01-workflow-patterns-and-control-flow.md) | [PNG](images/ch05-01-workflow-patterns-and-control-flow.png) | 3674–3960 |
| 21 | 5 | 2/4 | [EVALUATOR-OPTIMIZER AND AGENT LOOPS](prompts/ch05-02-evaluator-optimizer-and-agent-loops.md) | [PNG](images/ch05-02-evaluator-optimizer-and-agent-loops.png) | 3961–4184 |
| 22 | 5 | 3/4 | [TURN COMPLETION, RUN STATES AND STOP CONDITIONS](prompts/ch05-03-turn-completion-run-states-and-stop-conditions.md) | [PNG](images/ch05-03-turn-completion-run-states-and-stop-conditions.png) | 4185–4461 |
| 23 | 5 | 4/4 | [HYBRID ARCHITECTURES AND COORDINATED WORKERS](prompts/ch05-04-hybrid-architectures-and-coordinated-workers.md) | [PNG](images/ch05-04-hybrid-architectures-and-coordinated-workers.png) | 4462–4617 |
| 24 | 6 | 1/4 | [MCP HOSTS, CLIENTS AND MESSAGE FLOW](prompts/ch06-01-mcp-hosts-clients-and-message-flow.md) | [PNG](images/ch06-01-mcp-hosts-clients-and-message-flow.png) | 4618–4877 |
| 25 | 6 | 2/4 | [MCP TOOLS, RESOURCES AND PROMPTS](prompts/ch06-02-mcp-tools-resources-and-prompts.md) | [PNG](images/ch06-02-mcp-tools-resources-and-prompts.png) | 4878–5059 |
| 26 | 6 | 3/4 | [IMPLEMENT, TEST AND SECURE AN MCP SERVER](prompts/ch06-03-implement-test-and-secure-an-mcp-server.md) | [PNG](images/ch06-03-implement-test-and-secure-an-mcp-server.png) | 5060–5226 |
| 27 | 6 | 4/4 | [MCP IN THE COMPLETE APPLICATION](prompts/ch06-04-mcp-in-the-complete-application.md) | [PNG](images/ch06-04-mcp-in-the-complete-application.png) | 5227–5360 |
| 28 | 7 | 1/4 | [MODEL SELECTION AND EXTENDED THINKING](prompts/ch07-01-model-selection-and-extended-thinking.md) | [PNG](images/ch07-01-model-selection-and-extended-thinking.png) | 5361–5545 |
| 29 | 7 | 2/4 | [DESIGN AND MEASURE PROMPT CACHING](prompts/ch07-02-design-and-measure-prompt-caching.md) | [PNG](images/ch07-02-design-and-measure-prompt-caching.png) | 5546–5820 |
| 30 | 7 | 3/4 | [DOCUMENTS, CITATIONS, FILES AND CODE EXECUTION](prompts/ch07-03-documents-citations-files-and-code-execution.md) | [PNG](images/ch07-03-documents-citations-files-and-code-execution.png) | 5821–5983 |
| 31 | 7 | 4/4 | [DEPLOYMENT PROVIDERS AND INTEGRATED DESIGN](prompts/ch07-04-deployment-providers-and-integrated-design.md) | [PNG](images/ch07-04-deployment-providers-and-integrated-design.png) | 5984–6221 |
| 32 | 8 | 1/5 | [CLAUDE CODE INSTRUCTIONS, SKILLS AND PLUGINS](prompts/ch08-01-claude-code-instructions-skills-and-plugins.md) | [PNG](images/ch08-01-claude-code-instructions-skills-and-plugins.png) | 6222–6374 |
| 33 | 8 | 2/5 | [HOOKS, PERMISSIONS AND REAL ISOLATION](prompts/ch08-02-hooks-permissions-and-real-isolation.md) | [PNG](images/ch08-02-hooks-permissions-and-real-isolation.png) | 6375–6512 |
| 34 | 8 | 3/5 | [LONG SESSIONS, COMPACTION AND REWIND](prompts/ch08-03-long-sessions-compaction-and-rewind.md) | [PNG](images/ch08-03-long-sessions-compaction-and-rewind.png) | 6513–6572 |
| 35 | 8 | 4/5 | [WORKTREES, MERGING AND AGENT COORDINATION](prompts/ch08-04-worktrees-merging-and-agent-coordination.md) | [PNG](images/ch08-04-worktrees-merging-and-agent-coordination.png) | 6573–6705 |
| 36 | 8 | 5/5 | [HEADLESS, BARE AND AUTOMATED VERIFICATION](prompts/ch08-05-headless-bare-and-automated-verification.md) | [PNG](images/ch08-05-headless-bare-and-automated-verification.png) | 6706–6904 |
| 37 | 9 | 1/4 | [DESIGN THE SUPPORT ASSISTANT AND ITS EVIDENCE](prompts/ch09-01-design-the-support-assistant-and-its-evidence.md) | [PNG](images/ch09-01-design-the-support-assistant-and-its-evidence.png) | 6905–7075 |
| 38 | 9 | 2/4 | [TOOLS, BUSINESS RULES AND APPROVED ACTIONS](prompts/ch09-02-tools-business-rules-and-approved-actions.md) | [PNG](images/ch09-02-tools-business-rules-and-approved-actions.png) | 7076–7283 |
| 39 | 9 | 3/4 | [RELIABILITY, RELEASE GATES AND COST](prompts/ch09-03-reliability-release-gates-and-cost.md) | [PNG](images/ch09-03-reliability-release-gates-and-cost.png) | 7284–7376 |
| 40 | 9 | 4/4 | [DIAGNOSE THE FAILING LAYER AND RELEASE SAFELY](prompts/ch09-04-diagnose-the-failing-layer-and-release-safely.md) | [PNG](images/ch09-04-diagnose-the-failing-layer-and-release-safely.png) | 7377–7543 |

Source snapshot SHA-256: `66deda1149c69bac7cee159e381c357caabafd56792bb6e9f272d6d6adf560df`.
