# 8. Claude Code: contesto, enforcement e automazione

[← Guida](README.md) · [Matrice delle decisioni →](DECISIONI.md)

## Quattro componenti, quattro lavori diversi

| Componente | Scopo | Esempio | Limite |
| --- | --- | --- | --- |
| `CLAUDE.md` | Convenzioni e istruzioni ricorrenti. | Dove mettere nuove API, comando di test. | Istruzioni al modello, non enforcement. |
| Skill | Procedura e risorse caricate quando pertinenti. | Verificare diff, test e report prima della PR. | Il modello deve selezionarla e seguirla. |
| Hook | Codice a un evento del ciclo. | Bloccare una chiamata o verificare una condizione di fine. | Efficacia legata a copertura, implementazione e configurazione. |
| Plugin | Distribuzione di componenti. | Bundle versionato di skill, hook e server MCP. | Può eseguire codice con i privilegi disponibili. |

Il primo errore da evitare è accumulare ogni nuova esigenza nel file di istruzioni. Una regola hard deve essere applicata da controlli appropriati; una procedura occasionale non deve appesantire ogni sessione.

## Istruzioni e progressive disclosure

Un `CLAUDE.md` utile è corto, specifico e verificabile. «Segui le best practice» non dice al modello come decidere; «metti ogni route in un file in `src/api/handlers`» può essere controllato. Specifica anche il comportamento sostitutivo quando vieti qualcosa.

Il corso distingue policy gestita, preferenze utente, istruzioni condivise del progetto e note locali. Le istruzioni si combinano; non assumere che una regola locale annulli una policy organizzativa.

Gli import `@path` aiutano a organizzare, ma il corso li espande nel contesto: non sono lazy loading. Le skill usano invece descrizioni per la selezione e risorse consultabili quando servono. Una skill può portare script eseguibili senza doverne includere tutto il contenuto nel prompt.

Una verification skill rende ripetibile la procedura: eseguire controlli, leggere diff, verificare che i test non siano stati indeboliti e riportare prove. Il trigger descrittivo aiuta la selezione, ma non è la stessa garanzia di un gate deterministico.

## Hook: prima e dopo non sono equivalenti

| Evento del corso | Uso | Punto da ricordare |
| --- | --- | --- |
| `PreToolUse` | Consentire, negare o richiedere revisione prima di una chiamata. | Può prevenire l'azione. |
| `PostToolUse` | Formattazione o controllo dopo un tool riuscito. | L'azione è già avvenuta. |
| `Stop` | Controllare se il turno può terminare. | Può richiedere altro lavoro se un gate fallisce. |
| `SessionStart` | Preparare l'ambiente o reinserire contesto. | Il corso usa il matcher `compact` per reiniezione dopo compaction. |

Nel formato illustrato, `PreToolUse` restituisce una decisione JSON come `allow`, `deny` o `ask`. Gli exit code hanno semantica specifica: il corso indica 2 per errori bloccanti sugli eventi che lo supportano e avverte che 1 non equivale a blocco. Non applicare una regola di exit code a ogni evento senza verificarne il contratto.

**Applicazione progettuale.** Un hook protegge soltanto le operazioni che intercetta. Per impedire modifiche a un branch protetto, affianca policy server-side e permessi effettivi: riconoscere una stringa in un comando shell non è una barriera universale. Un gate di test verifica la proprietà codificata dai test, non l'assenza di tutti i bug.

## Permessi: intent e correctness sono distinti

Nel corso sono presentate modalità manual, accept edits, plan, auto, don't ask e bypass permissions. Il principio da studiare è il confine:

- **Plan:** investigare e preparare un piano prima delle modifiche.
- **Accept edits:** velocizzare modifiche che verranno riviste.
- **Auto:** revisione delle azioni da parte di un classificatore secondo policy.
- **Don't ask:** eseguire ciò che è già consentito e negare ciò che richiederebbe un prompt; utile quando nessuno può rispondere.
- **Bypass:** saltare i controlli di permesso; non equivale a una sandbox.

Il classificatore valuta l'azione rispetto all'intento e al rischio; non verifica la correttezza del codice. Per questo permessi, isolamento e verifica sono livelli distinti. Nomi, disponibilità e allow/block list restano specifici della versione.

## Sessioni lunghe: preservare le decisioni

Prepara un piano per il lavoro ampio, poi usa feedback durante l'esecuzione. La compaction libera contesto ma può perdere dettagli: indica cosa conservare, come obiettivo, decisioni e verifiche ancora da fare. Non trattare una sintesi come copia esatta dell'intera cronologia.

