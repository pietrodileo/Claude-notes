# Attività — Plugins: Encode your team's expertise

[Torna alla lezione](../02-make-claude-cowork-yours/08-plugins-encode-your-team-s-expertise.md)

Trasposizione statica degli esercizi incorporati. Il testo inglese proviene dalle schermate del corso; titoli e note in italiano sono editoriali. I controlli di interfaccia ripetitivi sono omessi. Non vengono registrati punteggi.

Sono inclusi i pannelli esplorati e gli esempi principali. Le schede riportano gli stati esplorati. Per le domande di chiarimento della lezione 4 sono incluse tutte le opzioni e le spiegazioni della prima scelta; le spiegazioni delle altre risposte e del percorso «Skip» richiedono l’attività online.

## 1. Due plugin: Legal ed Experiment Readout

### Schermata iniziale

> Explorer: a mock plugin detail page lets the learner switch between two sample plugins, one a function's toolkit and one an end-to-end pipeline, clicking metadata, toggle, description, skills, and connectors to reveal explanations of each part.  
> TWO PLUGINS, TWO SHAPES  
> Legal  
> function’s toolkit  
> Experiment Readout  
> end-to-end pipeline  
> Legal  
> Customize  
> Source ›  
> Marketplace (Anthropic & Partners)  
> Version ›  
> 1.2.0  
> Author ›  
> Anthropic  
> Last updated ›  
> 9 hours ago  
> Description ›  
> The contract and review work a legal team does most.  
> Skills  
> Click any skill to see what it does.  
> Redline an NDA against the house playbook.  
> /nda-review  
> Pull key terms, dates, and obligations from any contract.  
> /contract-summary  
> Find pre-approved fallback language for a given clause.  
> /clause-library  
> Flag jurisdiction-specific issues in a draft.  
> /regulatory-check  
> Pull public filings and prior deal history.  
> /counterparty-research  
> Connectors ›  
> Box  
> Egnyte  
> Slack  
> M365  
> Atlassian  
> Stay in the loop. A plugin enables Claude to run your workflows, but the output is still yours to review.  

### Legal — Customize

> Customize — lets you tailor this plugin to your work — either by entering the context yourself, or by letting Claude search your connectors to find what it needs to customize the plugin for you.  

### Legal — Attivazione

> Enabled toggle — turns the whole plugin on or off for you. When it’s on, every skill below is available; when it’s off, none of them are. (If your admin set it to Required, this toggle is locked on.)  

### Legal — Provenienza

> Marketplace (Anthropic & Partners) — built and maintained by Anthropic. Updates ship to you automatically when a new version is published.  

### Legal — Versione

> Version — bumped each time the plugin is updated. A jump from 1.0 to 1.2 means it’s been revised since you last looked.  

### Legal — Autore

> Author — who built and maintains it. For Marketplace plugins this is Anthropic or a partner; for uploaded ones it’s usually a teammate or your enablement team.  

### Legal — Ultimo aggiornamento

> Last updated — how recently it was touched. Hours or days = actively maintained. Months = check whether it still matches how your team works.  

### Legal — Descrizione

> Description — the plugin author’s one-line summary of what it’s for. Use it to decide whether to install before reading every skill.  

### Legal — NDA review

> Compares incoming language to the house position; flags deltas; produces a redline + a short rationale per change.  

### Legal — Contract summary

> One-page summary: parties, term, fees, termination triggers, indemnity, key dates calendar.  

### Legal — Clause library

> Searches the team’s clause bank by topic; returns the approved alternatives in priority order.  

### Legal — Regulatory check

> Checks the draft against the jurisdiction’s known requirements; flags missing notices or non-compliant clauses.  

### Legal — Counterparty research

> Public filings, prior contracts on file, recent press. One-page brief on who you’re negotiating with.  

### Legal — Connettori

> Connectors — the apps this plugin reaches into. Box and Egnyte for the contracts on file; Slack and M365 for where the requests come in; Atlassian for tracking what’s open. The skills above use these so you don’t paste data in by hand.  

### Experiment Readout — panoramica

> Uploaded from file  
> 1.0.0  
> 3 days ago  
> Run an A/B test from raw results to shipped readout.  
> Pull experiment exposures and metrics from the warehouse.  
> /pull-results  
> Break results down by the cuts that matter (platform, plan, geo).  
> /segment-cuts  
> Validate traffic balance, sample ratio, and metric definitions.  
> /sanity-check  
> Build the lift charts and confidence-interval plots.  
> /visualize  
> Draft the decision memo in the team’s readout format.  
> /write-readout  
> Draft the TL;DR for the experiments channel.  
> /ship-summary  
> BigQuery  
> Hex  

### Experiment Readout — Provenienza

> Uploaded from file — built by someone in your organization and added to your private marketplace. Updates flow when the owner re-uploads or syncs from GitHub.  

### Experiment Readout — Pull results

> Joins exposures to event tables, dedupes by user, returns one row per user per metric for the experiment window.  

### Experiment Readout — Segment cuts

> Computes lift per segment, flags any segment where the effect reverses sign or loses significance.  

### Experiment Readout — Sanity check

> Runs a chi-square SRM test, checks pre-period parity, confirms metric definitions match the spec.  

### Experiment Readout — Visualize

> Generates the team’s standard chart pack: lift over time, CI bars, segment heatmap.  

### Experiment Readout — Write readout

> Headline metric → segment cuts → risks → recommendation. Same shape every readout.  

### Experiment Readout — Ship summary

> Drafts a Slack-ready two-line summary with a link to the full readout — you post it.  

### Experiment Readout — Connettori

> Connectors — the apps this plugin reaches into. BigQuery for the experiment data; Hex for the visualizations; Slack for where the readout gets shared. The skills above use these so you don’t export and re-import.
