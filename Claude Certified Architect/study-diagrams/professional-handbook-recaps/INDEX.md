# Claude Certified Architect Professional — handbook recap prompts

36 standalone, source-grounded English prompts and 36 generated 1536 × 1024 PNG recap cards. The same image set is inserted after chapters 1–5 and in the final collection of both IT and EN handbooks. Six cards were regenerated after visual review.

The repository was already on main and `git pull --ff-only origin main` reported up to date at preparation time (HEAD `39fac65`). Existing uncommitted Professional chapter updates and untracked chapter assets were preserved and form the actual handbook snapshot used here. The prompt source excerpts and their line references use that pre-insertion snapshot; its hashes are in [manifest.json](manifest.json). Coverage ranges below were refreshed against the current handbook files; heading links are the stable references.

## Files and use

- [Luna production handoff](LUNA-HANDOFF.md): generation, inspection and later integration procedure.
- [Compact collection of all exact copy](generation-prompts.md): common style and 36 card specifications.
- `prompts/`: standalone prompts, each with full visual direction, exact English copy, per-block source mapping and checking passages.
- [Full IT/EN heading-to-card coverage map](COVERAGE.md).
- [Verification record](verification.json): 36 images, source/copy checks, placements and PDF review status.
- [Style reference](style-reference.png): the user's release-gates visual reference, copied from the established Foundations collection; style only.
- `images/`: the 36 accepted original PNGs used in both handbooks.

The standalone prompt files preserve the approved visible copy, source mappings and the corrections used for the few regenerated cards. Every PNG and the generated PDF placement has been checked; PDF and page-level results are recorded below.

## Chapter image groups

| Chapter | Topic | Cards |
| --- | --- | --- |
| 1 | Discovery, feasibility, architecture choices and business value | 5 |
| 2 | Integration, authority, retrieval, capacity and safe recovery | 8 |
| 3 | Evaluation, experiments, observability and optimization | 7 |
| 4 | Governance, guardrails, risk, data and compliance | 9 |
| 5 | Stakeholders, operations, enablement and lifecycle | 7 |
| Total | Distinct images, reused in both language editions | 36 |

## Production order

Every filename links to the generated PNG. Chapter positions match the inline recap groups; overall order matches the final visual-recap chapter.

