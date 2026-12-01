# Sources and gaps register

[← Architect guide](../README.md) · [Professional index](README.md) · [Decision matrix](../DECISIONS.md) · [Sources](../SOURCES.md)

## First edition status

V1 establishes the guide’s foundation: 16 consolidated concepts, a decision matrix, revision priorities, and 12 original exercises. Repeated cases from later episodes are integrated into the relevant concepts. Future videos will update these sections; a video description without a transcript will not count as a processed source.

## V1 Supplied full course

| Field | Evidence and status |
| --- | --- |
| Title | CCAR-P Full Course: All 16 Episodes in One Video (Free). Consistent with the attachment name and indexed metadata |
| Video | [YjjeATv2Edc](https://www.youtube.com/watch?v=YjjeATv2Edc) |
| Author | Vivek Amilkanthawar, confirmed by the [course repository](https://github.com/vivek081166/ccarp-study-kit/blob/main/README.md), which links the same video |
| Publication | 29 July 2026 according to the [indexed NatokHD mirror](https://natokhd.com/video/ccar-p-full-course-all-16-episodes-in-one-video-free/YjjeATv2Edc). Not verified directly on YouTube |
| Duration | The mirror lists 2:48:39; the transcript ends at 168:33, or 2:48:33 |
| Transcript actually processed | [Archived user attachment](transcripts/V1-full-course.txt); original filename CCAR-P Full Course All 16 Episodes in One Video _Free_.txt; 35,504 words and 4,177 text-bearing segments |
| Coverage | Apparently complete spoken content: opening, 16 blocks, and conclusion are present. Not validated against audio; extraction omissions cannot be ruled out |
| Caption origin | Not declared in the file. Errors are consistent with automatic ASR, but automatic origin is unverified |
| Timestamps | Checked against the attachment; YouTube navigation links are constructed from those timestamps. Playback not verified |
| Visual material | Slides, tables, and code shown only on screen are unavailable. They have not been reconstructed as though transcribed |
| Integrity | SHA-256 e5278edcb4dafd4ea3dd69282dfdfa93cbda1d3b6ba1bae0ee4e735d8227d64e |

The text contains recognisable transcription errors, including Cloud/clawed/clot for Claude, ewell/evil for eval, cash for cache, and HIPPA for HIPAA. Explanations use the correct names without attributing absent parameters or code to the speaker. There are 89 timestamp lines with seconds equal to 60, including text-free lines. Citations use a nearby valid timestamp; this is not audio-verified resynchronisation.

### Course block coverage

Times mark the first recognisable content in each block of the supplied file; indexed chapters sometimes differ by 1–2 seconds. Topic labels below are editorial.

| Block | Transcript start | Topic | Guide integration |
| --- | --- | --- | --- |
| 1 | [00:01](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1) | Exam format and study strategy | Revision priorities and limits of exam claims |
| 2 | [07:49](https://www.youtube.com/watch?v=YjjeATv2Edc&t=469) | Patterns and decomposition | 1–2 |
| 3 | [17:30](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1050) | Multi-agent design and business value | 1 and 3 |
| 4 | [25:39](https://www.youtube.com/watch?v=YjjeATv2Edc&t=1539) | Models prompting and caching | 4–6 |
| 5 | [33:54](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2034) | Tools auth and protocols | 7–8 |
| 6 | [44:46](https://www.youtube.com/watch?v=YjjeATv2Edc&t=2686) | RAG | 9 |
| 7 | [56:08](https://www.youtube.com/watch?v=YjjeATv2Edc&t=3368) | Monitoring and latency | 11–12 and 15 |
| 8 | [67:04](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4024) | Evals | 10 |
| 9 | [75:10](https://www.youtube.com/watch?v=YjjeATv2Edc&t=4510) | Comparisons and costs | 11–12 |
| 10 | [86:52](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5212) | Guardrails and human review | 8 and 13 |
| 11 | [98:48](https://www.youtube.com/watch?v=YjjeATv2Edc&t=5928) | Compliance and ethics | 14 |
| 12 | [107:22](https://www.youtube.com/watch?v=YjjeATv2Edc&t=6442) | Stakeholders SLAs and handoff | 1 and 15 |
| 13 | [118:18](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7098) | Claude Code for teams | 16 |
| 14 | [126:48](https://www.youtube.com/watch?v=YjjeATv2Edc&t=7608) | Incidents and diagnosis | 5, 8–11, and 13 |
| 15 | [140:10](https://www.youtube.com/watch?v=YjjeATv2Edc&t=8410) | Official samples and author exercises | Concepts consolidated; new exercises written separately |
| 16 | [158:43](https://www.youtube.com/watch?v=YjjeATv2Edc&t=9523) | Exam tactics and revision | Revision priorities |

## V2 Supplied playlist

[Playlist PLPsBalbS2-zs](https://www.youtube.com/playlist?list=PLPsBalbS2-zs): not processed. Indexed descriptions associate it with Peace Of Code; it is not the playlist linked by Vivek’s repository for V1. Link completeness and the video list remain unverified. No additional transcript content or concepts are attributed to this source. Resolving this gap is not required to study the V1 guide.

## Reference syllabus

[Exam Guide v1.1 effective November 2026](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946331/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf): primary source for mapped domains, weights, and objectives. Extracted PDF headings do not always follow visual reading order, so references use domain names rather than invented objective numbers.

The [revision effective 7 December 2026](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf) is recorded separately and is not applied to the user’s exam date. This guide’s 12 exercises are original; the course’s three public sample questions have not been reproduced as our own.

## Official technical checks

Consulted on 1 December 2026. Live pages can change; the table identifies checked claims rather than asserting identical availability on every platform.

| Primary source | Check used | Section |
| --- | --- | --- |
| [Building effective agents](https://www.anthropic.com/research/building-effective-agents), 19 December 2024 | Workflow/agent distinction and justified increases in complexity; the site notes subsequent tooling changes | 2 |
| [Multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), 13 June 2025 | Context isolation, parallelism, dependencies, and scope of the 15× observation | 3 |
| [Context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), 29 September 2025 | Curating context beyond prompt wording | 5 |
| [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) | Prefix, invalidation, thresholds, TTL, and usage fields | 6 |
| [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | JSON, strict tool use, schema limitations, refusal, and max_tokens | 4 |
| [Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval), 19 September 2024 | Contextual Embeddings and BM25; study metric and baseline | 9 |
| [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) | Asynchronous processing, discount, custom_id, eligibility, and results handling | 12 |
| [Claude Code settings](https://code.claude.com/docs/en/settings) and [permissions](https://code.claude.com/docs/en/permissions) | Scopes, precedence, lists, and deny/ask/allow distinctions | 16 |
| [ZDR scope](https://privacy.claude.com/en/articles/8956058-i-have-a-zero-data-retention-agreement-with-anthropic-what-products-does-it-apply-to), dated 15 October 2026 | Eligible organisations and services, conditions, and exceptions | 14 |
| [Commercial BAAs](https://privacy.claude.com/en/articles/8114513-business-associate-agreements-baa-for-commercial-customers), dated 30 October 2026 | Feature- and configuration-specific coverage; third-party flow limitations | 14 |

## Corrections and qualifications to the course

| V1 passage | Claim not to memorise literally | Rule used in this guide |
| --- | --- | --- |
| 14:23–15:04 | Fixed workflow therefore reproducible execution and output | Path control, auditability, and determinism are distinct properties |
| 20:05–20:29 | Multi-agent costs 15× | Observation from the cited research system with a chat baseline |
| 30:08–31:12 | Examples are the most reliable format solution | Best among the quiz options; for hard schema constraints consider constrained output plus validation |
| 32:06–32:57 and 128:29–129:25 | A larger window is always wrong | Evaluate useful context, capacity, and measured performance |
| 53:28–54:26 | If the corpus fits, full context is the answer | An alternative to evaluate; fit does not prove quality or economy |
| 60:18–60:28 | One failure is noise | A serious incident can require immediate response without drift |
| 77:31–78:00 | The same golden set means an A/B test | Offline comparison differs from online traffic assignment |
| 83:22–85:12 | Caching routing batching do not change output and need only cost validation | Routing changes behaviour; validate quality and operational constraints for all changes |
| 88:47–89:19 | Any must requirement can be guaranteed by code | The control must actually verify the property and cover relevant paths |
| 100:13–100:33 | GDPR reduced to residency | Connect the data-flow map to specific processing obligations |
| 101:57–102:08 | ZDR means absolutely no retention | Verify scope, exceptions, and model/feature compatibility |
| 121:53–122:10 | All rules and settings merge | Distinguish value precedence from list merging; per-key rules exist |
| 135:32–136:24 | Missing evals cause degradation | Missing detection or gates; the technical cause still needs isolation |
| 03:42 and 159:51 | Registration described as partner-only | Administrative claim not adopted as a verified requirement in this guide |
| 160:40–160:44 | A universal 24-hour appointment-change deadline | Do not use this for scheduling: the November guide distinguishes delivery modes and deadlines |

Other course statements about question frequency, mock difficulty, “the answer that removes something almost always wins,” and predicted outcomes are the author’s opinions or heuristics, not official evidence. The November guide contains three public sample questions; “no official practice exam” does not mean there are no official examples.

## Remaining gaps

| Area | Current coverage | Concrete gap and useful next step |
| --- | --- | --- |
| Metadata and audiovisual fidelity | All supplied transcript blocks processed | Verify publication date and ASR origin on YouTube; no audio or slide checks performed |
| MCP auth and integrations | Principles and mechanism selection | Transports, token handling, delegation, and protocol validation are not implemented in the course; study the deployed versions |
| RAG | Chunking, freshness, data shape, and contextual retrieval | No executable pipeline, own quantitative recall/reranking evaluation, or complete migration |
| Tool reliability | Risks and authorisation controls | Retries, idempotency, timeouts, concurrency, and recovery are additions here, not explained by the video |
| Evals | Golden sets, mixed graders, safety, and regressions | Statistical sampling, confidence intervals, judge drift, and online tests receive little or no development |
| Deployment and compliance | Data flow and logical boundaries | No verified account-specific or cloud-specific solution; check residency, FedRAMP, and agreements per service |
| Claude Code | Guidance/settings separation and scopes | No tested production configuration; validate hooks and policies on the chosen runtime |
| V2 playlist | Link and indexed descriptions only | Verified video list and transcripts required before integration |

All seven domains are represented, but this does not establish sufficient depth for every objective. Additions in this guide are not attributed to the exam as new requirements, and no weights effective from 7 December are used for 6 December.

## Future updates

For each new source, record transcript availability, coverage, and quality, then concepts added, corrected, or contradicted. Integrate deeper material into existing sections and update the matrix and exercises; preserve conflicting sources, timestamps, and the rationale for the adopted interpretation.
