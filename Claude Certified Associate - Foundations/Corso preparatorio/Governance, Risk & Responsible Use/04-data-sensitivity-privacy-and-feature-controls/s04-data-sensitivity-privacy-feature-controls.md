# Data Sensitivity, Privacy & Feature Controls

*Module 6 · Screen 04 of 9*

Before any data enters any feature, you should know its sensitivity.

Data classification is the habit that prevents leakage, and the feature-specific controls, Incognito, Memory management, and sandbox awareness, are how you act on that classification when persistence or processing is not appropriate.

## Classify before you upload

Sort data into what is safe to use, what needs review first, and what stays out entirely. Public and internal-low-sensitivity material is generally fine; regulated, confidential, or personal data needs a deliberate check against policy before it goes anywhere near a feature. When you are unsure, the safe default is to ask before uploading. Most teams need three tiers they can apply in seconds:

### Green: Safe to use

Published material, anonymized or aggregated data, or internal documents already cleared for wide sharing.

### Yellow: Review first

Internal documents not meant to leave the company, anything with names or contact details, or draft material tied to a deal or product not yet announced.

### Red: Keep out unless an approved path exists

Regulated data (health, financial, government), credentials and secrets, or anything covered by a confidentiality obligation to a third party.

When you are unsure between two tiers, treat the data as the more sensitive one until you can confirm otherwise.

## Redaction and anonymization

When the substance of a task does not require the sensitive specifics, remove them. Redacting names, account numbers, or identifiers before uploading lets you get the analytical value without exposing the data. Building this habit prevents the most common form of accidental leakage. Redaction works when the task does not depend on the identifiers. Asking for trends across a customer list does not require the customers' names; replacing them with "Customer 1, Customer 2" loses nothing the analysis needs.

### Two redaction failure modes

**Partial redaction.** Removing the name but leaving an account number, a rare job title, or a specific date can still identify someone, especially in a small population. Strip every field that could lead to identification.

**Redaction that breaks the task.** If the work genuinely needs the sensitive specifics, redaction is not the answer. It is better to confirm an approved path for that data or keep it out entirely. Redaction is a tool for the case where sensitivity and necessity do not overlap; it is not a way to make any data safe.

## Feature-specific controls

### Code execution sandbox

Code runs in a sandboxed environment, and uploaded files are processed there.

Review what you upload before running analysis.

### Memory persistence

Memory carries information across sessions.

For sensitive work, that persistence may be exactly what you do not want.

### Incognito mode

Keeps the session out of your chat history and Memory. Incognito chats still follow your organization's data-retention policies and can appear in organizational data exports. Memory exclusion and data retention are separate controls.

Use it for sensitive conversations or confidential inputs that should not surface in history or Memory.

### Org-level Memory controls

Team plans do not have organization-level controls for memory features; on Enterprise, Owners and Primary Owners hold the org-wide Memory controls, including disabling memory for the organization.

Know which plan you are on and who controls the setting. Verify current behavior at the Claude Help Center memory article (support.claude.com).

The controls are only useful if you reach for the right one at the right moment. The habit is: classify first, then pick the control that matches. Green data needs no special control. Yellow data that should not persist across sessions is the case for Incognito, confidential but not regulated, where you want the analysis now without it entering Memory or chat history (your organization's underlying data-retention policy still applies). Red data needs an approved entry point confirmed before anything is uploaded, regardless of Memory settings. The common error is using Incognito and assuming it makes sensitive data safe.

### Incognito does not make red data safe

Incognito controls whether something gets remembered; it does not confirm whether the data was allowed here in the first place. For regulated data, that second question comes first.

## Awareness across entry points, in plain terms

Different claude.ai entry points may handle data retention differently depending on how your organization has configured Claude. You do not need to memorize the technical detail; you need the habit of asking, when in doubt about a given entry point, before uploading. The plain rule: know your data's sensitivity first, then match the feature and its controls to it.

## Worked example: four data decisions

### Applying the tiers

**Anonymized survey data for trend analysis.** Green. Safe to upload; use code execution for verified counts. No personal identifiers present.

**A confidential M&A document for summarization.** Yellow. Needs review against policy first, and Incognito so it does not enter Memory or chat history (it remains subject to organizational data retention). If policy prohibits the entry point, it stays out.

**A spreadsheet of customer PII for cleanup.** Redact or anonymize the identifiers before upload, or keep it out entirely and confirm the approved path with your admin.

**Patient records for a healthcare workflow summary.** This is red and it is the case Incognito does not solve. The data is regulated, so the first question is whether this entry point is approved for protected health information at all. If your organization has not confirmed an approved, compliant path for that data, the correct action is to stop and escalate to your admin. For regulated data, "is this allowed here" is settled before "how do I handle it here."

---

[← Previous](../03-skill-trust-and-feature-level-risk/s03-skill-trust-and-feature-level-risk.md) · [Course index](../README.md) · [Next →](../05-organizational-policies-and-diligence/s05-organizational-policies-and-diligence-as-a-habit.md)
