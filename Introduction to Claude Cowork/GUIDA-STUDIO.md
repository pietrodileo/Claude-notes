# Introduction to Claude Cowork — guida di studio

[Indice del corso](README.md) · [Trascrizioni e schede dei video](video/README.md)

Sintesi editoriale in italiano del corso estratto il **18 novembre 2026**. Integra lezioni, esempi degli esercizi e contenuti verificati nei video. I collegamenti rimandano al testo originale inglese e alle fonti dei singoli esempi.

## 1. Capire e delegare il lavoro

### Chat, Cowork e Code: scegliere in base al lavoro

**Chat** serve alla conversazione: esplorare un problema, fare brainstorming, ottenere una bozza o un’interpretazione. **Cowork** permette di delegare un risultato: Claude raccoglie il contesto, pianifica più passaggi, usa file e strumenti e produce una consegna. **Claude Code** opera dentro un progetto software, con codice sorgente, terminale, test e Git.

Un connettore, da solo, non rende un compito adatto a Cowork. Nell’esercizio, chiedere quali temi emergono da Slack resta un caso per Chat: l’obiettivo è una risposta da discutere. Leggere cinque PDF di fornitori e salvarne il confronto in un foglio è invece un caso per Cowork. Correggere i componenti React di un dashboard è lavoro per Code. [Lezione 1](01-meet-claude-cowork/01-what-is-claude-cowork.md) · [Sei scenari spiegati](attivita/01-what-is-claude-cowork.md)

Il video introduttivo rende concreto il passaggio: parte dalle riunioni della settimana, chiarisce il dettaglio desiderato, aggiunge le urgenze nel calendario e termina con un riepilogo, una lista di azioni e una presentazione per lo stand-up. Il task può essere ampliato mentre procede. [Demo con timestamp](video/introducing-cowork-claude-code-for-the-rest-of-your-work.md)

### Cartella, connettori e permessi definiscono il perimetro

La **cartella di lavoro** dà accesso in lettura e scrittura ai file che contiene. Scegli una cartella pertinente al progetto, con fonti e template utili. Nell’esercizio il confronto è fra l’intera home, con 24.782 file, e `Q3 Competitive Review`, con 12 file mirati. I nomi dei PDF e degli altri file nel simulatore sono esempi: non sono allegati da scaricare.

I **connettori** portano il contesto da posta, calendario, chat, cloud storage e sistemi aziendali. Si configurano e si selezionano per il task. Le capacità dipendono dal singolo connettore: poter cercare o leggere non implica poter creare o modificare. Il corso distingue, per esempio, i connettori cloud normalmente orientati a ricerca e lettura dal lavoro diretto sui file locali.

| Modalità descritta dal corso | Comportamento | Uso indicato |
| --- | --- | --- |
| Ask before acting | Chiede conferma per azioni verso l’esterno, come inviare, pubblicare o condividere | Strumenti nuovi, contesti da controllare, azioni con conseguenze |
| Act without asking | Prosegue senza quelle pause | Attività e strumenti fidati, con supervisione attiva |
| Eliminazione permanente | La conferma resta prevista in entrambe le modalità | Salvaguardia distinta dalla scelta della modalità |

Queste sono le regole descritte dalla versione del corso, non una verifica del comportamento di una particolare installazione. [Lezione 2](01-meet-claude-cowork/02-setting-up-claude-cowork.md) · [Esempi di cartelle, connettori e permessi](attivita/02-setting-up-claude-cowork.md)

### Riconoscere i task adatti e capire dove vengono eseguiti

I tre segnali principali sono **più passaggi**, **file reali come input e output**, **più strumenti coinvolti**. Alcuni esempi del corso: trasformare feedback in temi con citazioni, costruire un report da fogli e documenti, preparare follow-up usando calendario e note, riassumere le conversazioni su un lancio.

Per un lavoro ricorrente, il corso propone di provarlo una volta, controllare il risultato e usare `/schedule` per impostarne la cadenza. Si può anche partire direttamente da `/schedule`, descrivendo compito e frequenza, quindi rivedere il prompt proposto.

| Contesto necessario | Dove parte o gira il task | Vincolo descritto nelle lezioni |
| --- | --- | --- |
| Solo fonti raggiungibili tramite connettori | Può essere remoto, anche avviato da web o telefono | Non richiede il computer acceso |
| File o app sul proprio computer | Esecuzione locale, avviata dall’app desktop | Computer disponibile e app aperta; un’esecuzione pianificata può essere recuperata in ritardo |
| Accesso da un altro dispositivo | Si può seguire la sessione remota e recuperarne il risultato | Il task resta dove è stato avviato; per cambiare ambiente se ne avvia uno nuovo |

