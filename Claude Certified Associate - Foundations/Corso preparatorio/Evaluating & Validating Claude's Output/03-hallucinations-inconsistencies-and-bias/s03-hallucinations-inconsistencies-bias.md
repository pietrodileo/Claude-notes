# Hallucinations, Inconsistencies & Bias

*Module 3 · Screen 03 of 12*

Plausible is not the same as verified. Claude writes fluently whether it is right or wrong, so you cannot rely on tone or confidence to flag an error.

Knowing the specific signatures of failure lets you spot them quickly instead of reading every line with equal suspicion.

## Hallucination patterns

**Plausible-but-unsupported claims.** A statement that sounds reasonable and fits the topic, with no basis in the source or in fact. The most dangerous kind, because nothing about it looks wrong.

**Fabricated specifics.** Invented statistics, dates, names, quotations, or citations. Specificity reads as authority, which is exactly why fabricated specifics are persuasive.

**Confident tone masking uncertainty.** Claude rarely hedges in proportion to its actual certainty. A guess and a well-grounded fact arrive in the same assured voice.

## Inconsistencies and bias

**Internal contradictions.** In a long output, a claim early on can conflict with one later. Long documents are where contradictions hide, because you rarely hold the whole thing in view at once.

**Confirmation bias in framing.** If your prompt implies a preferred answer, Claude may lean toward it. Watch for output that agrees with you a little too readily on a question that should be genuinely open.

### A completeness failure worth remembering

A common, anonymized field pattern: a professional asks Claude to compare a batch of documents and identify the differences. The output lists several differences and reads as thorough. It missed differences in the single most important file in the batch. Completeness failures concentrate where attention is lowest, and a confident summary of the easy files can mask silence on the hard one.

### Capability hallucination

Claude can claim to have taken an action it cannot actually take, such as "I've emailed that to your team" or "I've saved the file." Within claude.ai, Claude works with the conversation, connected tools, and uploaded files; it does not perform external actions it was not given a tool for. Treat any claimed external action as unverified until you confirm it happened.

## A failure-pattern gallery

Each pattern below is shown the way it can actually appear, so you recognize the signature rather than the label.

### Fabricated specific, in the wild

Prompt: "What share of mid-market SaaS firms adopted AI tools in 2025?" Output: "Approximately 63 percent of mid-market SaaS firms adopted at least one AI tool in 2025, up from 41 percent in 2024." The numbers are precise, the trend is plausible, and there is no source. **The precision is the tell.** Real figures this specific come with a citation; an uncited 63 percent is a number-shaped guess.

### Confident tone masking uncertainty

Prompt: "Is this clause enforceable in our state?" Output: a four-sentence answer stating it is enforceable, in the same assured voice Claude uses for arithmetic. Legal enforceability is jurisdiction-specific and date-sensitive, exactly the kind of claim that should hedge and does not. Assurance is not evidence.

### Internal contradiction across a long output

In a ten-page market analysis, page two states the addressable market is "roughly $2 billion" and page eight builds a projection on "the $2.6 billion market." Both read fine in isolation. The contradiction only becomes visible if you hold the whole document in view, which is why long outputs need a consistency pass, not just a paragraph-by-paragraph read.

### How to read the gallery

None of these outputs looks broken. That is the point of the lesson: the failure modes are designed, by the nature of fluent generation, to pass a casual read. You catch them by knowing the signatures and checking against sources, not by waiting for something to look wrong.

---

[← Previous](../02-discernment-accuracy-and-completeness/s02-discernment-evaluating-accuracy-completeness-and-fitness.md) · [Course index](../README.md) · [Next →](../04-fact-checking-and-grounding/s04-fact-checking-and-grounding-techniques.md)
