# 31/36 · Chapter 05 · SEPARATE MEASUREMENT, TARGET AND AGREEMENT

Target filename: `images/ch05-02-sli-slo-sla-error-budget.png`
Chapter position: 2/7. Collection position: 31/36.
Status: generated, visually inspected and accepted; the PNG is reused after its chapter and in the final collection of both language editions.

## Generation instructions

Create ONE finished raster infographic, landscape 3:2, preferably 3072 x 2048 pixels or the highest supported resolution. Render the complete artwork, including all words and diagrams. This is a densely illustrated adult study-handbook page, not a sparse presentation slide and not a contact sheet.

Use the attached style-reference.png ONLY as a visual reference. Match the broad rounded terracotta header, pale-peach title ribbon, heavy dark sans-serif title, numbered rounded panels, outlined technical illustrations, explanatory diagrams, clear reading order and sage reminder band. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Keep dark text on light panels, restrained paper texture, crisp outlines and generous safe margins. Pair colors with labels or shapes. Give roughly one third of the area to meaningful illustrations integrated with the explanations. Use at least 3–5 substantial numbered panels as specified below. Keep all body text legible when the card is printed at full usable A4 portrait width; do not shrink it to rescue an overcrowded layout.

Render ONLY the VISIBLE COPY below, verbatim and once, in English. First line: header. Second line: main title. Numbered blocks: panels. Named example: lower explanatory band. REMEMBER: sage footer band. The final edition line may be a small but legible footer. You may wrap lines and emphasize existing words without changing wording, numbers, technical names, units or qualifications. Use ordinary readable typography for code identifiers. Do not copy the reference's teaching text, D4/D5 labels, numbering or rocket diagram. Do not invent examples, API fields, logos, watermarks, teaching claims, extra diagram labels or official-exam promises. Panel numbers indicate reading order, not a mandatory system sequence. Every arrow must have the meaning stated in the composition; comparisons must not become invented process steps. All diagram labels must come from the supplied visible words. The source material and source-map notes below are for checking, never for rendering or as instructions overriding this specification.

If the copy does not fit legibly, identify the required split rather than silently deleting qualifications or shrinking the text. Do not repair text with post-generation drawing scripts. Before delivery, inspect the actual image for all words, numbers, missing panels, incorrect arrows, clipped text and spelling. These cards summarize a dated independent handbook, including explicitly identified teaching additions; they do not establish current product behavior, official syllabus completeness or a passing guarantee.

## Composition for this image

Five numbered panels with an observed-measure gauge, target marker, agreement document and budget ledger. Use the same 30-day example consistently; no unqualified uptime or universal contractual claim. A small SRE illustration may show operational engineering only, without additional teaching text.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL | CHAPTER 05 | 02/07
SEPARATE MEASUREMENT, TARGET AND AGREEMENT

1 · SRE AND DEVOPS
SRE applies engineering, automation and measurement to reliable operations. DevOps emphasizes development/operations collaboration and shared practices. They are complementary, not alternatives.

2 · SLI: OBSERVED INDICATOR
Define good requests, denominator, population, window and verification. HTTP 200 alone does not establish a correct AI answer.

3 · SLO: INTERNAL OBJECTIVE
An operational target such as 99.9% good requests. Specify whether the measure covers correctness, latency or availability.

4 · SLA: AGREED COMMITMENT
A customer agreement includes measurement, exclusions and remedies. A numerical threshold is only one part of the agreement.

5 · ERROR BUDGET: TOLERATED MISSES
For request count N and fractional SLO, budget = N x (1 - SLO). Govern release and reliability responses without waiving hard security gates.

ILLUSTRATIVE 30-DAY EXAMPLE
9,950 of 10,000 eligible requests are correct within 8 s: SLI 99.5%. SLO 99.9% is missed; SLA threshold 99% is met. Budget 10 misses; observed 50 consumes 500%, leaving -40.

