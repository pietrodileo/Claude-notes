# Official Claude Certified Architect Professional — lesson notes

[← Professional index](README.md) · [Course map and module previews](06-skilljar-course-index.md) · [Study guide](01-guide.md)

Source: [Claude Certified Architect – Professional Prep Course](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional), accessed 2 December 2026. These are concise, paraphrased study notes from the five Skilljar modules (733 minutes advertised); they are not lesson transcripts or a substitute for the live course. Product details and platform behavior should be checked against current Anthropic documentation.

## M1 — Claude Platform & Solution Design

Start with four linked decisions: what Claude owns versus software and people; whether the pattern is an augmented call, workflow, or agent; which reference architecture fits; and which model, context strategy, and entry point are appropriate. Keep deterministic system-of-record lookups, arithmetic, and policy decisions in software. Put human approval before high-impact or irreversible actions.

- Choose an agent only when the steps cannot be fully specified in advance and its autonomy is worth the extra cost, latency, and failure surface. Compare predictability, error cost, observability, and operational constraints.
- Match retrieval to the corpus and question. Use structured queries or tools for live state; RAG fits a maintained knowledge corpus. Chunk by document structure and query behavior, then evaluate retrieval and answer quality separately. Retrieval design can combine keyword and vector methods.
- Define the model and context per task. Build an evaluation set before changing model, prompt, or architecture. Avoid paying for the highest tier on every step when task-level routing can meet the quality bar.
- Keep stable instructions and reusable policy in a clear system prompt; add examples or more elaborate reasoning only when evaluation shows a need. Put stable prompt prefixes first to benefit from caching; keep dynamic content later. Distinguish prompt templates from reusable Skills.
- Treat user-facing products, developer interfaces, and enterprise delivery routes as different layers. Choose the entry point after compliance and governance constraints are known, then assess cost, latency, and operational fit.
- The module's architecture review and final law-firm scenario exercise connect the design choices; the latter asks for a RAG strategy, production budget, identity boundary, and defensible rollout.

## M2 — Enterprise Integration & Production

Write acceptance criteria and an evaluation suite before production implementation. Keep a representative golden dataset, combine code-based checks for exact properties with model graders or human review for semantic quality, and run the suite as a gate for prompt, model, and system changes.

- A proof of concept does not establish production readiness. Model cost at expected volume and tail input size; measure latency and reliability; name architecture-specific failure modes; and build retries, fallbacks, and circuit breakers into the design.
- Assess feasibility against the four generative-AI properties. Return one of three verdicts—feasible as scoped, feasible with constraints, or not feasible—and state the boundary condition that makes a constrained design workable.
- Put identity and authorization in server-side controls. Minimize data sent to the model, address compliance and retention explicitly, and instrument traces and aggregate metrics at design time.
- For controlled experiments, pre-specify the hypothesis, treatment/control assignment, one primary metric, guardrail metrics, and sample size. LLM output variance and input-distribution differences make small ad hoc comparisons unreliable.
- Use shadow testing when exposing users to a bad candidate is unacceptable or traffic cannot support a live split. It sacrifices downstream user signals, so score outputs against an offline rubric or golden set.
- Observability should support request tracing, aggregation, anomaly detection, and attribution among prompt failure, hallucination, model mismatch, model drift, data drift, and orchestration failure. Map technical metrics to the business outcomes sponsors care about.

## M3 — Responsible AI, Safety & Risk for Architects

Training-time alignment reduces broad classes of harm. It does not know a partner's domain policy, data rules, or authorization model; encode those in application controls. Treat the safety design as a stack with distinct owners and blind spots.

