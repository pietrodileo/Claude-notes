# Attività — Validating skills for plugins

[Torna alla lezione](../04-sharing-and-safety/12-validating-skills-for-plugins.md)

Trasposizione statica degli esercizi incorporati. Il testo inglese proviene dalle schermate del corso; titoli e note in italiano sono editoriali. I controlli di interfaccia ripetitivi sono omessi. Non vengono registrati punteggi.

Sono inclusi i pannelli esplorati e gli esempi principali. Le schede riportano gli stati esplorati. Per le domande di chiarimento della lezione 4 sono incluse tutte le opzioni e le spiegazioni della prima scelta; le spiegazioni delle altre risposte e del percorso «Skip» richiedono l’attività online.

## 1. Tre confronti con e senza skill

### Schermata iniziale

> Exercise: For three mock meeting-recap prompts, the learner compares a with-skill and without-skill output against house-rule checks, picks which they'd send, and writes feedback for Claude to revise.  
> READ AN EVAL  
> An eval is just two outputs side by side, with a few rules of what “good” looks like. Your job is to pick which one you’d actually send — and tell Claude what to change.  
> TYPICAL CASE  
> Recap a regular team sync  
> PROMPT  
> Write the recap for today’s product sync. Notes are in notes/2026-05-01-product-sync.md.  
> With skill  
> ✓  
> ✓  
> ✓  
> ✓  
> 4/4  
> Product sync — recap  
> DECISIONS  
> Ship the new onboarding flow to 10% of new sign-ups starting Monday.  
> Pause the in-app tour redesign until after launch.  
> ACTION ITEMS  
> Maya — finalize the rollout plan by Fri May 9.  
> Devon — instrument the new flow for activation rate by Wed May 7.  
> Priya — draft the announcement post by Mon May 12.  
> OPEN QUESTIONS  
> Do we need legal sign-off on the new copy before 10%?  
> HOUSE RULES  
> ✓  
> Pass:  
> Leads with decisions  
> ✓  
> Pass:  
> Every action item has an owner and a date  
> ✓  
> Pass:  
> Open questions called out  
> ✓  
> Pass:  
> Under 150 words  
> Without skill  
> ×  
> ×  
> ×  
> ✓  
> 1/4  
> Product sync recap  
> The team had a productive discussion about the new onboarding flow this morning. After reviewing the latest mockups, the group decided to move ahead with a 10% rollout starting next Monday. The in-app tour redesign came up but the consensus was to revisit it after launch.  
> Maya offered to finalize the rollout plan and Devon mentioned he’d look at the instrumentation. Priya is going to draft something for the announcement. There was also some back and forth about whether legal needs to weigh in on the new copy — the team didn’t reach a conclusion on that.  
> Overall a productive meeting with clear next steps.  
> HOUSE RULES  
> ×  
> Fail:  
> Leads with decisions  
> ×  
> Fail:  
> Every action item has an owner and a date  
> ×  
> Fail:  
> Open questions called out  
> ✓  
> Pass:  
> Under 150 words  
> Which one would you send?  
> ONE THING YOU’D TELL CLAUDE TO CHANGE  

### Caso 2

