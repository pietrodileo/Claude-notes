# Official Skilljar Professional course

[← Professional index](README.md) · [Lesson notes](07-official-course-notes.md) · [Sources and gaps](05-sources-and-gaps.md)

Source: [Claude Certified Architect – Professional Prep Course](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional), checked 2 December 2026.

The public course page lists five modules with a combined advertised duration of **733 minutes (12 hours 13 minutes)**. The module descriptions below summarize the public previews; [lesson notes](07-official-course-notes.md) record the concepts reviewed inside the modules.

| Module | Listed time | Public preview scope |
| --- | ---: | --- |
| Claude Platform & Solution Design | 238 min | Frame the business problem, choose an architecture pattern, decide which work belongs to Claude, and select model, context, evaluation, and platform entry points. |
| Enterprise Integration & Production | 158 min | Move a proof of concept into production using acceptance evaluations, cost and latency budgets, reliability patterns, enterprise integration, and controlled experiments. |
| Responsible AI, Safety & Risk for Architects | 114 min | Place screening and authorization controls, account for fairness and transparency, route decisions for review, and link compliance duties to owners and evidence. |
| Stakeholder Engagement, Lifecycle & GTM | 178 min | Discover requirements, communicate trade-offs, manage lifecycle feedback and governance, support partner go-to-market, and compare deployment routes. |
| Team Enablement & Operational Productivity | 45 min | Set up shared tooling and rollout, distribute Skills, control spend, review AI-assisted work, and build team autonomy in debugging and operations. |

## Course outcomes and prerequisites

The course presents end-to-end system design as a sequence of defensible decisions: scope a solution, select its architecture and model, budget production behavior, place safety controls, gate changes with evaluations, assign reviewers and compliance evidence, and prepare stakeholders and operators for handoff.

The page recommends these prerequisites: Claude 101, Claude Code in Action, AI Fluency: Framework & Foundations, Building with the Claude API, Introduction to Model Context Protocol, and AI Capabilities and Limitations. Existing Foundations material covers the first five; [AI Capabilities and Limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations) is linked from the Associate course notes.

## Objectives visible in the module previews

These are study-oriented summaries of the public learning objectives; they are not lesson transcripts.

### 1. Claude Platform & Solution Design

- Separate the responsibilities of Claude, existing software, and people; choose an augmented call, workflow, or agent by considering the cost of each pattern.
- Match the problem to a reference architecture, and decide when retrieval is inappropriate for data that must reflect live state.
- Select model, context window, context strategy, evaluation gates, platform entry point, and the layer where customization belongs.
- Distinguish user-facing products, developer interfaces, and enterprise procurement routes; apply governance and regulated-industry constraints before optimizing other trade-offs.

### 2. Enterprise Integration & Production

- Define success criteria and an evaluation suite before production code; choose model-based or code-based graders and make evaluations the gate for changes.
- Turn cost, latency, reliability, and architecture failure modes into budgets and mitigations, including retries, fallbacks, and circuit breakers.
- Estimate calls, tokens, and cost; assess technical feasibility against AI properties and document solution boundaries.
- Specify enterprise integration for compliance, identity, authorization, data handling, and observability, choosing among API, SDK, MCP, or Claude Code at each point.
- Plan and interpret A/B tests with an explicit hypothesis, metrics, sample-size estimate, and appropriately qualified conclusions.

### 3. Responsible AI, Safety & Risk for Architects

- Separate risk reduction from model training from controls the application must enforce.
- Place input screening, output screening, and tool-call authorization; choose deterministic or model-based checks and define fail-closed behavior.
- Identify sources of unequal outcomes and the explanations needed by users, regulators, and operators.
- Route decisions for review using confidence, reversibility, and the cost of an error.
- Map every compliance obligation to a control, accountable owner, and evidence artifact.

### 4. Stakeholder Engagement, Lifecycle & GTM

- Run discovery with non-technical stakeholders and translate findings into requirements and documented assumptions.
- Present trade-offs with cost, risk, and reversibility so sponsors and procurement can make decisions.
- Define lifecycle feedback loops, review triggers, SLA-breach responses, and when to iterate or re-architect.
- Support partner go-to-market with discovery, scenario-based demonstrations, technical objection handling, and joint scoping.
- Compare API, Bedrock, Vertex, and third-party deployment routes across latency, compliance, and cost; prepare an outcome document for sponsors and reuse.

### 5. Team Enablement & Operational Productivity

- Set up shared tooling and team environments, rollout, Skills distribution, and spend controls.
- Improve developer workflows while defining review practices for AI-generated work before production.
- Connect operational symptoms to architecture causes and help the team resolve issues independently.

## Extraction status

All five modules were accessed and reviewed on 2 December 2026. Paraphrased lesson-level notes are in [07-official-course-notes.md](07-official-course-notes.md); this file remains the module map and objective index. Checkpoint activities and the module quiz were skipped, with no answers submitted. Skilljar recorded course activity, and the learning-path overview still showed **0 of 5 completed** during the check.
