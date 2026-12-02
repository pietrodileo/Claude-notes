# Claude Architect learning path — lesson notes

[← Course map](LEARNING-PATH-CATALOG.md) · [Study guide](README.md) · [Source register](SOURCES.md)

Source: Anthropic Partner Network [Claude Architect learning path](https://anthropic-partners.skilljar.com/path/claude-architect), reviewed 2 December 2026. These are original, paraphrased study notes from the course pages. They are not lesson transcripts. Product names, model versions, prices, deployment capabilities, and security terms can change; confirm them against current Anthropic and cloud-provider documentation before using them in a client recommendation.

## Core courses

### AI Capabilities and Limitations

The course's four properties are **next-token prediction, knowledge, working memory, and steerability**. They are continua: the same mechanisms that make a model useful also create predictable failure modes. The 4D framework complements this machine-side model with human practices.

- Generative systems create new content; classifiers and predictors label, sort, or rank inputs. Pretraining learns continuation patterns, while preference-based fine-tuning shapes assistant behavior and can also produce sycophancy, verbosity, over-caution, or poor confidence calibration.
- Fluent continuation is not a truth check. Precise details and unfamiliar cases need stronger verification. Grounding, citations, explicit uncertainty, constrained output, and independent verifiers reduce the risk.
- Training data gives the model broad but cutoff-bound and uneven knowledge. It may be stale, biased by coverage, or unable to identify where a claim came from. Search, retrieval, MCP, and tools can supply current or private information.
- The context window is finite. Long inputs can truncate or bury important material; prior-session corrections do not persist automatically. Front-load essentials, chunk work, and use suitable context, compaction, or memory mechanisms.
- Instructions steer behavior through learned patterns, not guaranteed understanding. Short, concrete, checkable requests and explicit goals work better; drift, literalism, and prompt injection remain possible. System prompts, tools, checkpoints, and structured outputs add control.
- Failures can combine properties. For example, prediction plus stale knowledge can yield invented specifics; limited working memory plus weak steerability can cause a long task to drift. Diagnose the pair before choosing a mitigation.
- The closing lesson frames calibrated, task-specific trust as the human complement to the four properties; model versions change faster than this mental model.

**Coverage:** lessons reviewed through *Next Steps*. The interactive “Try it out” activities were not completed and the course quiz was not opened or submitted.

### AI Fluency for Builders

This course applies **Delegation, Description, Discernment, and Diligence** to a builder's path from customer problem to shipped product. Builders can delegate implementation while retaining judgment, customer understanding, and ownership of the result.

- Decompose work across empathy, design, architecture, implementation, judgment, and shipping. Define acceptance tests before delegating code so that “done” has an external check.
- Use a **description chain** to translate user voice into requirements, a technical specification, instructions for the AI, and tests. The builder is responsible for each translation; ambiguity early in the chain propagates downstream.
- Review generated code through functional integrity, production readiness, fit to the actual problem, user experience, and responsible impact. Passing tests alone does not establish safety under real inputs, concurrency, security, or scale.
- Review UX for clarity, hierarchy, accessibility, and feedback. Turn general critique into actionable design changes and audit accessibility explicitly.
- Diligence continues after implementation: test with real users and feedback loops, assess access and inclusion, then make an explicit ship, fix, or stop decision. The course's closing principle is to prototype freely and ship selectively.

**Coverage:** nine instructional lessons were reviewed, including the closing lesson. The quiz was not submitted.

### Claude Platform and Model Foundations

The repository already has a course archive named [Claude Platform & Model Foundations](../Claude%20Certified%20Associate%20-%20Foundations/Corso%20preparatorio/Claude%20Platform%20%26%20Model%20Foundations/README.md). The matching title appears in the Architect path. Its lesson-by-lesson equivalence to the current Skilljar path course was not checked during this session; treat the archive as related coverage until verified.

## Role courses

### Claude Platform 101

The course connects API primitives, agent construction, context management, and managed-agent infrastructure.

1. **Platform overview:** combine API primitives (messages, tools, files, web/code execution, MCP, Skills), managed infrastructure (agents, sessions, queues, environments), and controls such as dashboards and evaluations.
2. **First API request:** understand model, token limit, messages, and system instructions; responses contain typed content blocks. Keep credentials out of source code and repositories.
3. **Model choice:** compare candidate models on representative task evaluations and route by task when appropriate. Model identifiers and pricing are version-sensitive.
4. **Agent loop:** the model requests a tool, the application executes it and returns its result, and the cycle continues until the model ends the turn.
5. **Tool use:** tools are application-defined contracts, usually JSON schemas; the application owns execution and authorization. Clear names and descriptions help the model choose correctly. SDK runners can manage the loop.
6. **Thinking:** use extended or adaptive reasoning for tasks where extra reasoning effort changes quality; simple classification and extraction often do not need it. Availability and controls depend on model/API version.
7. **Built-in tools:** distinguish provider-run tools (such as web search or code execution) from client-run tools; know which side executes each call and returns its result.
8. **Skills:** package reusable procedural guidance and supporting files separately from executable tools. Progressive loading keeps instructions available without putting every detail into every request.
9. **MCP:** connect to external systems through their MCP integrations; a tool performs an action, an MCP server connects a service, and a Skill explains a repeatable procedure. Restrict enabled tools to the task's needs.
10. **Context management:** context includes instructions, history, tools and results, files/Skills, and thinking. Manage long tasks with just-in-time retrieval, server-side compaction, prompt caching for stable prefixes, and application-owned memory where cross-session state is required.
11. **Managed agents:** Anthropic-hosted agent loops run in configured isolated environments. Agents, sessions, environments, tools, MCP, memory, rubrics/graders, and multi-agent coordination support longer-running work.
12. **Create a managed agent:** define a reusable agent and environment, create a session, open the event stream before sending its kickoff, then consume messages, tool-use events, and idle/status events. Persisted event history supports reconnecting after a dropped stream; inspect stop reasons before treating a run as complete.
13. **Build with Claude Code:** delegate an API integration from a code stub. A useful prompt names the file, the implementation pattern, and the expected end state; then inspect the diff and run result. The course demonstrates the Claude API Skill and a tool runner rather than asking the developer to recreate the loop from memory.

**Coverage:** all 13 instructional pages were reviewed. The quiz was left untouched. API examples and beta features in the course are a dated snapshot, not current integration guidance.

### Claude Code 101 — partial

- **What Claude Code is:** an agentic coding tool that can inspect a repository, edit files, run commands, and use connected tools across terminal and IDE surfaces. It differs from chat by acting on the selected working environment. The user remains responsible for review.
- **How it works:** a prompt starts a loop of gathering context, selecting tools, taking action, checking results, and iterating. Context is finite and may be compacted. Permission modes control how much approval is required; exact modes and defaults depend on the installed version and settings.
- **Installation and surfaces:** the lesson covers terminal installation and the VS Code, JetBrains, Desktop, and web surfaces. The active directory defines local access; web use is repository-scoped. The course recommends the terminal for the earliest feature availability and IDE surfaces for tighter editor integration.
- **First prompt:** descriptive requests and Plan mode help with complex changes. Plan mode can inspect and propose a plan before editing; review it before execution. Permission settings remain a separate control.
- **Explore → Plan → Code → Commit:** use Plan mode to inspect the relevant code and agree on a measurable implementation plan before editing. Set success criteria, provide useful tools, and use a reliable test suite. Before committing, inspect the diff and use a fresh-context code reviewer for a second opinion; ask for evidence when addressing findings.
- **Context management:** `/context` shows context usage; `/compact` summarizes a long working session, while `/clear` starts a fresh task. Specific prompts reduce unnecessary exploration. Disable unrelated MCP servers and delegate answer-only research to subagents to keep the main context focused.
- **Code review:** inspect the actual diff rather than trusting a summary. Triage findings as fix now, ask why, or leave it; reviewers can be wrong, so verify claims against code and tests. The lesson distinguishes this workflow from the separately enabled Claude Code Review product.

**Coverage:** the first seven of twelve instructional pages were reviewed through *Code review*. The Edge browser connection disappeared before the next page, *The CLAUDE.md file*, could be read. That lesson, Subagents, Skills, MCP, Hooks, and the quiz remain unreviewed in this course. Existing [Claude Code in Action](Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/README.md) is a separate course and does not fill these gaps.

### Introduction to subagents

- A subagent handles a focused task in its own context window and returns a summary; its intermediate exploration stays out of the parent conversation. This preserves the main context while trading away visibility into every step.
- Custom subagents are Markdown configuration files with frontmatter for a unique name, routing description, allowed tools, model, and other metadata; the body defines the system instructions. Scope each agent to the tools it needs.
- A concrete output structure creates a stopping condition and makes results reusable. Ask it to report obstacles and workarounds so the parent does not need to rediscover them.
- Good fits include independent research, code review with a fresh context, and tasks that benefit from distinct system instructions. Avoid empty “expert” personas, sequential handoffs where each stage depends on hidden discoveries, and hiding full test output when it is needed for diagnosis.
- Decision rule: delegate when only the result matters; keep work in the parent when intermediate findings need active review.

**Coverage:** all four instructional lessons reviewed; there was no quiz in the course curriculum.

### Product Foundations

- Claude Code works in a codebase: it can read, edit, run, and verify. The CLI, IDE extensions, and Agent SDK have the access granted by their host environment; Desktop/web/mobile use scoped cloud environments and reach a local filesystem only through explicitly available agent tooling.
- Choose among model tiers by workload. The course recommends starting with a capable general default, using a faster/cheaper option for high-volume simple work, and reserving the deepest reasoning tier for complex, long-running work. Adjust reasoning effort before upgrading a whole workload. Tier names, model IDs, prices, and effort controls in the lesson are time-sensitive.
- Select the product/deployment route from cloud commitments, procurement route, compliance and residency needs, and who will manage users and budgets. The lesson contrasts direct Enterprise with cloud-provider deployment options and flags feature, billing, authentication, and administration trade-offs.
- Confirm the purchased seat includes Claude Code before kickoff; a product demo does not prove that the ordered seat enables the demonstrated capability. Verify current seat names and entitlements.

**Coverage:** all three instructional lessons reviewed; the in-page scenario was not answered.

### Deployment Architecture

- Treat deployment as an early, hard-to-reverse decision. Ask about committed cloud spend, procurement route, compliance/residency posture, and administrative ownership before recommending a path.
- The course compares direct Enterprise, Amazon Bedrock, Google Vertex AI, and Microsoft Foundry. They differ in billing, identity, region control, audit surfaces, product features, and provisioning lead time. A cloud-native route may satisfy existing commitments while requiring the client to provide some controls and product surfaces separately.
- Produce a short feature-gap memo before contract: identify the missing/reduced capability, when the client will notice it, and the mitigation. The lesson calls out differences in web surfaces, tools, telemetry, version pinning, and provider-specific enablement.
- Distinguish the corporate proxy (network egress and perimeter controls) from an LLM gateway (model-aware authentication, budgets, routing, attribution, and audit). They can be layered. For TLS inspection, trust the managed corporate root CA; do not disable certificate validation. Validate allowlists and current proxy support with the network team.
- A gateway can centralize provider credentials, attribute spend by team/session, enforce budgets, route between providers, and retain audit records. Confirm it preserves API-version and beta headers. The course references LiteLLM but also warns to check current vendor guidance and package versions before deployment.
- Security answers must qualify training, retention, local transcript storage, residency, certifications, and zero-data-retention scope. In the course snapshot, ZDR is limited to eligible direct Enterprise organizations and has exclusions; verify current terms and the client's actual contract rather than treating the lesson as a guarantee.

**Coverage:** all five instructional lessons reviewed. Simulated client decisions were not selected.

### Delivery Methodology

- Qualify a pilot around **structural** improvement (changing the unit or scale of work) rather than only **marginal** speed gains. Score volume, complexity, measurability, and developer readiness; without a pre-pilot baseline, an ROI claim cannot be defended.
- Choose a cohort that owns the target work, define a narrow use case, and run long enough for multiple task cycles. Lock baseline, target threshold, measurement source, and readout date before Day 1.
- Track complementary dimensions: developer productivity, code quality, usage/adoption, and sentiment. Lead the Day 30 readout with one objective headline metric and translate it into business impact; use supporting metrics and anecdotes without confusing activity with value.
- Expect supervised use first, then greater autonomy and finally repeatable agentic task classes. A first-week productivity dip can be calibration; a later usage plateau calls for workflow coaching and champion support.
- A champion maintains team practices and `CLAUDE.md`, onboards peers, runs office hours, and escalates issues, but should not become the sole help desk. Handoff should include enterprise and repository instructions, reusable commands, and an escalation route.
- The six recurring process failures are missing baselines, no champion, a marginal use case, supervised-mode stagnation, stale `CLAUDE.md`, and a readout disconnected from business outcomes. The prescribed mitigations are designed before the consultant leaves.
- The 30-day program has pre-kickoff discovery/baseline, Week 1 onboarding, Weeks 2–3 coached pilot, Week 4 metrics and handoff preparation, and a Day 30 sponsor showcase. Weekly CoE touchpoints and progressive office-hours ownership keep the cadence in place.

**Coverage:** all seven instructional lessons reviewed. The in-page decisions and practice activities were not submitted.

## Coverage ledger

| Course | Lesson review | Quiz / interactive work |
| --- | --- | --- |
| AI Capabilities and Limitations | Reviewed through Next Steps | Try-it activities and quiz not completed |
| AI Fluency for Builders | 9 instructional lessons reviewed | Quiz not submitted |
| Claude Platform and Model Foundations | Existing similarly named archive; live-course equivalence unverified | Not checked against the path course |
| Claude Platform 101 | All 13 instructional lessons reviewed | Quiz not opened |
| Claude Code 101 | First seven of twelve instructional lessons reviewed, through Code review | CLAUDE.md, Subagents, Skills, MCP, Hooks, and quiz not reviewed |
| Introduction to Model Context Protocol | Existing archive in Architect Foundations | Live path version not rechecked |
| Introduction to subagents | All four instructional lessons reviewed | No quiz listed |
| Product Foundations | All three instructional lessons reviewed | Scenario not answered |
| Deployment Architecture | All five instructional lessons reviewed | Simulations not answered |
| Delivery Methodology | All seven instructional lessons reviewed | Scenarios/practice not submitted |

Skilljar records learning activity such as progress, lesson completion, quiz results, and time spent. Navigating lesson pages may mark them complete. No quiz or scenario answers were intentionally submitted during this review.
