# 6. MCP: integrazione, primitive e responsabilità

[← Guida](README.md) · [Successivo: prestazioni e cloud →](07-prestazioni-cloud.md)

## MCP e tool use sono complementari

Il tool calling descrive come il modello richiede un'operazione e riceve il risultato. **Model Context Protocol** standardizza come un'applicazione scopre e usa capacità esposte da server: tools, resources e prompts. Non è un modello, un database vettoriale o un sostituto dell'orchestrazione.

Il vantaggio è riutilizzare integrazioni: un server GitHub espone capacità implementate sopra le API GitHub, invece di obbligare ogni applicazione AI a riscrivere gli stessi schemi e adapter. Un MCP server può anche essere scritto da te; non implica che l'implementazione sia ufficiale o già affidabile.

## I componenti e il flusso

- **Host:** applicazione che integra il modello e coordina interazione, client MCP e policy.
- **Client MCP:** mantiene la sessione con un server e invia richieste di protocollo.
- **Server MCP:** espone primitive ed esegue l'integrazione con dati o servizi.

Nel progetto del corso, l'applicazione elenca i tool tramite il client, adatta le definizioni al formato atteso da Claude e le invia con la domanda. Claude restituisce un `tool_use`; l'applicazione instrada l'esecuzione al client MCP; il server chiama il servizio esterno e restituisce il risultato; l'applicazione lo reinvia al modello nel suo formato di tool result.

```text
utente → host → Claude                    decisione del modello
                  ↓ tool_use
         host → client MCP → server MCP → servizio
                  ← risultato ←
         host → Claude → risposta
```

Nel flusso insegnato, il modello non apre autonomamente la connessione MCP. Sessioni, autenticazione, conversione di contenuto e policy restano responsabilità dell'integrazione. Altre modalità di connessione gestita richiedono una verifica della relativa documentazione.

## Le tre primitive: chi decide di usarle?

| Primitiva | Controllo tipico | Uso del corso | Operazioni principali |
| --- | --- | --- | --- |
| Tools | Modello, entro policy dell'host. | Leggere o modificare un documento quando il modello ne ha bisogno. | `list_tools`, `call_tool` |
| Resources | Applicazione. | Autocomplete e contenuto di un documento selezionato con `@`. | Elenco risorse/template e `read_resource` |
| Prompts | Utente, attraverso la UI. | Comando `/format` con argomento documento. | `list_prompts`, `get_prompt` |

Queste sono convenzioni di controllo, non un'autorizzazione automatica. Un tool può essere di sola lettura. La distinzione tool/resource non è semplicemente «scrive contro legge»: dipende da come si sceglie di fornire la capacità o il contesto.

**Resource diretta:** URI fisso, per esempio `docs://documents`. **Resource template:** URI parametrico, per esempio `docs://documents/{doc_id}`. Il contenuto ha un tipo MIME; il client deve distinguere testo, dati strutturati e dati binari secondo il risultato ricevuto, anziché assumere sempre una singola stringa.

Un prompt è un template che restituisce messaggi con argomenti interpolati. Recuperarlo non significa avere già eseguito il lavoro né invocato un modello. Nell'esempio `/format`, il client riceve istruzioni; poi il modello può usare i tool necessari.

## Implementazione e debugging essenziali

Il corso usa il Python SDK con FastMCP: decorator, type hints e descrizioni dei campi generano schemi e registrano tool. La validazione dei tipi non sostituisce le regole di dominio: un documento può non esistere o non essere accessibile.

L'MCP Inspector permette di verificare schema, elenco tool, chiamate, risorse e prompt senza il modello. Se il tool fallisce già nell'Inspector, correggi l'integrazione prima di modificare il prompt. Se funziona ma il modello sceglie il tool sbagliato, esamina descrizioni, sovrapposizioni e contesto esposto.

Il client deve inizializzare e chiudere correttamente sessioni e processi. Un esempio che accede solo al primo elemento di `contents` non è un parser generale di ogni risposta MCP.

## Trasporto e sicurezza

Il progetto locale usa stdio. Per integrazioni remote, verifica i trasporti ufficiali e la versione MCP del deployment; i riferimenti generici a HTTP o WebSocket nei corsi non sono una matrice normativa di compatibilità.

**Applicazione progettuale.** Un protocollo uniforme non rende affidabile il contenuto remoto. Applica identità e permessi effettivi sul servizio, controlla i server configurati, limita gli strumenti esposti e considera istruzioni nei risultati come dati non attendibili. Gestisci collisioni di nomi tra server e conserva l'associazione corretta al server di origine.

MCP non elimina quote, latenza, errori del servizio o gestione dei segreti. Standardizza il confine d'integrazione, mentre autorizzazione e correttezza rimangono problemi applicativi.

## Scenario di controllo

Un utente seleziona un documento tramite autocomplete e vuole includerlo nel prompt. Devi obbligare Claude a chiamare un tool? No: una resource letta dall'applicazione è coerente con quel controllo. Se invece Claude deve decidere quali documenti cercare durante il ragionamento operativo, un tool di ricerca è adatto. Il dato può essere simile, cambia chi decide quando acquisirlo.

## Fonti

- MCP: [introduzione](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/01-introduction/002-introducing-mcp.md), [client e flusso](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/01-introduction/003-mcp-clients.md), [definizione tool](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/02-hands-on-with-mcp-servers/005-defining-tools-with-mcp.md), [Inspector](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/02-hands-on-with-mcp-servers/006-the-server-inspector.md), [resources](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/03-connecting-with-mcp-clients/009-defining-resources.md), [prompts](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/03-connecting-with-mcp-clients/011-defining-prompts.md), [review delle primitive](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/04-assessment-and-wrap-up/014-mcp-review.md).
