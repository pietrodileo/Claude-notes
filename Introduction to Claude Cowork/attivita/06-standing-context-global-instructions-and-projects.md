# Attività — Standing context: Global instructions and projects

[Torna alla lezione](../02-make-claude-cowork-yours/06-standing-context-global-instructions-and-projects.md)

Trasposizione statica degli esercizi incorporati. Il testo inglese proviene dalle schermate del corso; titoli e note in italiano sono editoriali. I controlli di interfaccia ripetitivi sono omessi. Non vengono registrati punteggi.

Sono inclusi i pannelli esplorati e gli esempi principali. Le schede riportano gli stati esplorati. Per le domande di chiarimento della lezione 4 sono incluse tutte le opzioni e le spiegazioni della prima scelta; le spiegazioni delle altre risposte e del percorso «Skip» richiedono l’attività online.

## 1. Istruzioni globali per tre ruoli

### Schermata iniziale

> Explorer: switches between three role-based examples of a global-instructions brief, showing how each sample text and the default behaviors it produces teach what details belong in standing Claude instructions.  
> GLOBAL INSTRUCTIONS  
> Product Manager  
> Finance  
> Legal  
> Instructions for Claude  
> Claude will keep these in mind across chats and Cowork within Anthropic’s guidelines. Learn more  
> WHAT THIS GETS YOU  
> Defaults to PRD and brief formats without you specifying.  
> Leads with the user problem before the solution.  
> Cites the source doc for any metric.  

**Testo del campo di esempio:**

```text
I lead product for a 200-person B2B SaaS company in late-stage growth.
My team ships PRDs, launch briefs, and quarterly roadmaps.
Default to crisp, decision-oriented writing — lead with the user problem before the solution.
When citing a metric, name the source doc.
Always flag assumptions I should pressure-test before sharing.
```

### Product Manager

```text
I lead product for a 200-person B2B SaaS company in late-stage growth.
My team ships PRDs, launch briefs, and quarterly roadmaps.
Default to crisp, decision-oriented writing — lead with the user problem before the solution.
When citing a metric, name the source doc.
Always flag assumptions I should pressure-test before sharing.
```

### Finance

> Defaults to the board-memo template.  
> Flags any variance >5% without being asked.  
> Shows working for every number.  

```text
I run FP&A at a 1,000-person company. We report monthly to the exec team and quarterly to the board.
Variance materiality threshold is 5% — flag anything above without being asked.
All board memos use the in-house template (Variance / Forecast / Risks / Asks, in that order).
Always show the calculation, not just the result.
Never round currency below thousands without flagging it.
```

### Legal

> Applies the house redline style.  
> Surfaces indemnity and limitation clauses first.  
> Always ends “draft — needs your review before sending.”  

```text
I’m in-house counsel at a B2B SaaS company. I review SaaS, vendor, and NDA contracts.
Apply the house redline playbook: surface indemnity, limitation-of-liability, and termination clauses first.
Use our standard redline conventions (insertions underlined, deletions struck through, comments in margin).
Never produce final language for external use — every output ends “draft — needs your review before sending.”
```

## 2. Tre progetti di esempio

### Schermata iniziale

> Explorer: toggle between three example Cowork project setups—a customer account, a recurring deliverable, and a launch—to see how instructions, scheduled tasks, context, and memory shift for each kind of work.  
> THREE WORKSTREAMS, THREE PROJECT SETUPS  
> A customer account  
> A recurring deliverable  
> A launch  
> Northwind — account  
> Instructions  
> Formal tone. Address the EB by name (Sarah Chen, VP Ops). Always end with “draft for review.”  
> Scheduled  
> Mon 8am  
> Pull weekend Northwind activity from CRM and draft a 3-line account update  
> Renewal −30 days  
> Draft the renewal-prep brief  
> Context  
> On your computer  
> Clients/Northwind/  
> QBR-prep/  
> Memory  
> Memory  
> eb-prefs-sarah-chen.md  
> renewal-march-15.md  
> qbr-price-sensitivity.md  
> Links  
> Salesforce / Northwind account  
> Notion / Northwind customer profile  
> A project for one customer account — one folder, one EB, one set of guardrails. Cowork stops asking “who’s this for?” every time.  

### A recurring deliverable

> Monthly board memo  
> Match prior memos: Variance → Forecast → Risks → Asks. Flag any variance >5%. Always show the calculation.  
> 1st of month, 7am  
> Pull the close data and draft the variance section  
> Fri before board  
> Self-review the memo against last quarter’s  
> Board-memos/  
> Monthly-close-data/  
> ceo-asks-churn-arr-first.md  
> dont-say-at-risk-for-contracted.md  
> Looker / Variance dashboard  
> NetSuite / Monthly close  
> A project for a recurring deliverable — the format and standards live in the project so each month’s memo isn’t a fresh negotiation.  

### A launch

> Pricing tier launch — Q3  
> Audience is the exec team. Lead with the launch decision and date. Defer detail to the appendix.  
> Daily 5pm  
> Summarize today’s launch-tracker changes in 5 lines  
> T−7 days  
> Draft the go / no-go checklist from open Linear items  
> Analyst-call-transcripts/  
> Pricing-research/  
> Launch-plan/  
> audience-execs-not-eng.md  
> launch-date-locked-jun-12.md  
> Linear / Launch tracker  
> Notion / Launch roadmap  
> A project for one launch — lives as long as the launch does. Holds the launch plan, the tracker, and context about the audience.
