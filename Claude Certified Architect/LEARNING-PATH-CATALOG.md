# Claude Architect learning path — course map

[← Architect guide](README.md) · [Recommended study path](STUDY-PATH.md) · [Lesson notes](LEARNING-PATH-COURSE-NOTES.md) · [Source register](SOURCES.md)

Source: [Claude Architect learning path](https://anthropic-partners.skilljar.com/path/claude-architect), checked 2 December 2026. The catalog describes a self-paced path of about nine hours for qualifying an opportunity, designing a Claude architecture, and explaining the choices. Course descriptions and objectives below are concise study notes from the public catalog, not copied lesson transcripts.

## Core courses

| Course | Path time | Local coverage |
| --- | ---: | --- |
| [AI Capabilities and Limitations](https://anthropic-partners.skilljar.com/path/claude-architect/ai-capabilities-and-limitations) | 60 min | Lesson content reviewed through Next Steps; interactive activities and quiz not completed. See [lesson notes](LEARNING-PATH-COURSE-NOTES.md#ai-capabilities-and-limitations). |
| [AI Fluency for Builders](https://anthropic-partners.skilljar.com/path/claude-architect/ai-fluency-for-builders) | 45 min | All nine instructional lessons reviewed; quiz not submitted. See [lesson notes](LEARNING-PATH-COURSE-NOTES.md#ai-fluency-for-builders). |
| [Claude Platform and Model Foundations](https://anthropic-partners.skilljar.com/path/claude-architect/claude-platform-model-foundations) | 60 min | A similarly named [archive](../Claude%20Certified%20Associate%20-%20Foundations/Corso%20preparatorio/Claude%20Platform%20%26%20Model%20Foundations/README.md) exists; live-course equivalence is unverified. |

### AI Capabilities and Limitations

The course organizes its durable mental model around four generative-AI properties: next-token prediction, knowledge, working memory, and steerability. These properties describe the machine side of collaboration; the AI Fluency 4D framework describes the human side. The opening lesson emphasizes that products and model boundaries change, while these properties remain useful for reasoning about strengths and failure modes.

The 14-item curriculum is grouped as follows:

1. **Getting started:** course introduction; what counts as AI; how AI gets its character.
2. **Next-token prediction:** concept lesson and a practical exercise.
3. **Knowledge:** concept lesson and a practical exercise.
4. **Working memory:** concept lesson and a practical exercise.
5. **Steerability:** concept lesson and a practical exercise.
6. **Putting it together:** cases where properties collide, next steps, and a course quiz.

The visible opening lesson asks learners to list several real AI tasks, assess how much rework they needed, and identify how each task could fail without human attention. It then uses that list as a recurring reflection exercise across the course.

#### Lesson review — partial, 2 December 2026

The opened lesson content covered the course introduction, the difference between generative and classification/prediction systems, pretraining versus fine-tuning, Next Token Prediction and its Markov-chain demonstration, Knowledge, Working Memory, Steerability, When Properties Collide, and Next Steps.

- **Generative AI** produces new content; classifiers and predictors sort, rank, or label existing material. The four properties are continua: the same mechanisms enable useful work and create characteristic limitations.
- **Training and behavior:** pretraining learns next-token continuation; fine-tuning shapes assistant behavior using human preferences. The latter can leave behavioral tendencies such as sycophancy, verbosity, over-caution, and imperfect confidence calibration.
- **Next-token prediction:** fluency comes from likely continuation, not a built-in truth check. Novel or sparse cases and precise claims (names, dates, numbers, citations) need stronger verification. Grounding, citations, uncertainty signaling, constrained generation, and verifier patterns reduce the exposure.
- **Knowledge:** model knowledge reflects training data and a cutoff; it may be stale, uneven, biased by coverage, or unable to identify its source. Search, retrieval/MCP, and tools supply information outside training.
- **Working memory:** the context window is a hard boundary; long inputs can truncate or bury important material, and the model does not retain corrections across sessions by default. Front-load essentials, chunk work, and use memory, compaction, projects, or Skills where available.
- **Steerability:** use short, concrete, verifiable instructions and explicit goals. Pattern-following is not guaranteed understanding; long-task drift, literalism, and prompt injection remain possible. Tools, checkpoints, and structured output give the application additional control.
- **Colliding properties and next steps:** diagnose the combination behind a failure, then choose a targeted remedy such as verification, resupplying context, code execution, or asking for counterarguments. Calibrate trust to the task and verify consequential outputs.

The course's hands-on “Try it out” activities were not all completed and the Course Quiz was not opened or submitted.

### AI Fluency for Builders

This course applies the four competencies—Delegation, Description, Discernment, and Diligence—to the builder's full arc from understanding a customer problem through shipping and monitoring a product. Its overview says the course was developed with CodePath and builds on the general AI Fluency course.

The public course page groups the work into five sections: an introduction to the 4D framework; how generative AI works and where it is unreliable; delegation and description for builder tasks; discernment for generated code and user experiences; and diligence after launch, including feedback loops, tests, and the ship/fix/stop decision. A final section ties the framework together and points to continued practice.

#### Lesson review — nine instructional lessons

- Builders delegate implementation but retain customer understanding, judgment, and ownership of the shipped outcome. The 4Ds (Delegation, Description, Discernment, Diligence) apply across the full build lifecycle.
- Decompose work by activity and define acceptance checks before delegating. Translate user voice through requirements, technical specification, AI instructions, and tests; ambiguity early in that description chain propagates.
- Review code for functional integrity, production readiness, fit to the problem, user experience, and responsible impact. Passing tests alone does not establish safety under real inputs, concurrency, security, or scale.
- Assess UX for clarity, hierarchy, accessibility, and feedback. Convert general critique into actionable design and audit accessibility explicitly.
- Continue diligence after implementation with user feedback, tests, access/inclusion checks, and an explicit ship/fix/stop decision. The course closes with “prototype freely, ship selectively.”

The quiz was not submitted. Expanded paraphrased notes are in [LEARNING-PATH-COURSE-NOTES.md](LEARNING-PATH-COURSE-NOTES.md#ai-fluency-for-builders).

## Role courses

| Course | Path time | Public catalog scope | Local coverage |
| --- | ---: | --- | --- |
| [Claude Platform 101](https://anthropic-partners.skilljar.com/path/claude-architect/claude-platform-101) | 90 min | API requests, model choice, agent loop, tool use and thinking, built-in tools, Skills, MCP, context management, managed agents, and Claude Code. | All 13 instructional lessons reviewed; quiz untouched. See [lesson notes](LEARNING-PATH-COURSE-NOTES.md#claude-platform-101). |
| [Claude Code 101](https://anthropic-partners.skilljar.com/path/claude-architect/claude-code-101) | 60 min | Agent loop and permissions; installation and first prompt; Explore → Plan → Code → Commit; context commands and code review; CLAUDE.md, subagents, Skills, MCP, and hooks. The standalone page lists 12 instructional lessons and a quiz. | First seven lessons reviewed, through Code review; the Edge browser connection disappeared before the CLAUDE.md lesson. [Claude Code in Action](Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/README.md) is separate and optional. |
| [Introduction to Model Context Protocol](https://anthropic-partners.skilljar.com/path/claude-architect/introduction-to-model-context-protocol) | 60 min | Connecting Claude to customer systems using MCP servers, tools, resources, and prompts. | An archive exists under [Architect Foundations](Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/README.md); live path equivalence not rechecked. |
| [Introduction to subagents](https://anthropic-partners.skilljar.com/path/claude-architect/introduction-to-subagents) | 20 min | When to divide work among subagents and how to design them for a multi-agent build. | All four instructional lessons reviewed; see [lesson notes](LEARNING-PATH-COURSE-NOTES.md#introduction-to-subagents). |
| [Product Foundations](https://anthropic-partners.skilljar.com/path/claude-architect/product-foundations) | 40 min | Claude Code surfaces, model trade-offs, and matching a deployment route to client infrastructure. | All three instructional lessons reviewed; scenario not answered. See [lesson notes](LEARNING-PATH-COURSE-NOTES.md#product-foundations). |
| [Deployment Architecture](https://anthropic-partners.skilljar.com/path/claude-architect/deployment-architecture) | 40 min | Four deployment routes, feature parity, proxy and gateway patterns, and data residency. | All five instructional lessons reviewed; simulations not answered. See [lesson notes](LEARNING-PATH-COURSE-NOTES.md#deployment-architecture). |
| [Delivery Methodology](https://anthropic-partners.skilljar.com/path/claude-architect/delivery-methodology) | 40 min | Qualifying a use case, designing a pilot, capturing a baseline, and planning adoption and risk. | All seven instructional lessons reviewed; scenarios/practice not submitted. See [lesson notes](LEARNING-PATH-COURSE-NOTES.md#delivery-methodology). |

The path also links to [Choosing the right Claude model](https://academy.claude.com/tutorials/choosing-the-right-claude-model), a roughly ten-minute Claude Academy tutorial. Model-selection material exists in the archived Foundations course, but this separate tutorial has not been captured.

## Optional “Go Deeper” courses

These are related resources and do not count toward the learning path.

| Resource | Catalog size | Local coverage |
| --- | ---: | --- |
| [Claude Code in Action](https://anthropic-partners.skilljar.com/claude-code-in-action) | 10 lessons | Present under Architect Foundations. |
| [Building with the Claude API](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api) | 75 lessons | Present under Architect Foundations. |
| [Introduction to agent skills](https://anthropic-partners.skilljar.com/introduction-to-agent-skills) | 6 lessons | No dedicated export found. |
| [Deploying Claude Enterprise with confidence](https://anthropic-partners.skilljar.com/deploying-claude-enterprise-with-confidence-the-five-decisions-that-shape-your-rollout) | 15 lessons | No dedicated export found. |
| [Security and Governance](https://anthropic-partners.skilljar.com/path/partner-badge-claude-code/security-and-governance) | Partner badge course | No dedicated export found. |
| [Claude with Amazon Bedrock](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock) | 73 lessons | Present under Architect Foundations. |
| [Claude with Google Cloud's Vertex AI](https://anthropic-partners.skilljar.com/claude-with-google-vertex) | 75 lessons | Present under Architect Foundations. |
| [Model Context Protocol: Advanced topics](https://anthropic-partners.skilljar.com/model-context-protocol-advanced-topics) | 12 lessons | No dedicated export found. |
| [The AI-native SDLC playbook](https://anthropic-partners.skilljar.com/the-ai-native-sdlc-playbook) | 14 lessons | No dedicated export found. |
| [What is Claude Managed Agents?](https://academy.claude.com/tutorials/what-is-claude-managed-agents) | Short tutorial | No dedicated export found. |
| [How context affects Claude's performance and cost](https://anthropic-partners.skilljar.com/how-context-affects-claudes-performance-and-cost) | Short tutorial | No dedicated export found. |

## Extraction status — 2 December 2026

The five modules of the [Professional Prep Course](Professional/07-official-course-notes.md) have lesson-level study notes. The core and role-course lesson review is recorded in [LEARNING-PATH-COURSE-NOTES.md](LEARNING-PATH-COURSE-NOTES.md): all instructional pages were reviewed for Claude Platform 101, Introduction to subagents, Product Foundations, Deployment Architecture, and Delivery Methodology; AI Capabilities was reviewed through Next Steps and AI Fluency for Builders through its nine instructional lessons. Claude Code 101 is partial: its first seven of twelve instructional lessons were reviewed, then the Edge browser connection disappeared before the `CLAUDE.md` page. The similarly named Claude Platform & Model Foundations and Introduction to MCP archives exist locally, but exact equivalence with the live path versions has not been verified. Existing general AI Fluency, Claude 101, Claude Code in Action, API, MCP, Bedrock, and Google Cloud archives do not by themselves establish coverage of the distinct Architect-path courses.

## Access and extraction boundary

Some pages expose only public outlines; the registered course lessons provide the detail recorded in the linked study notes. Professional modules and the missing required path courses were accessed with the user's authorization. Skilljar records learning activity such as progress, lesson completion, quiz results, and time spent. No quiz or interactive scenario answers were intentionally submitted. The browser's network-change error left Claude Code 101 partially reviewed.
