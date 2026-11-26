# Analyzing Requirements and Use Cases with Claude

*Module 4 · Screen 02 of 10*

Most real work starts from messy inputs: a long document, a thread of half-formed emails, a verbal ask. Before you can build anything, the requirements have to be extracted, structured, and pressure-tested.

Claude is a strong partner for exactly that translation, turning raw inputs into testable requirements others can act on. Claude can take unstructured material and return structure by pulling the requirements out of a document, organizing them, and flagging what is ambiguous or missing. Upload raw inputs and ask Claude for a structured analysis, rather than a narrative summary.

## Translating business needs into task definitions

A business need stated as "we need better reporting" is not actionable. Claude can help convert that business need into specific task definitions: what report, for whom, how often, drawn from what data, and in what format. Each becomes a requirement you can build against and check completion on.

## Worked example: an RFP response workflow

### The workflow

A proposal team responds to client RFPs. The inputs are a 40-page RFP document and a scattered email thread of internal answers. The recurring task: turn that into a structured list of answerable requirements.

### The prompt

"From the attached RFP and the email thread, extract every distinct requirement the client is asking us to address. For each, give a short label, the exact RFP section it comes from, whether our thread already has an answer, and any requirement that is ambiguous and needs clarification. Return it as a table."

The output: A requirements table the whole team can work from: each row a requirement, traced to its RFP section, marked answered or open, with ambiguities flagged for a clarifying question to the client.

This is a Project, not a one-off Chat. Past winning proposals live in the knowledge base, the Skills carry the formatting steps, and the standing instructions hold the extraction format. No technical build is required. The standing instructions and knowledge base live in the Project's configuration; the Skills live at the account level and apply everywhere, this Project included. Module 5 covers the configuration in depth.

## Pressure-testing the requirements

Extraction is the first pass; pressure-testing is what makes the output trustworthy. Ask Claude to challenge its own list:

"Review the requirements you extracted. Which are ambiguous as written? Which could be interpreted two ways by our proposal team? Which imply a requirement the RFP states only indirectly?"

This surfaces the hidden requirements, the ones buried in a subordinate clause or implied by an evaluation criterion, that cost teams the bid when missed. The structured list plus a pressure-test pass is a far stronger foundation than either alone, and it is the Discernment habit from Module 3 applied at the requirements stage.

---

[← Previous](../01-module-introduction/s01-workflow-integration-solution-design.md) · [Course index](../README.md) · [Next →](../03-research-planning-and-process-optimization/s03-research-planning-process-optimization.md)
