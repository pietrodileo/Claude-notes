# Original scenario exercises

[← Architect guide](../README.md) · [Professional index](README.md) · [Decision matrix](../DECISIONS.md) · [Sources](../SOURCES.md)

Written for this guide. These are not real exam questions or a calibrated simulation of exam difficulty. Numerical values are scenario assumptions. Explain your choice before reading the answer.

## 1 Auditing a workflow

A company extracts invoice data using a known schema. It chose a fixed workflow and requires every result to be explainable to an auditor. Which statement is correct?

A. A fixed path guarantees identical LLM values on every execution.

B. Input, output, version, and control evidence are needed; the workflow improves path control without guaranteeing identical outputs.

C. Any agent makes auditing impossible.

D. `temperature: 0` removes the need to retain traces.

**Answer B.** Auditing requires reconstructable decisions and checks. A confuses orchestration with sampling; C excludes agents with adequate traces; D attributes an unsupported guarantee to a parameter. Guide 2 and 11; D1/D4.

## 2 A case for an agent

A service investigates technical incidents. Initial evidence determines which logs to inspect and hypotheses to test; paths are not known in advance. An agent prototype outperforms the baseline on the incident set within budget. It can only read and recommend. Which choice is best supported?

A. Require one call because the fewest components always make the correct solution.

B. Use the agent with budgets, stopping conditions, traces, and outcome evaluations.

C. Immediately give the agent production write access.

D. Create one agent per available tool without further measurement.

**Answer B.** Both an adaptation requirement and measured benefit exist. A ignores requirements; C unnecessarily expands authority; D does not demonstrate the benefit of splitting work. Simplicity is relative to satisfying the task. Guide 2–3 and 13; D1/D5.

## 3 When a more capable model is appropriate

A cheap extractor fails a 98% accuracy requirement on critical cases. You verified that evidence is present, inputs are not truncated, and output format is valid. A more capable model reaches 99% on the same set within cost and latency budgets. Which choice has the strongest evidence?

A. Keep the cheap model because changing models always fixes the wrong layer.

B. Adopt the more capable model after regression checks and retain monitoring.

C. Lower `max_tokens` until costs fall.

D. Declare all schema-compliant answers correct.

**Answer B.** The model is a legitimate causal variable when evidence supports it. A turns a heuristic into dogma; C can truncate output; D confuses structure with content. Evaluation results remain evidence rather than certainty about future traffic. Guide 4 and 10; D2/D4.

## 4 Discovery and authorisation

A multi-tenant assistant loads tools on demand. Its `read_invoice` tool accepts `tenant_id`; the backend uses a service credential that can read every invoice. Which intervention is necessary?

A. Hiding the tool on irrelevant turns is sufficient.

B. Tell the model to choose the correct tenant in the prompt.

C. Derive identity from authenticated context and authorise the tenant and invoice in the backend.

D. Add another agent to check the first agent’s selection.

**Answer C.** Policy must hold even when the model chooses incorrect arguments. A optimises context, not privileges; B remains guidance; D adds a probabilistic check while leaving the backend exposed. Guide 7–8; D3/D5.

## 5 Retrieval after migration

Answers worsen after replacing the document encoder. The query encoder is unchanged. The service reports no HTTP errors. What is the most useful first check?

A. Embedding compatibility and consistency of the active index generation.

B. Increase `temperature`.

C. Immediately move to a larger model without inspecting chunks.

D. Reduce stored document count without diagnosis.

**Answer A.** The change affects the retrieval space. Compare retrieved evidence and configurations before concluding the cause. B cannot repair incompatible vectors; C replaces generation without checking its input; D may remove useful coverage. Guide 9 and 11; D3/D4.

## 6 Full context or RAG

You have a stable 50,000-token corpus and identical permissions for all users. The window and output budget permit including it in full. You have not measured either alternative. Which decision is justified?

A. Full context must be more accurate because the corpus fits.

B. RAG is mandatory for every document question.

C. Compare full context with caching against RAG on representative questions, including cost and latency.

D. Immediately fine-tune the model to memorise the corpus.