**Differenza di versione da ricordare:** la breve demo di pianificazione mostra ancora l’avviso “computer awake”. Il testo della lezione spiega espressamente che è una registrazione precedente e distingue l’esecuzione remota da quella locale. La demo mostra anche il caso di un release log giornaliero ricavato dai canali Slack. [Lezione 3](01-meet-claude-cowork/03-what-claude-cowork-can-do-for-you.md) · [Demo dei task pianificati](video/scheduled-tasks-in-cowork-set-it-once-claude-handles-the-rest.md)

### Una buona delega: consegna, input e contesto specifico

Il prompt deve precisare tre cose:

1. **Deliverable:** che cosa deve essere prodotto, in quale formato e con quale lunghezza.
2. **Inputs:** cartelle, documenti, canali, applicazioni e intervalli temporali da usare.
3. **Nuance:** pubblico, decisione da supportare, eccezioni, ipotesi e dettagli che Claude non può dedurre.

Le domande iniziali chiudono lacune diverse: **formato**, **perimetro**, **pubblico**, **rigore**. L’esercizio chiede quale memo usare come riferimento, quanto dettaglio regionale includere, come verrà letto il documento e come trattare ciò che le fonti non permettono di verificare. [Quattro domande con opzioni e spiegazioni](attivita/04-hand-claude-cowork-your-first-task.md)

Durante il lavoro puoi correggere fonti, tono, formato e piano. Nel simulatore si sostituisce il template del board memo con una pagina per il leadership offsite, conservando l’analisi già svolta. Alla fine si controlla il file: obiettivo raggiunto, fatti rintracciabili nelle fonti, nomi e numeri verificabili.

Il tutorial video usa una cartella Downloads: Claude propone una struttura e segnala possibili duplicati; l’utente riconosce due versioni da conservare e le sposta nel perimetro di revisione. Il punto didattico è che delegare l’esecuzione conserva la responsabilità del giudizio. Le indicazioni del video su sessioni locali e app aperta appartengono alla versione registrata. [Lezione 4](01-meet-claude-cowork/04-hand-claude-cowork-your-first-task.md) · [Trascrizione completa del tutorial](video/hand-claude-cowork-your-first-task.md)

## 2. Rendere Cowork adatto al proprio lavoro

### Quattro livelli che si completano

| Livello | Che cosa conserva o rende disponibile | Esempio |
| --- | --- | --- |
| Global instructions | Ruolo, preferenze e regole trasversali | Formati preferiti, acronimi, soglie da segnalare |
| Projects | Contesto di uno specifico filone di lavoro | Account cliente, report mensile, lancio |
| Skills | Procedura riutilizzabile per un tipo di compito | Recap di riunione, board memo, analisi degli scostamenti |
| Plugins | Insieme installabile di competenze e dipendenze attorno a un lavoro | Toolkit Legal oppure pipeline di analisi di un esperimento |

Non occorre configurarli tutti subito: il corso suggerisce di partire dalle istruzioni ricorrenti, riconoscere i progetti e trasformare in skill i processi che si continua a spiegare. I plugin diventano utili quando c’è un insieme di procedure da riutilizzare o condividere. [Lezione 5](02-make-claude-cowork-yours/05-get-better-results-faster.md)

### Istruzioni globali e progetti

Le istruzioni globali sono un breve onboarding scritto deliberatamente: chi sei, che cosa produci, quali abbreviazioni usi e come vuoi ricevere il risultato. Gli esempi del corso mostrano differenze concrete: il Product Manager chiede di partire dal problema dell’utente; Finance imposta soglie di materialità e calcoli visibili; Legal specifica convenzioni di redline e revisione prima dell’uso esterno.

Il progetto raccoglie **istruzioni**, **task pianificati**, **contesto** e **memoria che si costruisce dalle conversazioni nel progetto**. I tre casi esplorati sono un account Northwind, un board memo mensile e un lancio di un nuovo livello di prezzo. Si può partire da zero, da una cartella esistente o da un progetto Claude già costruito. Il contesto che vuoi ritrovare con affidabilità va organizzato deliberatamente. [Lezione 6](02-make-claude-cowork-yours/06-standing-context-global-instructions-and-projects.md) · [Testi completi degli esempi](attivita/06-standing-context-global-instructions-and-projects.md)

