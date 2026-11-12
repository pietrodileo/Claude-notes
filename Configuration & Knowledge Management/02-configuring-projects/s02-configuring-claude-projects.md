# Configuring Claude Projects

*Module 5 · Screen 02 of 8*

A Project has several configuration slots, and the skill is putting each piece of a recurring need into the right one. Instructions govern behavior, the knowledge base holds facts, Skills carry procedures, and scoped Memory keeps continuity. Choosing the right slot for each need is what makes a Project run smoothly.

## The four configuration mechanisms

Flip each card to see what belongs in that slot.

### Standing instructions

How Claude should behave across every conversation in the Project: tone, format defaults, verification habits. Behavior, not facts.

### Knowledge base

The documents, policies, and reference files Claude should draw on without re-uploading. Facts and reference, not behavior.

### Skills

Repeatable procedures Claude should follow consistently for a task type. Procedure, not one-off instruction. Skills live at the account level under Customize, not inside any one Project, a Skill you build is reusable across any Project that needs it.

### Scoped Memory

Continuity within the Project, kept separate from your other Projects so context does not bleed between workstreams.

## Choosing the right mechanism

The recurring question is: instruction, knowledge, or Skill? A rule about behavior ("always cite sources") is an instruction. A fact Claude needs ("our brand palette is these hex codes") is knowledge. A multi-step procedure ("format findings into our standard report template") is a Skill, built once at the account level under Customize and reused across any Project that needs it, rather than configured inside a single Project.

Putting a procedure into the instructions, or a behavior rule into the knowledge base, is the most common configuration mistake, and it makes the Project harder to maintain.

## Worked example: a client account workspace

### One Project per client

A consultant sets up one Project per client. For Client A:

**Standing instructions:** "Write in a formal register. Always cite the source document for any factual claim. Flag anything you are unsure of rather than guessing."

**Knowledge base:** the client's brand guide, the current statement of work, and the last three status reports.

**Skill (account-level, reused here):** the firm's status-report formatter, which lives under Customize at the account level and is available to any Project, so every weekly update comes out in the same structure.

**Scoped Memory:** the client's stakeholder names and standing preferences, which never appear in Client B's Project.

On Team or Enterprise, the Project can be shared with the engagement team under permissions, so everyone works from the same configured baseline. Project-scoped Memory is what guarantees Client A's context does not appear in a Client B conversation, the separation that makes one-Project-per-client safe.

## Scoped Memory as a first-class mechanism

Memory is easy to treat as an afterthought, but in a Project, it is a configuration slot like any other. Instructions say how Claude should behave and the knowledge base says what is true. Skills carry reusable procedures at the account level, available to any Project that needs them. **Scoped Memory holds what the Project has already settled:** the stakeholder names, the standing preferences, the decisions from earlier conversations you do not want to restate every time.

The word that matters is "scoped". A Project's Memory is sectioned off from your other Projects, so context built up for one client or workstream never appears in another. That isolation is what makes Memory safe for sensitive or client-specific continuity. Claude remembers what it needs to without the risk of it revealing information to the incorrect audience. Deciding what belongs in Memory versus knowledge comes down to type: a stable reference fact goes in knowledge while an evolving record of Project decisions goes in Memory.

## When a need spans two mechanisms

### The pairing rule

The cleanest configurations rarely map a need to a single slot. The most common pattern is a behavior rule plus the facts it acts on: "Always cite the source document for factual claims" is a standing instruction, but the documents it cites live in the knowledge base. Neither works alone: the instruction has nothing to cite without the documents, and the documents get used inconsistently without the instruction. Skills pair the same way: a status-report Skill carries the procedure, while the brand guide it formats against sits in knowledge. So when you configure a Project, ask which slot a need belongs in, and whether it needs two slots wired together.

---

[← Previous](../01-module-introduction/s01-configuration-knowledge-management.md) · [Course index](../README.md) · [Next →](../03-connectors-and-uploaded-knowledge/s03-connectors-and-uploaded-knowledge.md)