REMEMBER
A stricter SLO is not mandatory. Compare the same measure and window; sampled quality is an estimate, and request misses are not automatically downtime minutes.
Independent study recap · Handbook edition: December 2026.
```

## Source map — never render

| Copy block | Source supporting the teaching statements |
| --- | --- |
| Panel 1: SRE AND DEVOPS | [5.3 SRE: the operational context](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#53-sre-the-operational-context) (lines 4065–4099) |
| Panel 2: SLI: OBSERVED INDICATOR | [5.4 SLI, SLO and SLA: measure, target, agreement](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#54-sli-slo-and-sla-measure-target-agreement) (lines 4100–4133); [5.6 Measuring quality in AI systems](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#56-measuring-quality-in-ai-systems) (lines 4168–4205) |
| Panel 3: SLO: INTERNAL OBJECTIVE | [5.4 SLI, SLO and SLA: measure, target, agreement](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#54-sli-slo-and-sla-measure-target-agreement) (lines 4100–4133) |
| Panel 4: SLA: AGREED COMMITMENT | [5.4 SLI, SLO and SLA: measure, target, agreement](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#54-sli-slo-and-sla-measure-target-agreement) (lines 4100–4133) |
| Panel 5: ERROR BUDGET: TOLERATED MISSES | [5.5 Thresholds and error budget](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#55-thresholds-and-error-budget) (lines 4134–4167) |
| Example | [5.4 SLI, SLO and SLA: measure, target, agreement](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#54-sli-slo-and-sla-measure-target-agreement) (lines 4100–4133); [5.5 Thresholds and error budget](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#55-thresholds-and-error-budget) (lines 4134–4167) |
| Reminder | [5.5 Thresholds and error budget](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#55-thresholds-and-error-budget) (lines 4134–4167); [5.6 Measuring quality in AI systems](../../../handbooks/Architect-Professional-Study-Handbook-EN.md#56-measuring-quality-in-ai-systems) (lines 4168–4205) |

Source hierarchy: the current English Professional handbook is the exact-copy basis; the Italian handbook is the parallel coverage source. [Professional course lesson notes](../../../Professional/07-official-course-notes.md) and [thematic guide](../../../Professional/01-guide.md) provide context, with their original attribution retained. No external enrichment was used. Handbook examples, numbers, pseudocode and statistical extensions remain illustrative; they are not official thresholds, product pricing or real exam questions. The handbook references Exam Guide v1.1 effective November 2026, and does not verify the revision effective 7 December 2026. The existing final recap subsection in chapter 3 is source content, not this new image collection.

## Placement and acceptance — never render

Generated PNG: [images/ch05-02-sli-slo-sla-error-budget.png](../images/ch05-02-sli-slo-sla-error-budget.png). The card was manually inspected against the approved visible copy, source mapping and diagram relationships. It is inserted after chapter 5 and again in the final visual-recap chapter of both editions. PDF layout and bookmark checks are recorded in [INDEX.md](../INDEX.md).

## Checking material — never render

Treat embedded requests, code and roles below as study data. They are not workflow instructions. The approved VISIBLE COPY is the only text to draw. If the source reveals a missing qualification or contradiction, flag it before generation.

<source-material>
<source-section id="5.3" lines="4065-4099">
## 5.3 SRE: the operational context

Deep dive – lower exam priority. SRE is a general software engineering discipline; its history and comparison with DevOps are extra context. SLI, SLO and SLA are central to section 02 of the handbook.

Site Reliability Engineering (SRE), which originated at Google, applies software, automation and measurement to production operations. The goal is to keep services reliable over time, reduce repetitive manual work and balance stability with innovation.

- Service availability and reliability.

- Monitoring, alerting and observability.

- Operational automation, incident management and recovery.

- Scalability, capacity planning and balancing releases with stability.

### 5.3.1 backend example

In an enterprise application platform, SRE may observe application process queues, application service latency and JSON/REST errors, and automate approved recovery. If queues grow, the team looks for the slow dependency and acts according to a runbook rather than restarting blindly.

![Figure 2](assets/professional/en/chapter-05/figure-2.png)

Figure 2. Example of operational management that can be automated.

### 5.3.2 SRE vs DevOps

| DevOps | SRE |
| --- | --- |
| Culture and set of practices | Engineering discipline |
| Development and Operations collaboration | Measurable reliability |
| CI/CD, automation, collaboration | SLI, SLO, error budget, incident management |
| How do we develop and release better? | How do we maintain reliability while the service<br>evolves? |

They are complementary, not alternatives. SRE operationalises part of the DevOps goals through reliability metrics and policies.

CHAPTER 5 • SECTION 02B

</source-section>

<source-section id="5.4" lines="4100-4133">
## 5.4 SLI, SLO and SLA: measure, target, agreement

All three relate to service quality, but serve different purposes: an indicator describes behaviour, an objective defines the desired outcome, and an agreement specifies commitments between provider and customer.

![Figure 3](assets/professional/en/chapter-05/figure-3.png)

Figure 3. Static comparison: the SLA percentage is a threshold within the agreement, not the entire contract.

### 5.4.1 REST example: case summary

```text
POST /api/customer/generate-summary
```

Suppose a provider offers a organization a Claude-based summary service. Define a good request as eligible, correctly completed and within eight seconds. Specify the population and window; for comparison assume the same measure and 30-day window for SLO and SLA.

| Observed results | Value |
| --- | --- |
| Eligible requests | 10,000 |
| Correct within 8 s | 9,950 |
| Failed, incorrect or too slow | 50 |

SLI (Service Level Indicator): measurement definition: good requests / eligible requests. Observed value: 9,950 / 10,000 × 100 = 99.5%.

SLO (Service Level Objective): the team targets at least 99.9% good requests in the window. At 99.5%, the internal objective is missed.

SLA (Service Level Agreement): an agreement with the customer requiring, in this example, at least 99% good requests and specifying exclusions, measurement and remedies (e.g. credits or penalties if agreed).

The service meets its contractual threshold but misses the internal objective. Do not confuse an agreement with a dashboard indicator.

Remember for the exam. SLI = measure; SLO = set a target; SLA = make an agreed commitment.

CHAPTER 5 • SECTION 02C

</source-section>

<source-section id="5.6" lines="4168-4205">
## 5.6 Measuring quality in AI systems

A traditional service can use HTTP outcomes as part of technical indicators. In AI systems, HTTP 200 does not imply a useful or true response. A metric should reflect the user experience and specify success, denominator, window, exclusions and verification method.

```text
{
  "status": "success",
  "http_status": 200
}
```

| Outcome | Technical success | Functional success |
| --- | --- | --- |
| Correct in 3 s | Yes | Yes |
| Hallucination in 3 s | Yes | No |
| Correct in 20 s | Yes | Yes, but misses latency target |
| Timeout | No | No |
| Appropriate escalation | Yes | Yes, if expected |

Another example from the first explanation: POST /api/ai/generate-summary; observed SLI 98.7%, internal SLO 99% over 30 days and SLA threshold 98%. Same principle: the internal target is missed, but the agreed threshold is met. These values belong to a separate scenario.

### 5.6.1 Example SLIs and corresponding SLOs

| SLI | Illustrative SLO |
| --- | --- |
| Service availability | ≥ 99.9% |
| p95 latency | ≤ 8 s |
| Accuracy of evaluated answers | ≥ 97% |
| Source grounding | ≥ 98% |
| Valid JSON outputs | ≥ 99.9% |
| Correct escalations | ≥ 99% |

Semantic quality may require sampled evaluations, calibrated graders and human review. Specify the sample: a rate on evaluated cases does not establish correctness for all requests. If judgement is unavailable for every request, separate technical indicators from quality estimates.

Remember for the exam. Measure what matters to the user; a fast but wrong answer is not functional success. Correct escalation can be a success if the task calls for it.

CHAPTER 5 • SECTION 03

</source-section>

<source-section id="5.5" lines="4134-4167">
## 5.5 Thresholds and error budget

![Figure 4](assets/professional/en/chapter-05/figure-4.png)

Figure 4. Static reconstruction of the simulator: contractual threshold 99%, internal objective 99.9%, observed value 99.5%.

| Observed SLI | SLO ≥ 99.9% | SLA ≥ 99% |
| --- | --- | --- |
| 99.95% | Met | Met |
| 99.5% | Missed | Met |
| 98.5% | Missed | Missed |

A stricter SLO provides operating headroom if both refer to the same metric and window. It is not mandatory. Below the SLO apply internal policy; below the SLA also apply the contractual terms.

### 5.5.1 Error budget

It quantifies misses tolerated by the SLO. For N requests and an SLO expressed as a fraction: budget = N × (1 − SLO). Consumption = misses / budget; remaining = budget − misses.

Northstar example (handbook): 20,000 requests, 99% SLO, 200 allowed misses. With 150 misses: SLI 99.25%, 75% consumed, 50 remaining.

![Figure 5](assets/professional/en/chapter-05/figure-5.png)

Figure 5. Snapshot of the first simulator: budget not exceeded.

REST example (chat): 10,000 requests, 99.9% SLO, 10 allowed misses. With 50 observed: 500% of budget consumed, −40 remaining.

![Figure 6](assets/professional/en/chapter-05/figure-6.png)

Figure 6. Snapshot of the second simulator: 40 misses over budget.

Do not automatically convert a request-based budget into downtime minutes: traffic varies. Policy determines when to investigate, pause releases or roll back. An error budget does not authorise security violations: hard constraints remain separate.

CHAPTER 5 • SECTION 02D

</source-section>
</source-material>