### Skill: una procedura e le risorse necessarie

Una skill è una cartella riutilizzabile. Claude può caricarla quando riconosce un task pertinente; l’utente può anche richiederla esplicitamente. Il contenuto segue il processo:

- **SKILL.md:** che cosa fa la skill, quando usarla e come eseguire il lavoro.
- **Assets:** materiali come template, font e risorse del brand.
- **References:** esempi riusciti, linee guida, documenti e librerie di riferimento.
- **Scripts:** calcoli o trasformazioni da eseguire in modo ripetibile.

`meeting-recap` usa solo istruzioni: decisioni, azioni con responsabile e data, domande aperte, meno di 150 parole. `board-memo` aggiunge un template e memo precedenti. `variance-analysis` combina istruzioni e script: nell’esempio uno scostamento è materiale se supera **sia il 5% sia 50.000 dollari**. Il frammento di script è illustrativo, non un programma completo pronto all’uso.

La demo video crea una skill di image editing: restringe il primo perimetro a rotazioni e ritaglio centrale, elimina risorse inutili, valida e impacchetta, quindi prova la skill su una foto. La validazione della struttura e la verifica del risultato sul lavoro reale sono passaggi distinti. [Lezione 7](02-make-claude-cowork-yours/07-skills-teach-claude-cowork-your-way.md) · [Esempi delle tre skill](attivita/07-skills-teach-claude-cowork-your-way.md) · [Demo visiva](video/creating-custom-skills-with-claude.md)

### Plugin: toolkit oppure processo completo

Un plugin riunisce skill, connettori ed eventuali subagenti necessari a un lavoro. Un **subagente** è un collaboratore specializzato che affronta una parte del compito in un proprio contesto, secondo la descrizione del corso.

I plugin possono avere due forme: un toolkit di lavori indipendenti, come revisione NDA e sintesi contrattuale, oppure una pipeline, come raccolta dei risultati di un esperimento, segmentazione, controlli, grafici, readout e bozza di riepilogo. Gli esempi interattivi sono **Legal** ed **Experiment Readout**.

Il corso propone di cercare prima nella Directory, installare un plugin adatto, provarlo e personalizzarlo con template e lavori reali. `/setup-claude` è l’intervista guidata mostrata per trovare un plugin pertinente al proprio ruolo. Nella demo, un problema di vendite porta a un foglio analitico, una presentazione e un playbook negoziale, poi ad altre attività del team. [Lezione 8](02-make-claude-cowork-yours/08-plugins-encode-your-team-s-expertise.md) · [Due plugin esplorati](attivita/08-plugins-encode-your-team-s-expertise.md) · [Demo del team](video/cowork-and-plugins-helping-enterprises-move-faster.md)

## 3. Lavorare nel browser e nei documenti

### Chrome collega le pagine web al task

Claude in Chrome permette di leggere e usare pagine web, anche quando lo strumento non offre un connettore. Nell’esempio della lezione un dashboard fornisce gli account gialli o rossi; Drive e Slack aggiungono il contesto; Cowork costruisce il riepilogo finale. L’utente deve essere autenticato nelle applicazioni e delimitare i siti e le azioni consentite.

Il video usa un caso domestico: preventivi, email, ricevute e documento di pianificazione alimentano il budget di ristrutturazione. Claude aggiorna il foglio e prepara una bozza di email; l’utente mantiene il controllo prima dell’invio. [Lezione 9](03-use-claude-wherever-you-work/09-claude-in-chrome.md) · [Trascrizione completa](video/claude-in-chrome-brings-ai-where-you-re-already-working.md)

### Microsoft 365 porta Claude dentro il file aperto

| App | Lavoro descritto nel corso |
| --- | --- |
| Excel | Formule, analisi, errori, scenari, modelli e riferimenti alle celle |
| PowerPoint | Slide coerenti con il template e grafici nativi modificabili |
| Word | Scrittura e revisione in posizione, commenti e revisioni tracciate |
| Outlook | Triage e bozze di risposte o inviti con il contesto del lavoro |

Il vantaggio trasversale è mantenere il contesto: **brief in Outlook → proposta in Word → modello in Excel → deck in PowerPoint → bozza di invito in Outlook**. Cowork è adatto a raccogliere molte fonti e produrre la prima consegna; gli add-in servono a lavorare direttamente nei documenti aperti e portarne il contesto nelle altre app. Disponibilità e gestione degli add-in dipendono dal piano e dalle impostazioni IT indicate nelle risorse collegate dal corso. [Lezione 10](03-use-claude-wherever-you-work/10-claude-for-microsoft-365.md) · [Demo con timestamp](video/collaborate-with-claude-across-microsoft365-apps.md)