| Overall | Chapter | In chapter | Standalone prompt | PNG image | Main source sections (EN) |
| --- | --- | --- | --- | --- | --- |
| 01 | 1 | 1/5 | [START WITH THE PROBLEM AND PROVE FEASIBILITY](prompts/ch01-01-discovery-requirements-feasibility.md) | [PNG](images/ch01-01-discovery-requirements-feasibility.png) | 1.3, 1.4, 1.5 |
| 02 | 1 | 2/5 | [CHOOSE THE SIMPLEST PATTERN THAT FITS](prompts/ch01-02-augmented-workflow-bounded-agent.md) | [PNG](images/ch01-02-augmented-workflow-bounded-agent.png) | 1.6, 1.16, 1.10, 1.15 |
| 03 | 1 | 3/5 | [SPLIT WORK ONLY WHEN DELEGATION PAYS](prompts/ch01-03-decomposition-delegation-contracts.md) | [PNG](images/ch01-03-decomposition-delegation-contracts.png) | 1.7 |
| 04 | 1 | 4/5 | [SELECT MODELS, CONTEXT AND REUSE BY TASK](prompts/ch01-04-model-context-reuse.md) | [PNG](images/ch01-04-model-context-reuse.png) | 1.8 |
| 05 | 1 | 5/5 | [MEASURE BUSINESS VALUE BEYOND TOKEN COST](prompts/ch01-05-business-value-roi-tco.md) | [PNG](images/ch01-05-business-value-roi-tco.png) | 1.9, 1.12 |
| 06 | 2 | 1/8 | [MATCH THE INTERFACE TO OWNERSHIP](prompts/ch02-01-api-cli-mcp-a2a.md) | [PNG](images/ch02-01-api-cli-mcp-a2a.png) | 2.2, 2.3 |
| 07 | 2 | 2/8 | [IDENTITY AND AUTHORITY BELONG IN THE BACKEND](prompts/ch02-02-identity-authorization-least-privilege.md) | [PNG](images/ch02-02-identity-authorization-least-privilege.png) | 2.4, 2.5, 2.6 |
| 08 | 2 | 3/8 | [DISCOVER CAPABILITIES WITHOUT LOSING RECALL](prompts/ch02-03-progressive-discovery-tool-search.md) | [PNG](images/ch02-03-progressive-discovery-tool-search.png) | 2.7, 2.8, 2.9 |
| 09 | 2 | 4/8 | [RETRIEVE THE RIGHT FACT AND THE RIGHT VERSION](prompts/ch02-04-retrieval-policy-applicability.md) | [PNG](images/ch02-04-retrieval-policy-applicability.png) | 2.10, 2.11, 2.12 |
| 10 | 2 | 5/8 | [VERSION THE INDEX AND PROTECT EVERY DATA PATH](prompts/ch02-05-index-generations-isolation.md) | [PNG](images/ch02-05-index-generations-isolation.png) | 2.13 |
| 11 | 2 | 6/8 | [PLAN CAPACITY FROM END-TO-END MEASUREMENTS](prompts/ch02-06-latency-capacity-limits.md) | [PNG](images/ch02-06-latency-capacity-limits.png) | 2.14, 2.15, 2.16 |
| 12 | 2 | 7/8 | [RECOVER FROM FAILURES WITHOUT WEAKENING CONTROLS](prompts/ch02-07-retry-breaker-safe-fallback.md) | [PNG](images/ch02-07-retry-breaker-safe-fallback.png) | 2.16, 2.17, 2.18, 2.19, 2.20 |
| 13 | 2 | 8/8 | [TREAT A WRITE TIMEOUT AS AN UNKNOWN OUTCOME](prompts/ch02-08-writes-idempotency-reconciliation-state.md) | [PNG](images/ch02-08-writes-idempotency-reconciliation-state.png) | 2.20, 2.24, 2.21, 2.22, 2.23, 2.25 |
| 14 | 3 | 1/7 | [COMPARE VERSIONED SYSTEMS ON REPRESENTATIVE CASES](prompts/ch03-01-evaluation-harness-datasets.md) | [PNG](images/ch03-01-evaluation-harness-datasets.png) | 3.2, 3.3, 3.4, 3.8, 3.6 |
| 15 | 3 | 2/7 | [JUDGE THE PATH, CONSISTENCY AND HARD GATES](prompts/ch03-02-trajectory-reliability-release-gates.md) | [PNG](images/ch03-02-trajectory-reliability-release-gates.png) | 3.5, 3.7, 3.8 |
| 16 | 3 | 3/7 | [DISTINGUISH AN OBSERVED LIFT FROM EVIDENCE](prompts/ch03-03-ab-testing-confidence.md) | [PNG](images/ch03-03-ab-testing-confidence.png) | 3.9 |
| 17 | 3 | 4/7 | [CHOOSE THE TEST FOR THE QUESTION](prompts/ch03-04-offline-shadow-canary-ab.md) | [PNG](images/ch03-04-offline-shadow-canary-ab.png) | 3.10 |
| 18 | 3 | 5/7 | [INSTRUMENT THE SYSTEM WITHOUT EXPOSING DATA](prompts/ch03-05-logs-metrics-traces.md) | [PNG](images/ch03-05-logs-metrics-traces.png) | 3.11 |
| 19 | 3 | 6/7 | [DIAGNOSE THE FAILED STAGE BEFORE CHANGING THE MODEL](prompts/ch03-06-root-causes-model-data-drift.md) | [PNG](images/ch03-06-root-causes-model-data-drift.png) | 3.12 |
| 20 | 3 | 7/7 | [OPTIMIZE THE COST OF A CORRECT OUTCOME](prompts/ch03-07-cost-per-correct-outcome.md) | [PNG](images/ch03-07-cost-per-correct-outcome.png) | 3.13 |
| 21 | 4 | 1/9 | [TURN RISKS INTO OWNED CONTROLS AND EVIDENCE](prompts/ch04-01-governance-risk-ownership.md) | [PNG](images/ch04-01-governance-risk-ownership.png) | 4.2, 4.3 |
| 22 | 4 | 2/9 | [PUT EACH CONTROL BEFORE THE EFFECT](prompts/ch04-02-input-action-output-gates.md) | [PNG](images/ch04-02-input-action-output-gates.png) | 4.4, 4.5, 4.6, 4.7, 4.9, 4.8 |
| 23 | 4 | 3/9 | [KEEP RETRIEVED TEXT FROM BECOMING AUTHORITY](prompts/ch04-03-prompt-injection-trust-boundaries.md) | [PNG](images/ch04-03-prompt-injection-trust-boundaries.png) | 4.10, 4.24 |
| 24 | 4 | 4/9 | [DEFINE POSITIVE BEFORE INTERPRETING ACCURACY](prompts/ch04-04-guardrail-matrix-metrics.md) | [PNG](images/ch04-04-guardrail-matrix-metrics.png) | 4.11, 4.12, 4.24 |
| 25 | 4 | 5/9 | [TUNE THE DECISION AND DEFINE CONTROL FAILURE](prompts/ch04-05-thresholds-routing-failure-policy.md) | [PNG](images/ch04-05-thresholds-routing-failure-policy.png) | 4.12, 4.13, 4.14, 4.15 |
| 26 | 4 | 6/9 | [MAKE HUMAN REVIEW MEANINGFUL AND FEASIBLE](prompts/ch04-06-human-approval-binding-capacity.md) | [PNG](images/ch04-06-human-approval-binding-capacity.png) | 4.16, 4.17 |
| 27 | 4 | 7/9 | [FOLLOW THE DATA AND MINIMIZE EACH COPY](prompts/ch04-07-data-map-minimization-privacy.md) | [PNG](images/ch04-07-data-map-minimization-privacy.png) | 4.18, 4.19 |
| 28 | 4 | 8/9 | [VERIFY THE WHOLE DEPLOYMENT BOUNDARY](prompts/ch04-08-residency-retention-compliance.md) | [PNG](images/ch04-08-residency-retention-compliance.png) | 4.20, 4.21, 4.25 |
| 29 | 4 | 9/9 | [EXPLAIN DECISIONS AND LEARN FROM INCIDENTS](prompts/ch04-09-fairness-audit-incident-response.md) | [PNG](images/ch04-09-fairness-audit-incident-response.png) | 4.22, 4.23 |
| 30 | 5 | 1/7 | [COMMUNICATE TRADE-OFFS AND PRESERVE THE REASON](prompts/ch05-01-stakeholders-architecture-decisions.md) | [PNG](images/ch05-01-stakeholders-architecture-decisions.png) | 5.2, 5.7 |
| 31 | 5 | 2/7 | [SEPARATE MEASUREMENT, TARGET AND AGREEMENT](prompts/ch05-02-sli-slo-sla-error-budget.md) | [PNG](images/ch05-02-sli-slo-sla-error-budget.png) | 5.3, 5.4, 5.6, 5.5 |
| 32 | 5 | 3/7 | [TRANSFER THE ABILITY TO OPERATE AND RECOVER](prompts/ch05-03-feedback-handoff-runbooks.md) | [PNG](images/ch05-03-feedback-handoff-runbooks.png) | 5.8, 5.9, 5.10 |
| 33 | 5 | 4/7 | [DISTINGUISH SHARED GUIDANCE FROM ENFORCEMENT](prompts/ch05-04-claude-code-guidance-effective-controls.md) | [PNG](images/ch05-04-claude-code-guidance-effective-controls.png) | 5.11, 5.12 |
| 34 | 5 | 5/7 | [DISTRIBUTE VERSIONED PRACTICES AND SUPPORT ADOPTION](prompts/ch05-05-shared-assets-champions-adoption.md) | [PNG](images/ch05-05-shared-assets-champions-adoption.png) | 5.12, 5.13, 5.14 |
| 35 | 5 | 6/7 | [MEASURE ACCEPTED WORK, NOT GENERATED VOLUME](prompts/ch05-06-productivity-code-review-cost.md) | [PNG](images/ch05-06-productivity-code-review-cost.png) | 5.15, 5.16 |
| 36 | 5 | 7/7 | [GOVERN CHANGE THROUGH MIGRATION AND RETIREMENT](prompts/ch05-07-lifecycle-migration-retirement.md) | [PNG](images/ch05-07-lifecycle-migration-retirement.png) | 5.17, 5.19 |

