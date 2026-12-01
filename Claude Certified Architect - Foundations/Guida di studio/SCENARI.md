# Scenari di autoverifica

[← Guida](README.md) · [Matrice](DECISIONI.md)

Esercizi originali costruiti per questa guida. **Non sono domande dell'esame né dei quiz del repository.** Per ogni caso scegli un intervento e motivalo prima di aprire la soluzione. Sai il concetto se riesci anche a dire perché le alternative non risolvono il problema.

## 1. Il follow-up dimenticato

La prima risposta analizza un contratto. Alla domanda «e quali sono le eccezioni?» il modello risponde genericamente. A) Aumentare temperature. B) Inviare il contesto rilevante della conversazione. C) Abilitare prompt caching senza cambiare i messaggi.

<details><summary>Soluzione</summary>

**B.** La Messages API non recupera implicitamente il dialogo. Aumentare temperature cambia campionamento; la cache riusa input reinviati, non aggiunge informazioni assenti. Occorre includere fonte e antecedente del follow-up, entro il budget. [Ripasso](01-api-contesto-output.md).

</details>

## 2. JSON impeccabile, dati sbagliati

Un estrattore restituisce sempre lo schema corretto ma assegna 0 agli importi assenti. A) Un altro parser JSON. B) Temperature più bassa come unica modifica. C) Regola esplicita per l'assenza, esempi e verifica semantica sui documenti.

<details><summary>Soluzione</summary>

**C.** È una confusione fra «zero» e «non presente». Il parser non distingue questi significati e una temperature bassa può rendere più stabile lo stesso errore. Definisci la rappresentazione ammessa, per esempio `null` se lo schema lo consente, e valuta casi con importi assenti. [Ripasso](01-api-contesto-output.md).

</details>

## 3. Due tool, un solo risultato

Una risposta contiene testo e due `tool_use`. Il backend esegue la prima chiamata e invia solo il risultato come stringa assistant. A) Correggere il dispatcher e il contratto dei messaggi. B) Cambiare modello. C) Rimuovere il testo esplicativo del modello.

<details><summary>Soluzione</summary>

**A.** Conserva il contenuto assistant, gestisci tutte le chiamate e restituisci risultati user con i relativi `tool_use_id`. Modello e testo esplicativo non correggono ID mancanti o blocchi nel ruolo sbagliato. [Ripasso](03-tool-use.md).

</details>

## 4. Pagamento e timeout

Il tool di pagamento va in timeout dopo aver contattato il provider. A) Ripetere finché arriva successo. B) Assumere fallimento. C) Verificare lo stato usando identificativo/idempotenza prima di riprovare.

<details><summary>Soluzione</summary>

**C.** Il timeout riguarda l'osservazione, non prova l'assenza dell'effetto. A può duplicare il pagamento e B può riportare uno stato falso. È un'applicazione progettuale del principio di osservazione e gestione degli errori. [Ripasso](03-tool-use.md).

</details>

## 5. Codice incidente introvabile

La ricerca vettoriale trova discussioni sull'affidabilità ma non il documento con l'ID esatto. A) Solo thinking sul generatore. B) Ricerca lessicale/BM25 insieme al vettoriale. C) Più esempi di tono nella risposta.

<details><summary>Soluzione</summary>

**B.** Un codice raro è un buon segnale lessicale. Thinking e stile non riparano la mancanza di evidenza nel contesto. Verifica anche tokenizzazione e filtri: l'hybrid search non è una garanzia se il documento non è indicizzato. [Ripasso](04-rag-ricerca.md).

</details>

## 6. Le scale dei risultati

Devi fondere BM25 e cosine similarity. A) Sommare gli score grezzi. B) Usare soltanto la lista col numero massimo più alto. C) Fondere ranking con RRF e ID dei chunk coerenti.

<details><summary>Soluzione</summary>

**C.** Le scale non sono confrontabili direttamente. RRF combina le posizioni; il suo parametro di attenuazione non è il numero di risultati da mostrare. A e B possono favorire soltanto una scala numerica. [Ripasso](04-rag-ricerca.md).

</details>

## 7. Documento corretto fuori dai primi tre

Il candidato utile è in posizione 15 dei 30 recuperati; il generatore riceve i primi tre. A) Reranking dei candidati prima della selezione finale. B) Solo più output token. C) Cache del prompt sbagliato.

<details><summary>Soluzione</summary>

**A.** L'evidenza esiste, ma l'ordine non riflette abbastanza l'intento. Valuta costo e miglioramento del reranker. B non aggiunge prove all'input e C accelera un input insufficiente. Se il documento non fosse nei 30, il reranker da solo non lo troverebbe. [Ripasso](04-rag-ricerca.md).

</details>

## 8. Il paragrafo senza soggetto

Un chunk dice «questo incremento» ma non riporta metrica, periodo o organizzazione. A) Aggiungere contesto di documento al chunk prima di indicizzarlo, verificando l'arricchimento. B) Solo riordinare chunk ugualmente ambigui. C) Chiedere sempre risposte più lunghe.

<details><summary>Soluzione</summary>

**A**, oppure correggere i confini del chunk se il contesto è adiacente. Contextual retrieval arricchisce i chunk in ingestione; reranking lavora invece sui candidati della query. La lunghezza della risposta non ricostruisce informazioni non fornite. [Ripasso](04-rag-ricerca.md).