**Answer C.** Fit makes a simple alternative plausible but does not demonstrate quality. A ignores context rot; B mandates unmeasured infrastructure; D does not resolve evidence selection and updates. Guide 5–6 and 9; D2/D3/D4.

## 7 Valid JSON

A financial tool receives a valid object through `strict tool use` with `amount: 1000` and `currency: "USD"`. The original invoice was in EUR. How should the call be handled?

A. Execute it: validated schema compliance proves correctness.

B. Validate currency, amount, and authorisation against the document and service state before execution.

C. Accept it if the model reports high confidence.

D. Execute it and rely on logs for later correction.

**Answer B.** Structural constraints do not verify correspondence with the invoice or authority to pay. A conflates properties; C uses uncalibrated confidence; D places the check after the effect. Guide 4, 8, and 13; D2/D5.

## 8 Optimisation under retention constraints

An organisation uses the first-party API to process patient data under a BAA and wants to optimise non-urgent requests. The consulted documentation’s exclusions apply in this scenario: Batch API is not covered. Which choice respects the constraint?

A. Use Batch API because it is cheaper and the work is asynchronous.

B. Retain the eligible path and assess caching or other optimisations compatible with agreements and evaluations.

C. Submit the same batch requests with a prompt prohibiting retention.

D. Remove application logs and assume every endpoint is then covered by the BAA.

**Answer B.** Urgency is not the only criterion. A ignores feature eligibility; C does not change service data handling; D does not extend the agreement. An asynchronous application worker using an eligible endpoint is distinct from the Message Batches API product. Guide 12 and 14; D4/D5.

## 9 A regression hidden by the average

A new prompt improves the average score but omits required review in rare account-deletion cases. p95 latency is unchanged. What justifies blocking release?

A. Nothing: average quality and latency suffice.

B. A safety-invariant regression has a separate gate and cannot be offset by the average.

C. A more expensive judge on the same generic cases is sufficient.

D. Every output must be read by a human regardless of task or risk.

**Answer B.** Evaluate the critical segment and check the control before execution. A uses the wrong approval metric; C adds no coverage; D ignores risk-based design and can make the system unusable without guaranteeing correctness. Guide 10–11 and 13; D4/D5.

## 10 Streaming and verification

A policy requires every published response to be verified before exposure. The check runs only on complete answers. The team wants to show every token immediately to reduce perceived latency. Which assessment is correct?

A. Streaming removes the delay without other effects.

B. The proposal violates pre-publication control; buffer the text or redesign and validate incremental checking.

C. Publish first and remove incorrect answers later.

D. Increasing `temperature` makes verification faster.

**Answer B.** Compare time to first token with the publication boundary. A and C expose content before approval; D does not address the constraint. Status messages can improve the experience without exposing unverified answers. Guide 12–13; D3/D5.

## 11 Two complementary controls

An agent reads customer emails and prepares refunds. Large refunds are a necessary function but require human approval. Select exactly TWO appropriate interventions.

A. Remove account-deletion tools, which are outside its task.

B. Leave all powers in place and only increase logging.

C. Enforce a service-side gate requiring approval for the exact above-threshold operation.

D. Always allow execution if the model writes “I am certain.”

**Answers A and C.** A removes unnecessary capabilities; C protects a necessary capability. They are complementary. B is only detective; D is not an authorisation policy. Approval must remain valid for the amount, currency, and recipient actually used. Guide 8 and 13; D3/D5.

## 12 Handoff and service commitments

A sponsor proposes “100% accuracy forever,” and the operations team has received neither datasets nor runbooks. What is the most useful next step?

A. Accept and attach the architecture diagram.

B. Define measured quality, SLOs, and error handling; transfer architecture, evaluations, owners, and operational procedures.

C. Present public model benchmarks as proof of the contractual outcome.

D. Double the agent count before clarifying requirements.

**Answer B.** Connect a realistic commitment to evidence and responsibility. A promises an unproven property; C confuses benchmarks with the workload; D adds cost before discovery. Guide 1 and 15; D6.


