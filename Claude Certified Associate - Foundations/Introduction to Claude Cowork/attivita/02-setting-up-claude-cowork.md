# Attività — Setting up Claude Cowork

[Torna alla lezione](../01-meet-claude-cowork/02-setting-up-claude-cowork.md)

Trasposizione statica degli esercizi incorporati. Il testo inglese proviene dalle schermate del corso; titoli e note in italiano sono editoriali. I controlli di interfaccia ripetitivi sono omessi. Non vengono registrati punteggi.

Sono inclusi i pannelli esplorati e gli esempi principali. Le schede riportano gli stati esplorati. Per le domande di chiarimento della lezione 4 sono incluse tutte le opzioni e le spiegazioni della prima scelta; le spiegazioni delle altre risposte e del percorso «Skip» richiedono l’attività online.

## 1. Scegliere la cartella di lavoro

### Schermata iniziale

> Exercise: the learner clicks through nested folders in a simulated file tree to choose where Claude Cowork should work for a sample writing task, seeing how many files and what content comes into scope at each level. It teaches picking the smallest folder that still holds everything the task needs.  
> You’re about to ask Cowork to write the Q3 competitive memo. Pick the folder it should work in.  
> Add folder for Cowork  
> YOUR COMPUTER  
> ~ (Home)  
> 24,782  
> Desktop  
> 1,203  
> Downloads  
> 3,800  
> Documents  
> 8,910  
> Personal  
> 2,400  
> Work  
> 6,400  
> Clients  
> 4,100  
> Q3 Competitive Review  
> TARGET  
> Click a folder to see what comes into scope.  
> Pick the smallest folder that holds what the task needs. You can always add another folder later if you need to give Cowork access to something outside it.  

### Home: cartella troppo ampia

> IN SCOPE  
> files Cowork can read and write  
> SAMPLE OF WHAT’S NOW IN SCOPE  
> tax-return-2024.pdf  
> IMG_4012.HEIC  
> Personal/mortgage/  
> That’s your entire home folder. Cowork now has read and write access to all 24,000 files in it — including Personal/ and every other client. Anything it saves could land anywhere in there.  

### Desktop

> meeting-notes.txt  
> screenshot-jan-12.png  
> random-pdf.pdf  
> Your desktop catch-all. The competitive review materials don’t live here.  

### Downloads

> installer.dmg  
> invoice (3).pdf  
> Screenshot 2026-…  
> Wrong neighborhood — the competitive review materials aren’t in Downloads at all.  

### Documents

> Personal/  
> Work/  
> Archive/old-resumes/  
> The materials are somewhere under here — but so are your personal docs. Keep narrowing.  

### Personal

> mortgage/  
> medical/  
> family-photos/  
> Nothing here is work. And you probably don’t want Cowork with write access to it.  

### Work

> Clients/  
> Q3 Competitive Review/  
> 2025 planning/  
> Closer — the folder you want is right here. But selecting Work gives Cowork write access to every client folder too.  

### Clients

> Northwind  
> Acme  
> Northwind/  
> Acme/  
> Globex/  
> That’s client work — not where the competitive review lives. Back up one level.  

### Q3 Competitive Review

> Q3 Competitive Review✓  
> analyst-call-1.pdf  
> gartner-snapshot.pdf  
> Q2-memo.docx  
> Exactly what the task needs. Cowork reads the analyst PDFs and last quarter’s memo, writes the new one here, and can’t touch anything else.  

## 2. Connettori e contesto disponibile

### Schermata iniziale

> Exercise: the learner toggles connectors like Gmail, Calendar, Slack, and Drive on or off and watches a panel show what Claude Cowork can reach and draft, teaching that connector access is task-scoped and shapes what gets done automatically versus manually.  
> CONNECTORS  
> Try it  
> Toggle the connectors Cowork can reach for this task.  
> Each task only uses the connectors you’ve toggled on. Flip them and watch what changes — both the reach and the kind of work Cowork can actually do.  
> CUSTOMIZE  
> Connectors for this task  
> All on  
> All off  
> Gmail  
> Read mail, draft replies, find past threads  
> Google Calendar  
> See meetings, create or update events, pull context from invites  
> Slack  
> Search channels, summarize threads, send messages  
> Google Drive  
> Search documents, pull data, summarize folders  
> WHAT COWORK CAN REACH  
> 0Nothing connected yet.  
> Cowork can still reason, but can’t access any of your tools.  
> Flip a connector and Cowork can pull from that source for this task.  
> WORKED EXAMPLE  
> “Draft a Monday status update from this week’s Slack threads, the meetings on your calendar, open email threads, and the planning doc in Drive.”  
> With nothing connected, Cowork can still reason about what you upload or paste in — but it can’t see any of these sources.  
> REACH: NONE  

### Gmail attivo

> 1One tool connected.  
> Cowork can read your mail and draft replies. It won’t see your calendar, Slack, or files — those stay out of reach until you toggle them on.  
> “Draft a Monday status update from open email threads, this week’s Slack threads, the meetings on your calendar, the planning doc in Drive.”  
> Cowork will draft what it can reach and ask about the 3 sources it can’t see — you’ll fill those in.  
> REACH: FOCUSED  

### Gmail e Calendar attivi

> 22 tools connected.  
> Cowork sees what’s in your inbox and what’s on your calendar. Good for "draft a follow-up to yesterday’s meeting" or "what’s on for tomorrow."  
> “Draft a Monday status update from the meetings on your calendar and open email threads, this week’s Slack threads, the planning doc in Drive.”  
> Cowork will draft what it can reach and ask about the 2 sources it can’t see — you’ll fill those in.  

### Aggiunta di Slack

> 33 tools connected.  
> Cowork sees the conversations and what was scheduled. Good for "summarize the week" — but it can’t open documents.  
> “Draft a Monday status update from this week’s Slack threads, the meetings on your calendar, and open email threads, the planning doc in Drive.”  
> Cowork will draft what it can reach and ask about the 1 source it can’t see — you’ll fill those in.  
> REACH: BROAD  

### Aggiunta di Drive

> 4Every tool connected.  
> Full reach. Cowork can pull context from every connected tool — powerful, but assess how much you trust a connector before turning it on.  
> Cowork has everything it needs. It can pull all four sources without you uploading or pasting anything.  

## 3. Modalità di autorizzazione

### Schermata iniziale

> Diagram: Shows Claude Cowork's two permission modes, "Ask before acting" and "Act without asking," plus the always-on deletion safeguard and added controls over connectors and web access.  
> PERMISSIONS  
> The mode selector  
> Cowork uses a mode selector for approvals.  
> Pick how Claude should handle approvals each task. A few guardrails apply regardless of the mode you choose.  
> Ask before acting  
> Claude pauses so you can approve each action.  
> BEST FOR  
> New tools, unfamiliar files, or anything you want to watch closely.  
> Act without asking  
> Claude works without pausing for approval. Faster, but riskier.  
> BEST FOR  
> When you’re actively supervising and working with trusted files and sites.  
> IN BOTH MODES  
> Cowork always asks before permanently deleting files. No exceptions.  
> YOU ALSO CONTROL  
> Connectors and MCPs — which ones Claude can reach, and how often each one asks for permission.  
> Web access — your org’s admin can turn web search off, and you can limit which sites Claude in Chrome can visit.  
> Assess how much you trust a connector or website before extending access beyond Claude’s default settings.