</details>

## 9. Processo noto, autonomia costosa

Un report richiede estrazione, controllo numerico e redazione, sempre nello stesso ordine. Un agente continua a esplorare tool senza migliorare il risultato. A) Workflow con step e gate espliciti. B) Tool più generici e nessun limite. C) Più turni per ogni richiesta.

<details><summary>Soluzione</summary>

**A.** Il percorso è noto: la scelta dinamica dei passi aggiunge variabilità senza un bisogno dimostrato. B e C ampliano spazio d'azione e costo. Una fase agentica delimitata resta possibile se emerge una ricerca non prevedibile. [Ripasso](05-workflow-agenti.md).

</details>

## 10. Fan-out o routing?

Ogni richiesta appartiene a un tipo noto: supporto tecnico oppure fatturazione, ciascuno con strumenti diversi. Vuoi evitare lavoro inutile. A) Inviare sempre a tutti gli specialisti e aggregare. B) Classificare e scegliere la pipeline pertinente, gestendo l'ambiguità. C) Dare tutti gli strumenti a una singola richiesta generica.

<details><summary>Soluzione</summary>

**B.** È routing. A è parallelization, utile se servono davvero più analisi indipendenti. C può funzionare, ma non offre di per sé la specializzazione e il confine richiesti. Il router deve essere valutato, inclusi casi incerti. [Ripasso](05-workflow-agenti.md).

</details>

## 11. Documento selezionato dall'utente

La UI offre `@documento` e inserisce il contenuto scelto nel prompt. A) MCP resource gestita dall'app. B) MCP tool obbligatorio per ogni turno. C) MCP prompt che automaticamente legge ogni documento.

<details><summary>Soluzione</summary>

**A.** L'app decide come acquisire il contesto. B è adatto se deve scegliere il modello. C confonde template di messaggi con esecuzione e acquisizione automatica dei dati. [Ripasso](06-mcp.md).

</details>

## 12. Il server MCP non chiama Claude

`get_prompt('format', args)` restituisce messaggi, ma il documento non è cambiato. A) È un comportamento possibile: l'host deve inviare i messaggi al modello e gestire eventuali tool. B) Il protocollo è rotto perché ogni prompt deve modificare dati. C) Basta chiamare `list_tools`.

<details><summary>Soluzione</summary>

**A.** Recuperare il template è distinto da eseguire il compito. B attribuisce al protocollo un effetto che non garantisce; C scopre capacità senza invocarle. [Ripasso](06-mcp.md).

</details>

## 13. Cache senza hit

Un lungo system prompt identico è preceduto ogni volta da un timestamp diverso. I contatori mostrano creazioni, non letture. A) Spostare il contenuto variabile dopo un prefisso stabile e verificare le altre regole della cache. B) Caricare un file e assumere risolto. C) Abbassare temperature.

<details><summary>Soluzione</summary>

**A.** Il riuso è del prefisso, con regole di soglia e durata specifiche. Upload e cache sono meccanismi distinti. Temperature non rende identici gli input. [Ripasso](07-prestazioni-cloud.md).

</details>

## 14. Classificatore di azioni e bug

Un run in auto mode modifica solo file autorizzati ma introduce un bug. A) È impossibile se auto mode funziona. B) Separare verifica dell'intento da verifica del comportamento tramite test e diff. C) Passare a bypass per migliorare la correttezza.

<details><summary>Soluzione</summary>

**B.** Consentire un'azione non prova che il codice risultante sia corretto. A confonde due proprietà; C rimuove un controllo senza aggiungere una verifica. [Ripasso](08-claude-code.md).

</details>

## 15. Il divieto nelle istruzioni

«Non pubblicare su main» compare in `CLAUDE.md`. Vuoi farne un confine robusto. A) Ripeterlo in maiuscolo. B) Aggiungere solo un PostToolUse che segnala la pubblicazione. C) Permessi/protezioni pertinenti e controllo preventivo, mantenendo le istruzioni come guida.

<details><summary>Soluzione</summary>

**C.** Un controllo dopo il tool è troppo tardi per impedirne l'effetto. L'enforcement deve coprire i percorsi effettivi di scrittura; la ripetizione del prompt non sostituisce quei controlli. [Ripasso](08-claude-code.md).

</details>

## 16. Migrazione verso Bedrock

Il team copia un payload Messages API direttamente in `boto3.converse` e presume parità dei server tool. A) Adapter e verifica esplicita delle capacità. B) Cambiare solo il model ID. C) Aumentare il timeout.

<details><summary>Soluzione</summary>

**A.** Converse ha campi e forme dei blocchi propri. Identità, regioni, inference profile e feature vanno verificati. B e C non risolvono un contratto errato o una funzionalità non supportata. [Ripasso](07-prestazioni-cloud.md).

</details>

## Criterio di autovalutazione

Per ogni scenario verifica se sai: scegliere l'intervento; spiegare il meccanismo; identificare perché le altre opzioni falliscono; nominare un costo o una verifica ulteriore. Se sai soltanto la lettera, torna al capitolo. Questo esercizio misura il ripasso della guida e non stima la probabilità di superare l'esame.