> Exercise: For three mock meeting-recap prompts, the learner compares a with-skill and without-skill output against house-rule checks, picks which they'd send, and writes feedback for Claude to revise.  
> READ AN EVAL  
> An eval is just two outputs side by side, with a few rules of what “good” looks like. Your job is to pick which one you’d actually send — and tell Claude what to change.  
> MESSY INPUT  
> Recap a stand-up from rough, partly pasted-in notes  
> PROMPT  
> Recap the marketing stand-up — notes are pretty rough, half of it is just pasted Slack messages.  
> With skill  
> ✓  
> ✓  
> ✓  
> ×  
> 3/4  
> Marketing stand-up — recap  
> DECISIONS  
> Move the webinar from May 14 to May 21 to avoid the customer-conference overlap.  
> ACTION ITEMS  
> Jordan — update the registration page and re-send invites by Mon May 5.  
> (owner unclear — confirm with Priya?) — rework the email cadence around the new date by Wed May 7.  
> OPEN QUESTIONS  
> Do we need to notify partners who promoted the original date?  
> Who’s on point for the rescheduled day-of logistics?  
> HOUSE RULES  
> ✓  
> Pass:  
> Leads with decisions  
> ✓  
> Pass:  
> Every action item has an owner and a date (or flagged)  
> ✓  
> Pass:  
> Open questions called out  
> ×  
> Fail:  
> Under 150 words (164)  
> Without skill  
> ✓  
> ×  
> ×  
> ✓  
> 2/4  
> Marketing stand-up  
> The team agreed to push the webinar from May 14 to May 21 because the customer conference is the same week. Jordan will update the landing page and re-send invites.  
> Priya will rework the email cadence around the new date. The team also discussed how to handle the partners who already promoted the original date and the day-of logistics for the new date.  
> Good progress — everyone’s aligned on the move.  
> HOUSE RULES  
> ✓  
> Pass:  
> Leads with decisions  
> ×  
> Fail:  
> Every action item has an owner and a date (invented an owner)  
> ×  
> Fail:  
> Open questions called out (buried in prose)  
> ✓  
> Pass:  
> Under 150 words  
> Which one would you send?  
> ONE THING YOU’D TELL CLAUDE TO CHANGE  

### Caso 3

> Exercise: For three mock meeting-recap prompts, the learner compares a with-skill and without-skill output against house-rule checks, picks which they'd send, and writes feedback for Claude to revise.  
> READ AN EVAL  
> An eval is just two outputs side by side, with a few rules of what “good” looks like. Your job is to pick which one you’d actually send — and tell Claude what to change.  
> STYLE VS. SUBSTANCE  
> Recap for an exec who reads only the first three lines  
> PROMPT  
> Recap for the exec check-in — keep it brief, they only read the first three lines.  
> With skill  
> ✓  
> ✓  
> ✓  
> ×  
> 3/4  
> Exec check-in — recap  
> DECISIONS  
> Move the launch from May 28 to June 12 to absorb the QA delay.  
> Hold the customer-comms plan until the new date is locked.  
> ACTION ITEMS  
> Sam — circulate the revised launch plan by Mon May 5.  
> OPEN QUESTIONS  
> Does the new date affect the Q2 number we committed to?  
> HOUSE RULES  
> ✓  
> Pass:  
> Leads with decisions  
> ✓  
> Pass:  
> Every action item has an owner and a date  
> ✓  
> Pass:  
> Open questions called out  
> ×  
> Fail:  
> Headline in the first three lines (date pushed to line 5)  
> Without skill  
> ✓  
> ✓  
> ×  
> ✓  
> 3/4  
> Exec check-in  
> Launch moved to June 12 — QA needs another two weeks for the new auth flow, and shipping on May 28 would land us with a partial release.  
> Customer comms are on hold until the date is locked. Sam will circulate the revised plan by Monday May 5.  
> Open: does the new date affect the Q2 commit? — flagged for finance to confirm.  
> HOUSE RULES  
> ✓  
> Pass:  
> Leads with decisions  
> ✓  
> Pass:  
> Every action item has an owner and a date  
> ×  
> Fail:  
> Open questions called out (buried in prose)  
> ✓  
> Pass:  
> Headline in the first three lines  
> Which one would you send?  
> ONE THING YOU’D TELL CLAUDE TO CHANGE  
> That’s a full eval round. When it’s your skill, Claude takes your picks and feedback and revises it for you.  

> **Nota editoriale:** punteggi, conteggi di parole, nomi e date sono quelli mostrati dal simulatore. I punteggi vanno letti con gli output: un formato corretto non garantisce che proprietari, scadenze o fatti siano supportati dalle note originali.