## 13 Validator-driven effort escalation

A high-volume claims pipeline returns structured summaries. A cheap, low-effort pass is fast; a stronger pass costs more. A deterministic validator can verify every required field against the source claim, and it rejects uncertain or inconsistent cases. The team has not measured the low-effort cascade yet. Which experiment best tests whether it should replace a stronger single call?

A. Accept every low-effort result that has valid JSON.

B. Route validator rejects to a bounded higher-effort or human-review path, then compare total cost per accepted task, false accepts, quality, and tail latency against the stronger-call baseline.

C. Assume the course’s reported 40% savings applies to this workload.

D. Retry every output twice at low effort and stop when the model says it is confident.

**Answer B.** The validator creates a possible escalation gate, but only measured false accepts and end-to-end economics justify it. A checks structure, not whether the content matches the source; C generalises one workload’s measurement; D risks loops and relies on uncalibrated confidence. Guide 4 and 10; D2/D4.

## 14 Discovering tools without weakening authorization

An assistant has 280 tools across 12 servers. Definitions consume a large portion of context, and several similar tools are selected incorrectly. The team uses a Claude API configuration that supports tool search. Which change best addresses the problem?

A. Mark rarely used tools with `defer_loading: true`, add tool search, keep common tools readily available, and retain backend authorization on every call.

B. Remove authentication from deferred tools because they are hidden until discovered.

C. Send every tool definition in the active prompt and raise model effort.

D. Give the model a shared administrator credential so a wrong selection cannot be denied.

**Answer A.** Tool search reduces what is loaded into active model context; all definitions are still supplied to the API, and deferral does not enforce access. B confuses discovery with authorization; C preserves the context and choice overload; D broadens the impact of a wrong call. Test search recall and cache behavior on the deployed API. Guide 7–8; D3/D5.

## 15 Reliability metrics and safe rollout

An agent completes 80% of claims correctly per run. Customers may rely on it for several claims in sequence, so the team needs a measure of the chance that every one of three runs succeeds. A new version improves the offline mean by 2%, but has not seen live traffic. Which plan is strongest?

A. Gate on `pass@3` alone, then switch all traffic at once.

B. Measure `pass^3` across representative repeated trials, then use a shadow run or stable customer/case-level A/B assignment with a predefined primary outcome and latency, cost, and safety guardrails; ramp gradually.

C. Use only one deterministic golden-set run because online outputs vary.

D. Assign each individual request independently to a variant and compare whichever version has the higher mean after one day.

**Answer B.** `pass^3` asks whether all three attempts succeed; `pass@3` asks whether at least one succeeds. Shadow testing limits exposure, while stable assignment avoids one case crossing variants. Predefined guardrails and gradual rollout make the comparison actionable. A measures the wrong reliability property and has no safe rollout; C misses stochastic variation; D risks contamination and arbitrary stopping. Statistical power and run duration still depend on traffic and expected effect. Guide 10 and 12; D4.

## 16 Delegating a partner-owned task

A repair-network partner operates its own scheduling agent. Harbor Line must ask it to negotiate appointment slots, wait for a long-running task, receive status, and hand the result back. Harbor Line does not own the partner’s scheduling tools. Which integration pattern is the closest fit?

A. Expose every partner tool as a local MCP server and make Harbor Line’s model reproduce the negotiation.

B. Use A2A task delegation: discover the partner through its Agent Card, authenticate to the advertised endpoint, track task status, and evaluate completion and failure handling.

C. Call a fixed API endpoint once and treat the immediate response as the completed booking.

D. Ask the model to navigate the partner’s website without a contract or authorization boundary.

**Answer B.** The partner owns the whole asynchronous outcome, which is task-level delegation. MCP is suitable when the model needs to select individual reusable capabilities; a direct API is preferable for a known deterministic operation but does not, by itself, model the partner’s long-running task lifecycle. A adds an unnecessary tool mirror; C ignores asynchronous status; D has no reliable contract. A2A is a separate open protocol, so validate the partner’s version, authentication, and task semantics. Guide 7–8; D3/D5.
