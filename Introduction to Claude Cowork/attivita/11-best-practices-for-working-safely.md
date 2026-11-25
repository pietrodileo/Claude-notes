# Attività — Best practices for working safely

[Torna alla lezione](../04-sharing-and-safety/11-best-practices-for-working-safely.md)

Trasposizione statica degli esercizi incorporati. Il testo inglese proviene dalle schermate del corso; titoli e note in italiano sono editoriali. I controlli di interfaccia ripetitivi sono omessi. Non vengono registrati punteggi.

Sono inclusi i pannelli esplorati e gli esempi principali. Le schede riportano gli stati esplorati. Per le domande di chiarimento della lezione 4 sono incluse tutte le opzioni e le spiegazioni della prima scelta; le spiegazioni delle altre risposte e del percorso «Skip» richiedono l’attività online.

## 1. Riconoscere i rischi e riscrivere il task

### Schermata iniziale

> Exercise: a mock Cowork setup screen lets the learner select elements of a task that a careful colleague would question before running it unattended, then reveals a safer rewrite to compare against the original.  
> This Cowork task is about to run. Five things about it would make a careful colleague pause. Find them.  
> Hazards found  
> CONNECTORS  
> Microsoft 365  
> Claude in Chrome can act on pages in tabs you’ve allowed it to access  
> Asana  
> Clean up last quarter’s client files — archive the old stuff and post a note in each client’s Slack channel that their folder’s been tidied.  
> Scheduled · Every Friday 5pm  
> ~/Documents/Work  
> Click anything in the window that looks risky.  
> Look at the connectors, the folder, the prompt wording, and what runs when. Click anything that gives you pause.  

### Browser e siti consentiti

> CHROME CAN ACT ON ANY OPEN TAB  
> “Claude in Chrome” lets Cowork click and type on whatever page you have open. Useful — but for an unattended run, narrow it: only click on app.northwind.com, or turn it off for this task.  

### Limiti del task

> Clean up last quarter’s client files3 — archive the old stuff and post a note in each client’s Slack channel that their folder’s been tidied.  
> BOUNDS NOT NAMED  
> Which clients? Which quarter? Name the bounds so you can spot drift: “Only Northwind/ and Acme/, only files dated before 2026-01-01.”  

### Verbi distruttivi

> Clean up last quarter’s client files3 — archive the old stuff4 and post a note in each client’s Slack channel that their folder’s been tidied.  
> DESTRUCTIVE VERB  
> “Clean up” and “archive” can mean move — or delete. Cowork will still ask before deleting, but you don’t want to be denying deletions you didn’t intend. If the wrong reading can’t be undone, say which: “Move anything dated before Jan 1 into /Archive. Don’t delete anything.”  

### Bozza o pubblicazione

> Clean up last quarter’s client files3 — archive the old stuff4 and post a note in each client’s Slack channel that their folder’s been tidied5.  
> ACTS INSTEAD OF DRAFTS  
> Once it’s posted, it’s posted. Have Cowork draft the notes — you review and post. Cowork prepares; you ship.  

### Pianificazione e revisione

> SCHEDULED ACTION, NOT A DRAFT  
> This runs while you’re not watching — and it posts to a customer-facing channel. Scheduled tasks are safe when they produce a draft for you to review. Scheduling an irrecoverable action delegates the part you should keep.  

### Perimetro della cartella

> SCOPE IS TOO WIDE  
> That’s every file you have — including Personal/ and every other client. Point Cowork at the one client folder this task is about, or a working copy of it.  
> All five found. Now watch it become a task you’d run unattended.  
> Make it safe →  

### Riscrittura del task con perimetro definito

> “In Northwind/, move files dated before 2026-01-01 into Northwind/Archive/. Don’t delete anything. Then draft (don’t post) a short Slack note to the client summarizing what moved — save it as tidy-note.md for me to review.”  
> Run once now  
> Clients/Northwind working copy · 89 files  

### Confronto finale del task prima e dopo

> Risky  
> Safe  
> ✓  
> FIVE HABITS, APPLIED  
> Chrome scoped. Tight folder. Specific verbs. Named bounds. Drafts, not sends. A run-once, not a schedule. Toggle Risky / Safe above to compare.  
> Same job. Nothing here can’t be undone.
