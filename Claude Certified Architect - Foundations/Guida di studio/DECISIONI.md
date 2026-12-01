# Matrice delle decisioni

[← Guida](README.md) · [Metti alla prova le scelte →](SCENARI.md)

Usala partendo dal sintomo. La scelta è condizionata dai requisiti: la stessa funzionalità può essere corretta in un prodotto e inadatta in un altro.

| Scenario / requisito | Scelta da valutare | Perché | Trade-off / verifica | Appunti |
| --- | --- | --- | --- | --- |
| Follow-up che perde il riferimento | Gestione esplicita della cronologia. | La Messages API riceve contesto per richiesta. | Budget, selezione e integrità dei blocchi. | [1](01-api-contesto-output.md) |
| Output troncato ma plausibile | Controllare stop reason e budget. | Il tetto di generazione può interrompere i dati. | Più token non correggono una semantica sbagliata. | [1](01-api-contesto-output.md) |
| UI bloccata in attesa di testo | Streaming. | Mostra progressivamente il risultato. | Non confermare dati parziali come completi. | [1](01-api-contesto-output.md) |
| Estrazione consumata da codice | Schema, parsing e validazione semantica. | Il formato fa parte del contratto. | Tool choice non garantisce verità dei valori. | [1](01-api-contesto-output.md) |
| Risposte variabili a istruzioni vaghe | Specificità ed esempi mirati. | Riducono ambiguità e mostrano casi limite. | Più token e rischio di esempi incoerenti. | [2](02-prompt-eval.md) |
| Confronto tra versioni del prompt | Eval su dataset stabile e rappresentativo. | Rende osservabile il cambiamento. | Evitare contaminazione fra esempi e verifica. | [2](02-prompt-eval.md) |
| Proprietà formalizzabile | Code grader. | Risultato ripetibile e poco costoso. | Sintassi non equivale a comportamento. | [2](02-prompt-eval.md) |
| Qualità aperta, rubrica esplicita | Model grader calibrato su revisione umana. | Scala il giudizio semantico. | Bias e variabilità del giudice. | [2](02-prompt-eval.md) |
| Ora, dati live o calcolo esatto | Tool affidabile. | La fonte operativa supera la congettura. | Errori, permessi, timeout e risultato verificato. | [3](03-tool-use.md) |
| Operazioni indipendenti | Tool call multiple e runtime concorrente. | Riduce attese seriali evitabili. | Quote, costo e fallimenti parziali. | [3](03-tool-use.md) |
| Operazione B usa risultato di A | Esecuzione sequenziale. | La dipendenza impone ordine. | Latenza cumulativa. | [3](03-tool-use.md) |
| Timeout su un'azione con effetti | Idempotenza e verifica dello stato. | Un timeout non prova che l'azione non sia avvenuta. | Retry ciechi possono duplicare gli effetti. | [3](03-tool-use.md) |
| Pochi documenti gestibili nel contesto | Full context come baseline. | Minore complessità e nessuna selezione dei chunk. | Costo, latenza e distrazione del contesto lungo. | [4](04-rag-ricerca.md) |
| Corpus ampio o troppo costoso per richiesta | RAG. | Seleziona evidenze prima della generazione. | Recall, ingestione e aggiornamento degli indici. | [4](04-rag-ricerca.md) |
| Query per ID o termine esatto | BM25 insieme alla ricerca semantica. | Il lessico integra le parafrasi degli embedding. | Tokenizzazione e gestione di più indici. | [4](04-rag-ricerca.md) |
| Ranking eterogenei da fondere | RRF con ID coerenti. | Combina posizioni senza confrontare score incompatibili. | Parametri e deduplica da valutare. | [4](04-rag-ricerca.md) |
| Evidenza nei candidati, ordine errato | Reranking. | Considera intento e relazione con i candidati. | Non recupera evidenza assente; aggiunge latenza. | [4](04-rag-ricerca.md) |
| Frammenti privi di soggetto o riferimenti | Chunking e contextual retrieval. | Ricostruisce parte del contesto perso. | Costo di ingestione ed errori nell'arricchimento. | [4](04-rag-ricerca.md) |
| Passaggi noti | Workflow. | Più facile vincolare e verificare. | Meno flessibilità per compiti nuovi. | [5](05-workflow-agenti.md) |
| Categorie note con trattamenti diversi | Routing. | Specializza il percorso e può risparmiare lavoro. | Errori del router e casi fuori dominio. | [5](05-workflow-agenti.md) |
| Valutazioni indipendenti dello stesso input | Parallelization + aggregazione. | Riduce il carico per ciascuna richiesta. | Più chiamate e gestione delle divergenze. | [5](05-workflow-agenti.md) |
| Revisione migliorabile con feedback | Evaluator-optimizer. | Usa il giudizio per correggere. | Arresto, costo e qualità del criterio. | [5](05-workflow-agenti.md) |
| Percorso dipendente da osservazioni imprevedibili | Fase agentica con budget. | Permette esplorazione e adattamento. | Più variabilità e verifica più difficile. | [5](05-workflow-agenti.md) |
| Integrazione riutilizzabile tra host | MCP. | Standardizza discovery e invocazione. | Sessioni, autorizzazioni e fiducia restano da gestire. | [6](06-mcp.md) |
| Modello decide quando acquisire dati | MCP tool. | Capacità selezionabile nel tool loop. | Policy e validazione backend. | [6](06-mcp.md) |
| App include un documento selezionato | MCP resource. | Contesto sotto controllo applicativo. | Il client deve interpretare i contenuti. | [6](06-mcp.md) |
| Utente avvia una procedura parametrica | MCP prompt. | Template riutilizzabile e valutato. | Recuperare messaggi non esegue il lavoro. | [6](06-mcp.md) |
| Task semplice ad alto volume | Modello rapido che supera le eval. | Riduce costo e latenza. | Verificare retry e costo per successo. | [7](07-prestazioni-cloud.md) |
| Task difficile non risolto dalla baseline | Thinking o modello più capace, misurati. | Più capacità di elaborazione. | Costo, latenza e compatibilità. | [7](07-prestazioni-cloud.md) |
| Input lungo identico, richieste frequenti | Prompt cache sul prefisso stabile. | Riusa lavoro di input. | TTL, soglia e costo di scrittura specifici. | [7](07-prestazioni-cloud.md) |
| Grafici e layout sono la prova | Input multimodale / PDF supportato. | Conserva informazione visiva. | Costo e limiti di visione da valutare. | [7](07-prestazioni-cloud.md) |
| Occorre verificare la provenienza | Citazioni strutturate. | Collega risposta e passaggi sorgenti. | Verificare anche che la citazione sostenga il claim. | [7](07-prestazioni-cloud.md) |
| File riusato o analisi computazionale | Files API e code execution supportati. | Separa upload, esecuzione e artefatti. | Disponibilità, contesto e sandbox non universali. | [7](07-prestazioni-cloud.md) |
| Standard aziendale su un cloud | Adapter provider e verifica delle capacità. | Allinea identità e infrastruttura. | Parità feature e località non automatiche. | [7](07-prestazioni-cloud.md) |
| Convenzione sempre utile | `CLAUDE.md` conciso. | Contesto condiviso. | Nessun enforcement deterministico. | [8](08-claude-code.md) |
| Procedura ripetuta e specializzata | Skill. | Carica istruzioni e risorse al bisogno. | Selezione e aderenza restano comportamentali. | [8](08-claude-code.md) |
| Azione da impedire prima che avvenga | PreToolUse + controlli di accesso pertinenti. | Interviene prima dell'effetto. | Coprire percorsi alternativi; PostToolUse è successivo. | [8](08-claude-code.md) |
| Criterio di completamento verificabile | Hook/gate di verifica e prove del run. | Riduce dipendenza dalla dichiarazione del modello. | Copre soltanto i criteri implementati. | [8](08-claude-code.md) |
| Sessioni che modificano codice in parallelo | Worktree separati. | Isola i file di lavoro. | Merge e test d'integrazione rimangono necessari. | [8](08-claude-code.md) |

Gli interventi su idempotenza, separazione dei dataset e policy sono applicazioni progettuali, non requisiti ufficiali attribuiti all'esame.