Il rewind del corso può ripristinare conversazione, codice o entrambi rispetto ai checkpoint. **Applicazione progettuale:** non dedurne rollback di effetti esterni quali messaggi inviati, chiamate cloud o database modificati. Per quelli servono operazioni compensative o verifiche del sistema interessato.

Un goal deve descrivere un risultato osservabile. Nel corso l'evaluator legge il transcript: «tutti i test billing passano» richiede che gli esiti compaiano davvero, non una promessa. Un loop ripete un controllo su un intervallo; non è equivalente a una singola esecuzione fino al completamento.

Worktree separati evitano che sessioni parallele scrivano negli stessi file. L'integrazione richiede comunque merge, controllo dei conflitti e verifiche. La `.worktreeinclude` mostrata nel corso può copiare file ignorati; valuta quali configurazioni e segreti siano appropriati per ciascun ambiente.

## Automazione: scegli il runtime

| Soluzione del corso | Quando serve | Responsabilità principale |
| --- | --- | --- |
| Cloud scheduled task | Prompt ricorrente o evento su infrastruttura gestita. | Configurare repo, trigger, connector e confini di accesso. |
| CLI non interattiva `-p` | Job nel tuo ambiente o pipeline shell. | Permessi, timeout, input/output ed exit status. |
| `--bare` | Ridurre auto-discovery e rendere esplicita la configurazione. | Reinserire espressamente le dipendenze e policy necessarie. |
| Agent SDK | Integrare il motore agentico nel prodotto. | Orchestrazione applicativa, strumenti e verifica. |
| GitHub Action | Reagire a eventi con workflow personalizzati. | Trigger, identità, credenziali, strumenti e limiti dei turni. |
| Code Review gestito | Ottenere finding su una PR. | Valutare i finding e decidere le modifiche. |

Nel corso, `-p` da solo carica il contesto previsto dall'installazione; `--bare` evita auto-discovery di istruzioni e componenti. Se togli configurazione implicita, potresti togliere anche controlli su cui facevi affidamento. Output JSON e schema facilitano il consumo da script; verifica risultato strutturato, errori ed exit status.

Il Code Review gestito descritto pubblica finding, non approva o blocca la PR e non applica fix. La GitHub Action è invece un ambiente per automazione personalizzata che può avere capacità di scrittura. Non confondere il servizio di review con un gate CI o un agente autorizzato a modificare il repository.

Un caso mostrato nei materiali aggiuntivi è il debugging automatico: recupero log → individuazione e deduplica degli errori → patch → PR da rivedere. Il valore viene dal collegare errore osservato, codice e verifica; non dalla semplice esecuzione periodica di un modello.

## Verificare un run non supervisionato

Parti dal diff effettivo, confrontalo con lo scope, esegui controlli e conserva gli esiti. Controlla modifiche inattese e test indeboliti. Una revisione con contesto fresco può trovare errori che l'autore ha razionalizzato; non sostituisce prove eseguibili.

Un plugin distribuisce configurazione e codice, non solo prose utili. Prima di abilitarlo, esamina hook, server, istruzioni e privilegi; versionalo come una dipendenza. Componenti aggiuntivi possono affiancarsi a quelli già presenti, aumentando lavoro e superficie operativa.

## Scenario di controllo

Vuoi garantire che un run non pubblichi direttamente su `main` e non dichiari successo senza test. Basta scriverlo in `CLAUDE.md`? No: istruzioni per la convenzione, permessi e protezioni del branch per il confine di scrittura, hook/gate appropriati per i test e verifica degli esiti. Ogni controllo copre una proprietà diversa.

## Fonti

- Claude Code in Action: [sessioni lunghe](../Corso%20preparatorio/Claude%20Code%20in%20Action/01-steer-the-work/001-steering-long-sessions.md), [CLAUDE.md](../Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/002-a-claude-md-that-follows.md), [skill di verifica](../Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/003-verification-skills.md), [permessi](../Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/004-permission-modes.md), [hook](../Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/005-hooks.md), [headless e scheduling](../Corso%20preparatorio/Claude%20Code%20in%20Action/03-automate-repeat-work/006-scheduled-tasks-and-headless.md), [GitHub e review](../Corso%20preparatorio/Claude%20Code%20in%20Action/03-automate-repeat-work/007-github-actions-and-code-review.md), [verifica](../Corso%20preparatorio/Claude%20Code%20in%20Action/04-verify-and-share/008-trust-it-verifying-unsupervised-runs.md), [plugin](../Corso%20preparatorio/Claude%20Code%20in%20Action/04-verify-and-share/009-plugins.md).
- [Appunti aggiuntivi API](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/APPUNTI-AGGIUNTIVI.md): debugging e worktree, distinti dal curriculum osservato. Le descrizioni dei prodotti sono quelle delle fonti archiviate, senza verifica indipendente delle funzionalità correnti.