- A guarded request path has three separate control points: screen user input before the model; screen model output before returning it; authorize each side-effecting tool call before execution. Screening retrieved content and tool outputs also matters because indirect prompt injection arrives after user-input screening.
- Use deterministic checks for crisp rules, schemas, identities, scopes, and action allowlists. Use model-based checks for ambiguous language judgments such as toxicity or policy compliance. Chain controls because rule-based checks are brittle and classifiers can be evaded.
- Decide explicitly whether each control fails open or closed. A screening service that errors and silently passes traffic can give the appearance of protection while providing none.
- Assess direct and indirect prompt injection, token exhaustion, tool/action abuse, and data exposure across inputs, retrieved context, tool outputs, model output, and logs. Record likelihood, impact, mitigation, owner, and evidence.
- Fairness risks can enter through retrieval-corpus representation, prompt framing, few-shot examples, and downstream routing. Log decision inputs, retrieved context, outputs, and routing so affected users, auditors, and engineers can obtain the explanations they need. Minimize and govern sensitive log data.
- Route decisions to a person when confidence is low and stakes are high because the decision is hard to reverse or costly when wrong. Use pre-action approval for high stakes, post-action audit for reversible low-cost actions, and sampling to monitor lower-risk traffic. Show reviewers the inputs, output, and flag reason; calibrate confidence and avoid approval fatigue.
- A compliant entry point is only a prerequisite. For each obligation, maintain a specific control, a named owner, and living evidence—such as an agreement, configuration, authorization record, or queryable log—and revalidate it as the deployment changes.

## M4 — Stakeholder Engagement, Lifecycle & Go-to-Market

Run discovery as listen → translate → document. A preference such as “seamless” is a prompt for more questions, not a buildable requirement. Ask what the system must do, must not do, must cost, and must prove. Record each stakeholder statement, implied constraint, required architecture decision, and any unverified assumption.

- Finish discovery before sketching a solution. A plausible design can stop useful questions and conceal constraints such as regulated data, human authorization, retention, or regional boundaries.
- Present decisions as options with gains, losses, reversal costs, and compliance impact. Translate technical metrics into business consequences so the stakeholder makes an informed choice. A scenario-specific demo tests the buyer's workflow and constraints; a generic capability demo does not.
- Put a feedback loop above observability: signals → triage → decision → action → review. A governance table maps each signal to a trigger, owner, action, and scheduled regulatory checkpoint. SLA thresholds should trace to user expectations, business criticality, and evaluation results.
- Write documentation for the inheriting engineer, compliance reviewer, and returning Architect. Preserve decisions, rejected alternatives, rationale, dates, assumptions, open items, owners, and evidence. A diagram without the reason for a load-bearing choice is unsafe to change.
- In multi-platform systems, document which entry point owns each task and why; account for route-specific identity, logging, failure behavior, model identifiers, feature availability, and regional configuration. Avoid default endpoints that break residency requirements.
- Make the outcome document useful to a sponsor: scope, before metric, after metric, auditable control, measurement owner, and potential reuse. Technical volume, latency, and error rates alone do not show business value.

## M5 — Team Enablement & Operational Productivity

Set up the team's shared baseline, rollout, reusable assets, and spend posture before broad adoption. Use a project-level configuration (such as a shared `CLAUDE.md`, tools, MCP servers, and permissions) so developers start from a reviewable common setup.

- Roll out through a champion in each team, prove a real workflow, then expand in batches. Access alone is not adoption; champions reduce first-use friction and avoid uneven uptake or teams getting stuck at basic chat.
- Choose a Skills distribution mechanism by scope and governance: organization Skills for broad availability; plugins for group targeting, versioned updates, and rollback; project Skills for repository-scoped practices; API Skills for product integrations. Managed settings are a separate configuration channel, not a Skills distribution path.
- Set model defaults, allowlists, effort guidance, and per-user or team spend limits so broad adoption does not multiply unnecessary cost.
- Integrate assistance into editor, repository, review, and test workflows. Hold AI-generated code to the same correctness, security, and maintainability standard as other code. Use a verification checklist covering correctness, security, maintainability, and whether the author understands the change; automate checks where possible.
- In operations, teach the team to connect symptoms to architecture causes. Capture recurring paths in runbooks and define escalation boundaries so the Architect helps the team become self-sufficient rather than repeatedly firefighting.

## Access and completion record

All five modules were opened and reviewed in Skilljar. Checkpoint activities and the module quiz were skipped; no checkpoint or quiz answers were submitted. The course displays its module-complete screen after reading, but the checkpoint counters remain at zero. Skilljar may record viewing progress and time spent. The learning-path overview did not count the modules as completed at the time checked.