## 4. Sicurezza, qualità e condivisione

### Delimitare il lavoro prima di concedere autonomia

Il corso insiste su cartelle dedicate, copie dei dati per il primo tentativo, backup fuori dal perimetro del task e verbi precisi. “Archivia” può essere ambiguo: specifica che cosa spostare, dove, quali date considerare e che cosa conservare. Per i primi task pianificati, una bozza da rivedere rende più facile controllare gli effetti del flusso.

L’esercizio trasforma una pulizia generica dei file dei clienti, con messaggi pubblicati in Slack ogni venerdì, in un task delimitato: copia di lavoro Northwind, data di taglio esplicita, spostamento in `Archive/`, nessuna eliminazione e una bozza locale `tidy-note.md` da rivedere. Il piano, l’espansione del perimetro e le conferme restano punti di controllo.

La lezione segnala anche i limiti per processi regolamentati e dati personali altamente sensibili: descrive un accesso ai transcript via Compliance API per organizzazioni Enterprise, distinto dalla copertura di audit log ed esportazioni. Sono indicazioni della fonte alla data di estrazione, da leggere nel contesto dei processi autorizzati dalla propria organizzazione. [Lezione 11](04-sharing-and-safety/11-best-practices-for-working-safely.md) · [Rischi e riscrittura dell’esempio](attivita/11-best-practices-for-working-safely.md)

### Valutare la skill rispetto a una baseline

Un **eval** è una prova con una richiesta realistica. Skill-creator propone almeno due prompt e produce, per ciascuno, un output **con skill** e uno **senza skill**. Il secondo è la baseline: permette di valutare il contributo della procedura, oltre alla qualità assoluta dell’output.

Il ciclo è: leggere i due risultati, scegliere quello che si userebbe, dare feedback specifico, modificare una cosa importante e riprovare. Gli esercizi includono un caso regolare, note disordinate e un executive che legge solo le prime tre righe. Non basta rispettare una struttura: inventare un responsabile o nascondere il punto principale può rendere la consegna inadeguata. Il criterio proposto dal corso è migliorare in modo significativo rispetto alla baseline nei casi importanti e dichiarare i casi ancora non gestiti. [Lezione 12](04-sharing-and-safety/12-validating-skills-for-plugins.md) · [Tre confronti completi](attivita/12-validating-skills-for-plugins.md)

### Distribuire e mantenere il plugin

Nelle organizzazioni, il percorso consigliato è il marketplace privato gestito da un responsabile. Chi costruisce il plugin consegna il pacchetto, il pubblico previsto e il risultato dei controlli al proprietario del marketplace.

| Installazione | Significato nel corso |
| --- | --- |
| Available | Compare nella Directory; l’utente sceglie se installarlo |
| Installed by default | È installato; l’utente può disattivarlo |
| Required | Resta attivo secondo la configurazione dell’organizzazione |
| Hidden | È nel marketplace ma non nella Directory; il simulatore lo indica per staging o distribuzioni limitate |

Se non si conosce il marketplace, il primo passo è identificarne il responsabile. L’esercizio mostra anche la distribuzione manuale e il percorso amministrativo con upload o sincronizzazione GitHub. Per mantenerlo utile: un proprietario nominato, eval dopo le modifiche e prima della pubblicazione, nomi specifici e una revisione periodica di uso e obsolescenza. [Lezione 13](04-sharing-and-safety/13-share-what-you-build-with-your-team.md) · [Percorsi di distribuzione](attivita/13-share-what-you-build-with-your-team.md)

### Prossimi passi del corso

La conclusione propone di scegliere un’azione concreta nella settimana: scrivere le istruzioni globali o creare un progetto, pianificare un task o avviarlo dal telefono, provare un plugin, usare Chrome o M365 su un lavoro reale, oppure condividere un flusso riuscito con il team. Rimanda poi ad AI Fluency, AI Capabilities and Limitations, Claude 101 e alla libreria dei casi d’uso. [Lezione 14](04-sharing-and-safety/14-wrap-up-and-next-steps.md)

Il quiz finale resta sul sito. Questa documentazione serve allo studio e non attesta il completamento della valutazione.