## Content verification and limits

Every panel, example and reminder maps to supplied handbook sections, with those passages included in its standalone prompt. The copy preserves hard constraints, authority boundaries, source-specific example assumptions and important exceptions. All five chapters and both appendices are represented in COVERAGE.md. These are concise study recaps, not copies of every paragraph, code listing, glossary definition or formula.

The source handbooks include original tutoring explanations, invented figures and quantitative extensions. The recaps identify numerical examples as illustrative rather than presenting them as official exam content, provider prices or universal thresholds. HIPAA/PHI/BAA remain where part of the compliance material; personal healthcare/vendor scenarios were not reintroduced. Source claims about API/runtime details remain edition-bound, and the Exam Guide revision effective 7 December 2026 was not independently audited. No external browsing or source enrichment was used.

The existing Foundations updated PDFs were checked: EN 266 pages, IT 272 pages; each ends with 40 single-image recap pages and a final recap bookmark. A rendered final-collection page was visually inspected. This confirms the requested presentation precedent; it is not a full new audit of all Foundations pages.

## Production status

- 36 accepted PNGs at 1536 × 1024 (3:2); six cards were regenerated after visual inspection.
- Both handbooks contain all 36 images after their relevant chapters and the same 36 images again in the final collection (72 new placements per edition).
- [Italian PDF](../../output/pdf/Architect-Professional-Study-Handbook-IT.pdf): 189 pages; the final collection is pages 154–189.
- [English PDF](../../output/pdf/Architect-Professional-Study-Handbook-EN.pdf): 183 pages; the final collection is pages 148–183.
- Each final collection has 36 consecutive pages with exactly one recap image per page, in order. The embedded image data for all 36 cards matches between editions.
- Both PDFs contain eight chapter bookmarks and eight working contents links, including the final recap chapter. No blank pages were found.
- Rendered visual samples covered both covers and contents pages, chapter transitions, code and figure pages, inline recap groups, and dense/edge pages in the final collections. All 36 source PNGs were separately reviewed.
- Verification scripts checked all 144 new Markdown image links, 144 placements, image dimensions, recap caption counts, page ranges, bookmarks, contents links and blank-page absence.
- The 7 December 2026 exam-guide revision remains outside this image-production check.

The renderer parses fenced code before headings so example headings cannot create false chapter bookmarks. It recognizes the HTML pagebreak marker between final-collection cards.
