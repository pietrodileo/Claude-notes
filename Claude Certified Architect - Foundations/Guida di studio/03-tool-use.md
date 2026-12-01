# 3. Tool use: contratto, esecuzione ed errori

[← Guida](README.md) · [Successivo: RAG →](04-rag-ricerca.md)

## Il modello propone; il runtime esegue

Un tool estende il modello con dati aggiornati, calcoli o azioni. Per un **client tool**, Claude produce nome e argomenti; il tuo codice esegue la funzione. La dichiarazione del tool non esegue nulla da sola.

Ogni tool comprende `name`, `description` e `input_schema`. La descrizione deve spiegare cosa fa, quando usarlo, cosa restituisce e i vincoli essenziali. Le proprietà devono avere nomi, tipi e descrizioni che disambiguino gli input: «data» è molto meno utile di «timestamp ISO 8601 con offset».

Schema e funzione devono concordare su campi obbligatori, unità, valori ammessi e default. La validazione backend rimane necessaria: una dichiarazione non autorizza il chiamante e non prova che gli argomenti siano sensati.

Il progetto dei reminder mostra bene la divisione di lavoro: il modello interpreta la richiesta; strumenti affidabili leggono l'ora, calcolano una data ed effettuano la scrittura. Non conviene compensare un limite di precisione soltanto con un prompt più lungo.

## Il ciclo completo

```mermaid
sequenceDiagram
    participant A as Applicazione
    participant C as Claude
    participant T as Tool applicativo
    A->>C: messaggi + schemi
    C-->>A: assistant content con tool_use
    Note over A: conserva tutti i blocchi
    A->>T: valida, autorizza, esegui
    T-->>A: risultato o errore
    A->>C: cronologia + user tool_result
    C-->>A: altre richieste oppure risposta finale
```

Un blocco `tool_use` contiene `id`, `name` e `input`. Il risultato corrispondente è un blocco `tool_result` in un messaggio `user`, con `tool_use_id` uguale all'ID ricevuto. Un errore di esecuzione va restituito come risultato di quella chiamata con `is_error: true`, non occultato come successo.

Conserva l'intero messaggio assistant prima di aggiungere i risultati. Restituisci un risultato per ciascuna chiamata e, quando più tool sono richiesti nello stesso messaggio, raggruppane i risultati nel follow-up previsto dal protocollo. Mantieni gli schemi necessari alle chiamate storiche e alle successive decisioni.

**Esempio didattico, formato Messages API:**

```json
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_example",
      "content": "{\"status\":\"not_found\"}",
      "is_error": true
    }
  ]
}
```

Non accedere ai tool con un indice fisso come `content[1]`: scorri i blocchi e seleziona quelli di tipo `tool_use`. Una risposta può avere testo, più chiamate e altri blocchi. Il ciclo continua finché il modello non richiede più esecuzioni o interviene una condizione di arresto applicativa.

## Errori utili e autorità

Un errore come «timezone richiesta» permette di correggere la chiamata; «errore generico» offre poco feedback. I risultati devono essere sufficienti per la prossima decisione senza includere stack trace sensibili o segreti.

**Applicazione progettuale.** Usa un registro di tool consentiti, non esecuzione dinamica arbitraria del nome generato. Autorizza in base all'identità dell'utente e alla risorsa. Un `customer_id` plausibile non prova l'accesso a quel cliente.

Imposta limiti di turni, tempo e costo e distingui errori correggibili da errori terminali. Se un pagamento fallisce con timeout, non sai automaticamente se il pagamento è stato eseguito: usa idempotenza e verifica dello stato prima del retry. Il modello non deve inventare una conferma quando manca il risultato.

## Parallelismo: prima le dipendenze

Due letture indipendenti possono partire insieme. «Calcola scadenza → crea reminder a quella data» richiede sequenzialità. Più tool call nello stesso messaggio riducono i round trip, ma l'applicazione decide come eseguirle rispettando dipendenze e limiti delle risorse.

Google Cloud mostra un **batch tool** personalizzato che riceve più invocazioni. Questo raggruppa le richieste; **non garantisce concorrenza**: il `for` sincrono del tutorial le esegue una dopo l'altra. Per un'esecuzione simultanea serve un runtime concorrente, se le operazioni lo consentono.

Inoltre lo schema dell'esempio dichiara `arguments` come oggetto mentre il codice chiama `json.loads`: le due parti vanno rese coerenti. La guida conserva l'idea architetturale, non copia questo difetto. Il batch tool del corso non è la Message Batches API per elaborazioni asincrone di richieste.

## Tool choice e streaming

Nel formato Anthropic del corso: `auto` lascia la scelta al modello, `any` richiede un tool, `tool` con `name` richiede quel tool. Forzare il tool è utile per un'estrazione basata su schema; non sostituisce la validazione semantica e può avere restrizioni con il thinking.

Il fine-grained tool streaming consegna gli argomenti più presto, anche quando il JSON non è ancora completo o valido. Distingui eventi grezzi dell'API e helper SDK: nomi e opzioni degli wrapper del notebook non sono necessariamente parametri pubblici. Non presentare `fine_grained=True` del tutorial come firma universale di `messages.create`.

## Chi implementa cosa

| Tipo | Schema | Esecuzione |
| --- | --- | --- |
| Custom client tool | Definito dall'applicazione. | Applicazione o servizio collegato. |
| Text editor tool del corso | Specifica predefinita e versionata. | Implementazione filesystem a carico tuo. |
| Computer use | Specifica predefinita e versionata. | Ambiente controllato e input/screenshot a carico tuo. |
| Web search server-side | Tool dichiarato secondo il provider. | Servizio provider; risultati e citazioni in blocchi dedicati. |
| Code execution server-side | Tool dichiarato secondo la versione. | Sandbox del provider. |

«Built-in» può indicare che il modello conosce lo schema, senza implicare esecuzione gestita. Questa distinzione determina confini di fiducia e responsabilità operative.

## Scenario di controllo

Claude ha restituito due chiamate e il tuo dispatcher esegue soltanto la prima, poi aggiunge il risultato come testo assistant. Cosa correggi? Iterazione su tutti i `tool_use`, conservazione del messaggio originale, esecuzione autorizzata, risultati con ID associati in un messaggio user, prosecuzione del ciclo. L'errore è nel protocollo applicativo, non nella capacità del modello.

## Fonti

- API: [schemi](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/034-tool-schemas.md), [blocchi](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/035-handling-message-blocks.md), [risultati](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/036-sending-tool-results.md), [loop](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/038-implementing-multiple-turns.md), [fine-grained](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/040-fine-grained-tool-calling.md), [text editor](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/041-the-text-edit-tool.md), [web search](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/042-the-web-search-tool.md).
- Google Cloud: [batch tool](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/06-tool-use-with-claude/041-the-batch-tool.md). Le osservazioni sul ciclo sincrono e sul tipo di `arguments` sono correzioni editoriali verificabili nel codice della fonte.
