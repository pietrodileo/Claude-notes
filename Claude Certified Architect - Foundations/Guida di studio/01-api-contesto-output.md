# 1. API, contesto e output strutturato

[← Guida](README.md) · [Successivo: prompt ed eval →](02-prompt-eval.md)

## Il contratto che conta

La Messages API è stateless rispetto alla conversazione: il contesto utilizzabile è quello incluso nella richiesta. L'applicazione conserva la cronologia e costruisce il contesto da inviare. Questo non è un'affermazione sulla retention dei dati del servizio, né implica che tutti i prodotti Claude abbiano lo stesso modello di sessione.

Un'architettura web tipica è `client → backend applicativo → provider → backend → client`. Le credenziali del provider appartengono al backend. Qui si applicano autenticazione dell'utente, controllo degli accessi e budget; il browser non deve ricevere una chiave segreta dell'applicazione.

La richiesta sceglie un `model`, passa `messages` e un limite di generazione `max_tokens`; le istruzioni globali si passano nel parametro `system`. La risposta contiene contenuto, utilizzo e motivo di arresto. **Non trattare l'output come una stringa unica:** `content` è una sequenza di blocchi che possono rappresentare testo, chiamate a tool, thinking o risultati di tool server-side.

Il semplice `content[0].text` del primo tutorial è appropriato solo quando sai che esiste un primo blocco di testo e ti basta quello. Nel caso generale si ispezionano i tipi e si conserva la struttura completa.

## Stato: salvare, selezionare e ripassare

In una chat elementare il ciclo è: aggiungere il messaggio utente, chiamare il modello, salvare il contenuto dell'assistant, aggiungere il follow-up, richiamare. Se ometti la risposta precedente, il follow-up perde il riferimento; se salvi solo il testo di una chiamata a tool, perdi il contratto necessario per associarle il risultato.

**Applicazione progettuale.** Distingui archivio persistente e contesto del singolo turno. Puoi conservare la cronologia completa ma inviarne una selezione o una sintesi, purché preservi obiettivo, vincoli, decisioni e coppie tool call/result necessarie. Non tagliare una sequenza di tool a metà. Un riassunto può perdere dettagli: mantieni esternamente i dati che richiedono precisione, come identificativi, autorizzazioni e risultati verificati.

La cache non sostituisce questa gestione: riduce lavoro ripetuto su input reinviati, non crea memoria implicita del dialogo.

## Budget e motivi di arresto

`max_tokens` è un tetto, non una lunghezza da raggiungere. Se la generazione lo esaurisce, una risposta può essere incompleta anche quando contiene testo plausibile. Il budget di output è inoltre distinto dalla context window, che limita ciò che il modello può gestire complessivamente secondo le regole della versione.

| Segnale nella Messages API | Significato operativo |
| --- | --- |
| `end_turn` | Il turno del modello è terminato; resta da validare il contenuto. |
| `tool_use` | Il modello chiede esecuzione applicativa; continua il tool loop. |
| `max_tokens` | Limite raggiunto: gestisci possibile troncamento. |
| `stop_sequence` | È stata incontrata una sequenza di arresto configurata. |

Questi sono i casi centrali per il corso, non un elenco completo di tutti i possibili valori futuri o degli altri provider.

La temperature modifica la distribuzione di campionamento. Una temperature bassa tende a ridurre la variabilità; **non garantisce verità o determinismo assoluto**. Non corregge dati mancanti, schema errato o ragionamento insufficiente. Intervalli e compatibilità dipendono dal modello e dal thinking.

## Streaming: reattività e integrità sono problemi diversi

Lo streaming permette di mostrare contenuto prima che l'intero messaggio sia pronto. Migliora il tempo di attesa percepito; non elimina il lavoro di generazione. La struttura logica resta messaggio → blocchi → delta → chiusura. I delta possono avere tipi diversi: non tutti sono testo destinato all'utente.

L'SDK può assemblare il messaggio finale mentre inoltri il testo alla UI. Usa il messaggio completato per la cronologia e per la logica successiva. Se lo stream si interrompe, non promuovere automaticamente il buffer parziale a risposta valida.

**Applicazione progettuale.** Se sono in arrivo argomenti di un tool, non eseguire un'operazione irreversibile su un frammento di JSON. Prima devono essere disponibili argomenti completi, validazione e autorizzazione. Il fine-grained tool streaming anticipa frammenti anche non validi: è un vantaggio per la UI, un costo per la gestione degli errori.

## Dati strutturati: tre livelli distinti

1. **Presentazione:** nessuna premessa, nessun code fence o testo extra.
2. **Sintassi e schema:** JSON parsabile, proprietà e tipi richiesti.
3. **Semantica:** valori corretti e supportati dalla fonte.

Superare un livello non implica superare quello successivo. Un JSON con un importo inventato rimane un errore.

I corsi mostrano due ricette:

| Ricetta | Meccanismo | Limite |
| --- | --- | --- |
| Assistant prefill + stop sequence | Fornire l'inizio dell'output e arrestare il modello prima della chiusura indesiderata. | Steering del formato, non prova di conformità allo schema; compatibilità dipendente dal modello. |
| Tool come schema di estrazione | Definire i dati come `input_schema`, richiedere quel tool e leggere il suo `input`. | Richiede schema e validazione; tool choice forzato non rende veri i valori. |

Con il prefill, il modello continua dal punto esatto fornito: se quel prefisso appartiene ai dati, va ricomposto con l'output. La stop sequence non viene inclusa nel testo restituito. Non fermare la generazione su una stringa che può comparire legittimamente nei dati.

L'estrazione con un tool può terminare dopo la lettura degli argomenti se l'applicazione non continua la conversazione. Se continui una storia che contiene quella chiamata, devi rispettare il contratto di risposta del tool. Non usare l'esempio di estrazione come eccezione generale al tool loop.

**Limite di versione.** Le ricette storiche dei corsi non sono un confronto completo con le funzionalità di structured output delle API correnti. Per implementare, verifica lo schema supportato dal modello/provider; non assumere compatibilità del prefill con il thinking.

## Scenario di controllo

Un estrattore restituisce JSON valido ma tronca alcune liste e inventa valori mancanti. Abbassare la temperature risolve? No: controlla separatamente `stop_reason` e budget, schema e obbligatorietà dei campi, istruzioni su dati assenti e fedeltà alla fonte. La parsabilità da sola misura solo una parte del problema.

## Fonti

- API: [accesso e ciclo della richiesta](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/003-accessing-the-api.md), [multi-turn](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/006-multi-turn-conversations.md), [temperature](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/010-temperature.md), [streaming](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/012-response-streaming.md), [structured data](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/013-structured-data.md).
- Google Cloud: [tools for structured data](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/06-tool-use-with-claude/042-tools-for-structured-data.md).

Le pagine sorgenti includono sottotitoli e riferimenti temporali dove disponibili.
