# Claude Certified Architect

## Guida ai fondamenti

Otto capitoli e dodici infografiche originali, con esempi svolti che seguono un'applicazione di assistenza clienti: dalla prima chiamata API alla verifica delle modifiche prima del rilascio.

**Come usare il manuale.** Leggi la spiegazione, segui l'esempio e usa l'infografica per ripassare. Alla fine di ogni capitolo, prova a rispondere alla domanda di verifica prima di leggere la soluzione. Se conosci già l'argomento, parti dall'esempio e controlla di saper motivare ogni scelta progettuale.

I capitoli rielaborano la guida Foundations del repository. Gli esempi svolti e il progetto commentato dell'ultimo capitolo sono integrazioni didattiche. La [guida online](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Study%20guide/README.md) raccoglie gli indici dei capitoli e gli scenari su cui esercitarsi.

<!-- contents -->

# 1. API, contesto e output strutturato

## Come funziona lo scambio con l'API

La Messages API non conserva autonomamente lo stato della conversazione: il modello può usare soltanto il contesto incluso nella richiesta. Spetta all'applicazione salvare la cronologia e scegliere quali informazioni reinviare. Questo riguarda il funzionamento della conversazione, non i tempi di conservazione dei dati da parte del servizio. Inoltre, i diversi prodotti Claude possono gestire le sessioni in modi differenti.

In una tipica applicazione web, il percorso è: client, backend dell'applicazione, provider, backend e infine client. Le credenziali del provider devono restare nel backend, che applica l'autenticazione dell'utente, i controlli di accesso e i limiti di spesa. La chiave API segreta dell'applicazione non deve arrivare al browser.

Una richiesta indica il modello nel campo `model`, passa i messaggi in `messages` e imposta con `max_tokens` il limite massimo di generazione. Le istruzioni generali vanno in `system`. La risposta contiene il contenuto generato, i dati di utilizzo e il motivo per cui la generazione si è fermata. Il campo `content` è una sequenza di blocchi: può includere testo, chiamate a strumenti, blocchi di ragionamento e risultati di strumenti eseguiti dal provider.

La scorciatoia `content[0].text`, usata nel primo tutorial, va bene soltanto se sai che il primo blocco contiene testo e che quel blocco è tutto ciò che ti serve. Negli altri casi, controlla il tipo di ciascun blocco e conserva la struttura completa della risposta.

![Scheda Foundations 02: stato dell'API, blocchi dei messaggi e limiti di generazione](../study-diagrams/full-course/images/02-foundations-api-state-and-budgets.png)

## Stato della conversazione: salvare, selezionare e reinviare

Un semplice ciclo di chat aggiunge il messaggio dell'utente alla cronologia, interroga il modello, salva la risposta dell'assistente, aggiunge la domanda successiva e invia una nuova richiesta. Se ometti la risposta precedente, il modello perde il riferimento necessario per capire una domanda che la richiama. Se salvi soltanto il testo di una chiamata a uno strumento, perdi le informazioni che consentono di collegarla al suo risultato.

**Nella pratica.** Tieni distinta la cronologia persistente dal contesto inviato in un singolo turno. Puoi conservare tutta la cronologia e inviarne soltanto una selezione o un riepilogo, purché restino disponibili l'obiettivo, i vincoli, le decisioni e le coppie chiamata-risultato necessarie. Non spezzare una sequenza di chiamate a strumenti. I riepiloghi possono perdere dettagli: salva nello stato esterno gli identificativi, le autorizzazioni e i risultati verificati che devono rimanere esatti.

La cache riduce l'elaborazione ripetuta degli input che reinvii. Non sostituisce la gestione dello stato e non crea una memoria implicita della conversazione.

## Limiti di generazione e motivi di arresto

`max_tokens` stabilisce un massimo, non la lunghezza desiderata della risposta. Raggiungerlo può lasciare incompleta una risposta che, a prima vista, sembra corretta. Il limite di output è inoltre distinto dalla finestra di contesto, che determina quante informazioni il modello può gestire secondo le regole della specifica versione.

| Segnale della Messages API | Significato operativo |
| --- | --- |
| `end_turn` | Il turno del modello è terminato. Il contenuto va comunque verificato. |
| `tool_use` | Il modello chiede all'applicazione di eseguire uno strumento. Occorre proseguire il ciclo. |
| `max_tokens` | È stato raggiunto il limite di generazione. La risposta potrebbe essere troncata. |
| `stop_sequence` | È stata incontrata una sequenza di arresto configurata nella richiesta. |

Questi sono i casi principali trattati nel corso; non sono un elenco completo di tutti i valori futuri o di quelli usati da altri provider.

### Dove si trovano questi valori e quando servono

**Contesto e caso d'uso.** Stai sviluppando un'applicazione che chiama la Messages API. Dopo ogni chiamata devi decidere se mostrare una risposta conclusa, eseguire uno strumento oppure gestire un risultato incompleto. Questi segnali sono valori del campo `stop_reason` nella risposta JSON dell'API. Sono metadati separati dal testo generato e non sono, di per sé, errori HTTP.

Attenzione alla differenza tra richiesta e risposta: nella richiesta, `"max_tokens": 1024` imposta il limite di generazione; nella risposta, `"stop_reason": "max_tokens"` indica che quel limite è stato raggiunto. Analogamente, `stop_sequences` nella richiesta è l'elenco dei delimitatori configurati; `stop_sequence` nella risposta identifica quello che ha provocato l'arresto, oppure vale `null`.

Gli esempi seguenti sono risposte semplificate: omettono campi come `id`, `model` e `usage`.

**Risposta conclusa: `end_turn`.** Alla domanda sulla capitale della Francia, Claude può restituire:

```json
{
  "role": "assistant",
  "content": [
    {"type": "text", "text": "La capitale della Francia è Parigi."}
  ],
  "stop_reason": "end_turn",
  "stop_sequence": null
}
```

L'applicazione controlla contenuto e formato, mostra la risposta e attende il prossimo messaggio dell'utente. La fine del turno non dimostra che tutte le affermazioni siano corrette.

**Azione richiesta: `tool_use`.** Alla domanda «Che tempo fa a Roma?», se hai definito un tool `get_weather`, Claude può chiedere di chiamarlo:

```json
{
  "role": "assistant",
  "content": [
    {"type": "text", "text": "Controllo il meteo a Roma."},
    {
      "type": "tool_use",
      "id": "toolu_123",
      "name": "get_weather",
      "input": {"city": "Roma"}
    }
  ],
  "stop_reason": "tool_use",
  "stop_sequence": null
}
```

Ci sono due blocchi: testo e chiamata allo strumento. Per un tool eseguito dall'applicazione, questa risposta descrive l'azione richiesta, non il suo risultato. L'applicazione verifica la chiamata, esegue `get_weather` e aggiunge alla cronologia sia il messaggio completo dell'assistente sia il risultato seguente, qui ipotetico:

```json
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_123",
      "content": "18 °C, soleggiato"
    }
  ]
}
```

Il ruolo `user` è la convenzione del protocollo per inviare il risultato: il messaggio viene costruito dall'applicazione. `tool_use_id` lo collega alla chiamata originale. Reinviando la cronologia aggiornata con le definizioni degli strumenti, Claude può produrre una risposta finale:

```json
{
  "role": "assistant",
  "content": [
    {"type": "text", "text": "A Roma ci sono 18 °C e il cielo è soleggiato."}
  ],
  "stop_reason": "end_turn",
  "stop_sequence": null
}
```

**Limite raggiunto: `max_tokens`.** Un limite troppo basso può interrompere una spiegazione:

```json
{
  "role": "assistant",
  "content": [
    {"type": "text", "text": "Per configurare il servizio devi creare un account, poi"}
  ],
  "stop_reason": "max_tokens",
  "stop_sequence": null
}
```

L'applicazione tratta la risposta come potenzialmente incompleta e può aumentare il limite o richiedere una continuazione. Il controllo serve anche se il testo sembra finito. Se è incompleta una chiamata a uno strumento, non eseguirla: richiedi una generazione completa con un limite adeguato.

**Delimitatore incontrato: `stop_sequence`.** In un formato concordato puoi impostare nella richiesta `"stop_sequences": ["<FINE>"]` e chiedere al modello di terminare l'output con quel marcatore. Se viene generato, l'API interrompe il testo prima di includerlo:

```json
{
  "role": "assistant",
  "content": [
    {"type": "text", "text": "Il risultato è 42."}
  ],
  "stop_reason": "stop_sequence",
  "stop_sequence": "<FINE>"
}
```

Questa tecnica serve quando il flusso richiede un confine testuale esplicito. Un delimitatore che può comparire nei dati rischia di interrompere la risposta troppo presto.

La temperatura modifica la distribuzione da cui vengono campionati i token. In genere, abbassarla riduce la variabilità, ma non garantisce risposte vere né risultati sempre identici. Non risolve la mancanza di informazioni, uno schema sbagliato o un ragionamento insufficiente. Gli intervalli ammessi e la compatibilità dipendono dal modello e dalla modalità di ragionamento.

## Streaming: mostrare subito il testo e verificarne la completezza

Lo streaming mostra il contenuto mentre viene generato. Riduce l'attesa percepita dall'utente, anche se il lavoro di generazione resta lo stesso. La struttura logica comprende il messaggio, i blocchi di contenuto, gli aggiornamenti incrementali (delta) e la conclusione. I delta possono avere tipi diversi: non tutti contengono testo da mostrare all'utente.

L'SDK può ricostruire il messaggio finale mentre inoltri il testo all'interfaccia. Per aggiornare la cronologia e alimentare le elaborazioni successive, usa il messaggio completo. Se il flusso si interrompe, non considerare automaticamente valida la porzione ricevuta fino a quel momento.

### Messaggio, blocchi e delta: un esempio concreto

**Contesto e caso d'uso.** Stai costruendo una chat e vuoi mostrare la risposta mentre arriva, senza aspettare che sia interamente generata. Il messaggio è l'intera risposta dell'assistente. Il suo campo `content` contiene blocchi con tipi diversi: per esempio `text`, `tool_use` o, quando previsto, `thinking`. Un blocco di testo può contenere tutta la risposta: non corrisponde necessariamente a un paragrafo.

Un delta è un aggiornamento incrementale. Nel caso del testo contiene un frammento da aggiungere a quelli già ricevuti. Non coincide necessariamente con un token: può contenere parte di una parola, una parola o più parole.

```text
message_start: inizia il messaggio
  content_block_start: inizia il blocco text, indice 0
    content_block_delta: "La capitale "
    content_block_delta: "della Francia "
    content_block_delta: "è Parigi."
  content_block_stop: termina il blocco 0
message_delta: aggiorna i metadati, incluso stop_reason
message_stop: termina il messaggio
```

Questa è una rappresentazione didattica del flusso, non il JSON effettivo degli eventi. Il blocco ricostruito contiene `"La capitale della Francia è Parigi."`. Un evento reale che aggiunge testo può essere:

```json
{
  "type": "content_block_delta",
  "index": 0,
  "delta": {"type": "text_delta", "text": "La capitale "}
}
```

`index` identifica il blocco da aggiornare. Non tutti i delta vanno mostrati nella chat: un `input_json_delta` può contenere frammenti dei parametri di un tool, ancora incompleti, mentre altri aggiornamenti riguardano il ragionamento o metadati. L'applicazione li gestisce secondo il loro tipo.

### Perché usare il messaggio completo per cronologia e azioni

L'SDK è la libreria con cui il programma chiama l'API. I suoi helper di streaming possono passare subito il testo all'interfaccia e, contemporaneamente, accumulare gli eventi per ricostruire il messaggio completo con blocchi e metadati. Nell'SDK Python, ad esempio, `stream.get_final_message()` recupera il messaggio ricostruito.

Per la cronologia conserva la struttura completa: il solo testo visibile non contiene necessariamente le chiamate agli strumenti e i relativi identificativi. Per decidere il passo successivo, controlla anche `stop_reason`.

Supponi che la connessione cada dopo aver ricevuto:

```text
Per completare la configurazione devi:
1. Creare un account.
2. Impostare...
```

Il buffer parziale è ciò che hai accumulato fino a quel momento. Puoi mantenerlo visibile indicando che la risposta è stata interrotta, ma non registrarlo come risposta completata né usarlo automaticamente per avviare azioni. Anche uno streaming concluso regolarmente richiede un controllo: se `stop_reason` vale `max_tokens`, il contenuto può essere incompleto. La fine del trasporto e la completezza della risposta sono verifiche distinte.

**Nella pratica.** Se ricevi in streaming gli argomenti di uno strumento, aspetta che siano completi prima di eseguire un'operazione irreversibile. Verificali e autorizza l'operazione. Lo streaming degli strumenti a grana fine può rendere disponibili frammenti che non costituiscono ancora un JSON valido: migliora la reattività, ma richiede una gestione specifica degli errori.

## Dati strutturati: tre verifiche distinte

### Contesto: estrarre dati che un programma possa usare

Stai sviluppando un'applicazione che legge documenti e usa Claude per trasformarli in campi elaborabili automaticamente. Esempi: estrarre importi da fatture, scadenze da contratti o dati di un reso da una richiesta del cliente. Il risultato deve poter essere letto da un parser e passato a un gestionale o salvato in un database.

Supponi di fornire il testo «Fattura n. 123, emessa da Alfa Srl. Totale: 120 euro». Vuoi ottenere:

```json
{
  "numero": "123",
  "fornitore": "Alfa Srl",
  "totale": 120,
  "valuta": "EUR"
}
```

Questo JSON è il dato che vuoi estrarre. Nella risposta API potrebbe comparire come testo di un blocco `text`, oppure come oggetto `input` di una chiamata a un tool. Va distinto dal JSON esterno dell'API che contiene `role`, `content` e `stop_reason`.

### I tre controlli applicati alla fattura

1. **Presentazione:** nessuna introduzione, delimitazione da blocco di codice o testo aggiuntivo.
2. **Sintassi e schema:** JSON leggibile dal parser, con i campi e i tipi richiesti.
3. **Significato:** valori corretti e giustificati dalla fonte.

Superare una verifica non significa superare le successive. Un JSON che contiene un importo inventato rimane sbagliato.

| Verifica | Domanda pratica | Esempio di errore |
| --- | --- | --- |
| Presentazione | L'output contiene soltanto i dati attesi dal programma? | Il programma si aspetta JSON puro, ma riceve «Ecco il JSON:» o delimitatori Markdown prima dei dati. |
| Sintassi e schema | Il JSON si può leggere e rispetta campi e tipi richiesti? | Manca una virgola, manca il campo obbligatorio `totale` oppure contiene `"centoventi"` quando lo schema richiede un numero. |
| Significato | I valori corrispondono alla fonte? | Il JSON rispetta lo schema ma contiene `"totale": 999`, mentre la fattura riporta 120. |

Un parser verifica la sintassi. Un validatore di schema verifica struttura, tipi e vincoli dichiarati. Per verificare l'importo effettivo occorre confrontare il dato con la fonte. Nessuno dei primi due controlli dimostra da solo che il modello abbia letto correttamente il documento.

I corsi mostrano due tecniche:

| Tecnica | Come funziona | Limite |
| --- | --- | --- |
| Prefill dell'assistente e sequenza di arresto | Fornisci l'inizio della risposta e interrompi la generazione prima di una sequenza di chiusura indesiderata. | Orienta il formato, ma non garantisce il rispetto dello schema. La compatibilità dipende dal modello. |
| Strumento usato come schema di estrazione | Definisci i dati desiderati in `input_schema`, imponi l'uso di quello strumento e leggi i suoi argomenti. | Servono comunque uno schema corretto e la validazione. Forzare lo strumento non rende veri i valori estratti. |

Con il prefill, il modello prosegue esattamente dal punto in cui termina il prefisso fornito. Se il prefisso fa parte dei dati, devi unirlo al testo generato. La sequenza di arresto non compare nel testo restituito: evita quindi di usare una stringa che potrebbe comparire legittimamente nei dati.

### Le due tecniche nell'esempio della fattura

**Prefill e stop sequence.** Nei modelli e nelle modalità compatibili, fornisci già l'inizio della risposta dell'assistente, per esempio `{"numero":`. Il modello continua con `"123", "fornitore": "Alfa Srl", "totale": 120, "valuta": "EUR"}`. L'applicazione unisce prefisso e continuazione. Un delimitatore concordato può interrompere la generazione al confine previsto. È una tecnica per orientare l'output: iniziare con `{` non garantisce che tutto ciò che segue sia JSON valido o conforme allo schema.

**Tool come schema di estrazione.** Definisci un tool `estrai_fattura` e descrivi in `input_schema` i campi desiderati: `numero` e `fornitore` come stringhe, `totale` come numero e `valuta` come stringa. Configurando l'uso del tool, ottieni i dati nei suoi argomenti. La risposta API può contenere questo blocco:

```json
{
  "type": "tool_use",
  "id": "toolu_fattura_123",
  "name": "estrai_fattura",
  "input": {
    "numero": "123",
    "fornitore": "Alfa Srl",
    "totale": 120,
    "valuta": "EUR"
  }
}
```

I dati cercati sono già in `input`: qui il meccanismo dei tool serve a raccogliere campi strutturati. Se lo scopo dell'elaborazione è soltanto estrarre quei dati, l'applicazione può leggerli, validarli e terminare senza richiedere una successiva frase di Claude. Forzare la chiamata non dimostra che l'importo sia corretto: serve comunque il confronto con la fattura.

Nell'estrazione tramite strumento, l'applicazione può fermarsi dopo aver letto gli argomenti, se non intende proseguire la conversazione. Se invece continua a usare una cronologia che contiene quella chiamata, deve fornire il risultato secondo il protocollo previsto. L'esempio di estrazione non introduce un'eccezione generale al ciclo degli strumenti.

**Compatibilità tra versioni.** Queste tecniche, tratte dai corsi, non costituiscono un confronto completo con le funzionalità più recenti per l'output strutturato. Prima di implementarle, verifica quale meccanismo di schema supportano il modello e il provider. Non dare per scontato che il prefill sia compatibile con la modalità di ragionamento.

## Esempio svolto: una domanda successiva su un reso

### Scenario: una chat di assistenza per un negozio online

Un negozio vende dispositivi nuovi e ricondizionati. Il cliente scrive nella chat del sito; il backend del negozio chiama Claude tramite la Messages API. Il backend conserva la conversazione, recupera i documenti aziendali e controlla quali ordini il cliente può consultare. Claude formula le risposte usando il contesto ricevuto. Le regole seguenti sono inventate esclusivamente per l'esempio, non sono indicazioni su diritti o politiche di reso reali.

Il documento aziendale di esempio, versione `RESI-DEMO-v3`, contiene:

```text
Clausola A: il periodo di reso commerciale è di 30 giorni.
Clausola B: i prodotti personalizzati sono esclusi da questo reso.
Clausola C: i ricondizionati seguono le stesse regole dei nuovi.
```

L'obiettivo della prima parte è capire come gestire una domanda che fa riferimento alla risposta precedente. La seconda parte introduce un altro compito della stessa applicazione: estrarre dati per una pratica di rimborso.

### Primo compito: rispondere a una domanda successiva

Il cliente chiede: «Quali sono le eccezioni previste per i resi?». Il backend invia la domanda e il documento a Claude. Una richiesta semplificata contiene questi campi, oltre al modello e al limite di generazione:

```json
{
  "system": "Rispondi usando la politica fornita. Se manca un dato, dichiaralo.",
  "messages": [
    {
      "role": "user",
      "content": "Politica RESI-DEMO-v3: reso commerciale entro 30 giorni; prodotti personalizzati esclusi; ricondizionati con le stesse regole dei nuovi. Domanda: quali sono le eccezioni previste per i resi?"
    }
  ]
}
```

Claude risponde: «Secondo la politica fornita, i prodotti personalizzati sono esclusi dal reso commerciale». Il cliente scrive poi: «Vale anche per i dispositivi ricondizionati?».

Inviare soltanto quest'ultima frase farebbe perdere al modello il riferimento di «vale anche» e le regole del negozio. Per questa breve conversazione il backend può reinviare tutto lo scambio:

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Politica RESI-DEMO-v3: reso commerciale entro 30 giorni; prodotti personalizzati esclusi; ricondizionati con le stesse regole dei nuovi. Domanda: quali sono le eccezioni previste per i resi?"
    },
    {
      "role": "assistant",
      "content": "Secondo la politica fornita, i prodotti personalizzati sono esclusi dal reso commerciale."
    },
    {
      "role": "user",
      "content": "Vale anche per i dispositivi ricondizionati?"
    }
  ]
}
```

Questo è un estratto della seconda richiesta, non un corpo API completo. Si reinviano anche le istruzioni generali pertinenti. Una risposta coerente è: «Sì, secondo questa politica i ricondizionati seguono le stesse regole dei nuovi, compresa l'esclusione dei prodotti personalizzati». La conversazione dà il riferimento alla domanda; la clausola C fornisce il dato necessario per rispondere. La sola risposta precedente non sostituisce la fonte.

In conversazioni lunghe puoi selezionare il contesto rilevante invece di reinviare tutta la cronologia, mantenendo domanda, risposta pertinente e clausole necessarie. Conserva nel backend la versione del documento e le autorizzazioni del cliente. La presenza di un ID ordine nel testo non autorizza l'accesso a quell'ordine: il controllo spetta all'applicazione. Se recuperi l'ordine tramite un tool e riusi quello scambio, conserva sia il blocco `tool_use` dell'assistente sia il corrispondente `tool_result`.

### Secondo compito: estrarre i dati di una pratica di rimborso

Ora lo stesso servizio deve preparare una scheda da sottoporre a un operatore. Il cliente dice: «Mi è stato detto che avrei ricevuto un rimborso». Supponiamo che il backend abbia già verificato che l'ordine `ORD-123` appartenga al cliente. Il suo ID è quindi un dato noto e fornito all'estrattore; l'importo del rimborso invece non compare nel messaggio e non è stato recuperato da altre fonti.

Il backend chiede a Claude di estrarre l'ID noto e l'importo dichiarato, restituendo `null` per un importo assente. I dati attesi sono:

```json
{
  "ordine_id": "ORD-123",
  "importo_rimborso": null
}
```

Qui `null` significa «importo non disponibile». Il numero `0` significherebbe un importo noto pari a zero: sostituirlo al dato assente introdurrebbe un'informazione falsa. Se anche l'ID ordine fosse sconosciuto, bisognerebbe rappresentarne l'assenza secondo lo schema, anziché inventarlo.

Questa scheda registra ciò che è noto: non dimostra che il rimborso sia stato approvato e non autorizza un pagamento. L'applicazione può richiedere il dato mancante al cliente o recuperarlo da una fonte autorizzata prima di proseguire.

### Come si applicano i controlli del capitolo

| Controllo | Applicazione alla pratica |
| --- | --- |
| Presentazione | Se il componente si aspetta JSON puro, non accettare testo introduttivo come parte dei dati. |
| Sintassi e schema | Verifica che il JSON sia leggibile e che lo schema ammetta un numero oppure `null` per l'importo. |
| Significato | L'ordine deve provenire da una fonte verificata; l'importo assente deve restare sconosciuto. |
| Motivo di arresto | Con `max_tokens`, tratta l'estrazione come potenzialmente incompleta anche se il primo oggetto JSON si può leggere. Con `tool_use`, gestisci la chiamata secondo il flusso previsto. |
| Streaming | Se la connessione cade, conserva l'eventuale testo parziale come anteprima segnalata, senza registrarlo come estrazione definitiva. |

L'esempio collega due necessità del servizio: mantenere il contesto per rispondere al cliente e produrre dati affidabili per gli operatori. Ogni passaggio deve distinguere ciò che il cliente ha detto, ciò che il backend ha verificato e ciò che rimane sconosciuto.

## Domanda di verifica

Un estrattore restituisce JSON valido, ma tronca alcuni elenchi e inventa i valori mancanti. Basta abbassare la temperatura? No. Controlla separatamente `stop_reason` e i limiti di generazione, lo schema e i campi obbligatori, le istruzioni sui dati mancanti e la fedeltà alla fonte. La possibilità di leggere il JSON con un parser copre soltanto una parte del problema.

## Fonti

[accessing the api](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/003-accessing-the-api.md) · [multi turn conversations](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/006-multi-turn-conversations.md) · [temperature](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/010-temperature.md) · [response streaming](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/012-response-streaming.md) · [structured data](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/03-accessing-claude-with-the-api/013-structured-data.md) · [tools for structured data](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/06-tool-use-with-claude/042-tools-for-structured-data.md)

Le pagine delle lezioni includono sottotitoli e riferimenti temporali, dove disponibili.

Per i chiarimenti e gli esempi API di questo capitolo: [motivi di arresto](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons), [streaming e ricostruzione del messaggio](https://platform.claude.com/docs/en/build-with-claude/streaming), [definizione dei tool e input_schema](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools). Gli esempi sono didattici e semplificati; la compatibilità delle tecniche del corso va verificata per modello e versione.

# 2. Progettazione e valutazione dei prompt

## Un prompt deve definire un risultato verificabile

Un buon prompt chiarisce il compito, i dati in ingresso, i vincoli, l'output atteso e il comportamento nei casi limite. L'obiettivo è ridurre le interpretazioni diverse che il modello potrebbe dare alle stesse istruzioni.

Le quattro tecniche fondamentali del corso si completano a vicenda:

| Tecnica | Problema affrontato | Esempio didattico |
| --- | --- | --- |
| Istruzioni chiare e dirette | Il compito è implicito o nascosto nel contesto. | «Estrai le scadenze dal contratto.» |
| Specificità | La richiesta ammette risposte molto diverse. | «Usa date ISO 8601, indica la clausola di origine e restituisci `null` se la data è assente.» |
| Delimitatori XML | Istruzioni, esempi e dati sono mescolati. | Separa `<contract>` da `<examples>`. |
| Esempi one-shot o multi-shot | Formato, stile o casi ambigui sono difficili da descrivere. | Mostra scadenze esplicite, relative e assenti. |

I tag aiutano a distinguere il significato delle diverse parti del prompt, ma non costituiscono una protezione di sicurezza. Un documento racchiuso tra tag può comunque contenere istruzioni ostili: l'applicazione deve distinguere i dati da ciò che è autorizzato a impartire istruzioni.

Puoi essere specifico sia sul risultato finale sia sui passaggi da seguire. Se prescrivi molti passaggi, valuta se gestirli in un'unica richiesta oppure in un flusso di lavoro verificabile. Aggiungere istruzioni non aumenta automaticamente l'affidabilità.

Gli esempi devono essere corretti, rappresentativi e coerenti con le regole. Sono particolarmente utili per i casi che il prompt gestisce male, come il sarcasmo nella classificazione, gli input incompleti o i formati insoliti. Anche le risposte che hanno ottenuto buoni punteggi nelle valutazioni possono diventare esempi, dopo una revisione.

![Scheda Foundations 03: definire i prompt e valutarne il comportamento](../study-diagrams/full-course/images/03-foundations-prompting-and-evaluation.png)

## Il ciclo di valutazione

Il percorso è: versione di riferimento, dataset, esecuzione, valutazione, analisi degli errori, modifica e confronto.

Il corso costruisce una pipeline minima: inserisce un caso di test nel prompt, invia la richiesta al modello, salva la risposta e il giudizio, poi aggrega i risultati. In questo modo puoi confrontare le versioni su basi stabili, senza affidarti all'ultima risposta che sembra convincente.

Il dataset deve rappresentare il dominio reale, compresi i casi limite. Puoi costruirlo a mano o generarlo con un modello. La generazione sintetica fa risparmiare tempo, ma da sola non garantisce che i casi rispecchino la distribuzione reale.

**Nella pratica.** Includi casi reali anonimizzati, casi limite e richieste per cui non esiste una risposta valida. Quando trasformi un caso in un esempio del prompt, smetti di usarlo come prova indipendente della capacità di generalizzare. Conserva un insieme separato di casi di verifica e registra le versioni di modello, prompt, parametri, strumenti e dataset: altrimenti potresti attribuire al prompt un miglioramento dovuto a un'altra variabile.

## Scegliere come valutare le risposte

| Valutatore | Adatto a | Non basta per |
| --- | --- | --- |
| Codice | Controlli di parsing, schema, campi obbligatori, vincoli numerici e test eseguibili. | Giudizi aperti che non sono stati tradotti in regole verificabili. |
| Modello | Pertinenza, completezza, criteri semantici e valutazione di testo libero. | Garantire la correttezza o eliminare la necessità di calibrare i giudizi. |
| Persona | Ambiguità, calibrazione, qualità nel dominio e revisione degli errori con conseguenze rilevanti. | Valutare automaticamente grandi volumi a basso costo. |

Un modello valutatore riceve la richiesta, la risposta e una griglia di criteri. Chiedergli punti di forza, debolezze e una breve motivazione rende il punteggio interpretabile e utile per migliorare il prompt. Il giudizio, però, non diventa per questo una verità accertata.

`json.loads` verifica che il JSON sia leggibile dal parser; `ast.parse` controlla la sintassi Python; `re.compile` controlla quella di un'espressione regolare. Nessuno di questi controlli dimostra che il programma o l'espressione risolva il compito. Quando puoi verificarne il comportamento, usa casi con risultati attesi.

## Non nascondere gli errori nella media

In alcuni esempi, il tutorial calcola la media tra punteggi sintattici e semantici. È una dimostrazione semplice, non una regola generale per decidere un rilascio.

**Nella pratica.** Se un JSON non valido rende inutilizzabile la risposta, considera quel difetto bloccante: un buon punteggio semantico non può compensarlo. Oltre alla media, guarda i risultati per categoria e la frequenza degli errori. Un miglioramento sui casi più comuni può nascondere un peggioramento sistematico su un gruppo meno rappresentato.

Un giudice LLM può preferire risposte prolisse o un certo stile, fraintendere una soluzione sottile o lasciarsi influenzare dal testo che sta valutando. Collega i criteri a elementi verificabili e confronta i giudizi con un campione revisionato da persone. I punteggi ottenuti su piccoli dataset dimostrativi non stimano il tasso di successo in produzione.

## Una sequenza pratica per migliorare

1. Definisci cosa significa avere successo prima di riscrivere il prompt.
2. Misura il comportamento attuale e analizza gli errori.
3. Correggi l'ambiguità individuata: dati mancanti, formato, terminologia, esempi o passaggi.
4. Riesegui gli stessi casi e controlla che le altre categorie non siano peggiorate.
5. Dopo aver individuato il limite del sistema, valuta un altro modello, una modalità di ragionamento o un'architettura diversa.

Se il recupero dei documenti non fornisce mai le informazioni necessarie, un prompt scritto meglio non può ricrearle. Se serve un calcolo esatto, può essere preferibile uno strumento deterministico. Le valutazioni aiutano a capire dove intervenire.

## Ripasso di AI Fluency

Il modello delle 4D rende esplicito il ruolo umano nel ciclo di miglioramento. **Delegation** stabilisce cosa affidare all'AI. **Description** specifica il prodotto, il processo e il comportamento desiderati. **Discernment** valuta i risultati e la collaborazione. **Diligence** richiede di assumersi la responsabilità dei sistemi scelti, della trasparenza e dell'uso dei risultati. Description e Discernment formano un ciclo di feedback.

Per un ingegnere esperto, i criteri di delega e quelli di verifica vanno definiti insieme. Nell'automazione, l'AI esegue un compito delimitato; nell'augmentation, affianca il lavoro umano; nell'agency, riceve attività da svolgere con maggiore autonomia. Queste categorie non coincidono con i singoli schemi di orchestrazione del capitolo 5.

Questo ripasso rielabora materiale di Rick Dakan, Joseph Feller e Anthropic, copyright 2025, distribuito con licenza [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Anche questa rielaborazione è soggetta alla stessa licenza.

## Esempio svolto: misurare il miglioramento di un prompt sulle politiche di reso

Scrivi: «Estrai le scadenze dalla politica di reso. Per ciascuna, restituisci l'ID della clausola e una data ISO, oppure `null` se per calcolarla mancano informazioni». Inserisci un esempio con una data fissa e uno con «30 giorni dalla consegna». Quando conosci la data di consegna, affida il calcolo a codice deterministico. Quando manca, verifica che la risposta conservi la condizione senza inventare una data.

Confronta due versioni del prompt sugli stessi input tenuti da parte per la verifica. Un valutatore scritto in codice controlla il JSON e gli ID delle clausole. Un modello valutatore usa una griglia per controllare che le fonti giustifichino le affermazioni. Un revisore risolve i casi ambigui e controlla un campione dei giudizi automatici. Riporta separatamente i JSON non validi e le affermazioni prive di riscontro. Se la nuova versione migliora la media sui casi comuni, ma comincia a sbagliare le scadenze condizionali, analizza e correggi quel gruppo prima di considerare la modifica un miglioramento.

Le 4D si applicano direttamente: deleghi l'estrazione, descrivi output e vincoli, valuti se le conclusioni derivano dalla politica di reso e documenti i limiti noti, stabilendo chi gestisce i casi incerti.

## Domanda di verifica

Una nuova versione porta il punteggio medio da 8 a 9, ma il 10% degli output non è leggibile dal parser. Va rilasciata? Dipende dai requisiti; se il sistema che riceve i dati richiede JSON valido, il formato è un requisito bloccante e va corretto prima. Verifica anche che i casi di test non siano stati riutilizzati come esempi nel prompt.

## Fonti

[a typical eval workflow](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/04-prompt-evaluation/017-a-typical-eval-workflow.md) · [generating test datasets](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/04-prompt-evaluation/018-generating-test-datasets.md) · [model based grading](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/04-prompt-evaluation/020-model-based-grading.md) · [code based grading](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/04-prompt-evaluation/021-code-based-grading.md) · [prompt engineering](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/05-prompt-engineering-techniques/024-prompt-engineering.md) · [framework summary](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/AI%20Fluency%20-%20Framework%20%26%20Foundations/risorse/framework-summary.md) · [description summary](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/AI%20Fluency%20-%20Framework%20%26%20Foundations/risorse/description-summary.md) · [discernment summary](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/AI%20Fluency%20-%20Framework%20%26%20Foundations/risorse/discernment-summary.md) · [diligence summary](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/AI%20Fluency%20-%20Framework%20%26%20Foundations/risorse/diligence-summary.md)

Le pagine delle lezioni includono sottotitoli e riferimenti temporali, dove disponibili.

# 3. Uso degli strumenti: interfaccia, esecuzione ed errori

## Il modello propone, l'applicazione esegue

Uno strumento permette al modello di accedere a dati aggiornati, svolgere calcoli o compiere azioni. Nel caso di uno strumento lato client, Claude genera il nome e gli argomenti della chiamata; è il tuo codice a eseguire la funzione. Dichiarare uno strumento non ne provoca l'esecuzione.

Ogni strumento ha un nome, una descrizione e un `input_schema`. La descrizione deve spiegare cosa fa, quando usarlo, cosa restituisce e quali vincoli essenziali rispettare. I campi richiedono nomi, tipi e descrizioni che chiariscano gli input: «data» è molto meno preciso di «timestamp ISO 8601 con offset del fuso orario».

Lo schema e la funzione devono concordare su campi obbligatori, unità di misura, valori ammessi e valori predefiniti. Il backend deve comunque verificare la richiesta: la dichiarazione dello strumento non autorizza chi lo chiama e non dimostra che gli argomenti abbiano senso.

Il progetto dei promemoria mostra questa divisione dei compiti: il modello interpreta la richiesta; strumenti affidabili leggono l'ora, calcolano una data e salvano il promemoria. Un prompt più lungo, da solo, non offre la stessa precisione operativa.

## Il ciclo completo

L'applicazione invia a Claude messaggi e schemi degli strumenti. Claude restituisce le chiamate richieste. L'applicazione conserva il messaggio dell'assistente, verifica ed esegue le chiamate, poi ne invia i risultati a Claude. Il ciclo termina con una risposta oppure quando viene raggiunto un limite imposto dall'applicazione.

Un blocco `tool_use` contiene `id`, `name` e `input`. Il risultato corrispondente è un blocco `tool_result`, inserito in un messaggio `user`, il cui `tool_use_id` deve coincidere con l'ID ricevuto. Comunica gli errori di esecuzione nel risultato di quella chiamata con `is_error: true`, senza presentarli come operazioni riuscite.

Conserva l'intero messaggio dell'assistente prima di aggiungere i risultati. Restituisci un risultato per ciascuna chiamata e, quando un messaggio richiede più strumenti, raggruppa i risultati nel messaggio successivo secondo il formato previsto. Mantieni disponibili gli schemi necessari per interpretare le chiamate già presenti nella cronologia e prendere le decisioni successive.

Esempio didattico nel formato della Messages API:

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

Non cercare le chiamate in una posizione fissa come `content[1]`: scorri i blocchi e seleziona quelli di tipo `tool_use`. Una risposta può contenere testo, più chiamate e altri blocchi. Prosegui finché il modello non richiede più strumenti o interviene una condizione di arresto dell'applicazione.

![Scheda Foundations 04: eseguire il ciclo completo degli strumenti](../study-diagrams/full-course/images/04-foundations-tool-loop.png)

## Errori utili e autorizzazioni

Un errore come «è necessario specificare il fuso orario» permette di correggere la chiamata; «errore generico» aiuta poco. I risultati devono fornire quanto serve per decidere il passo successivo, senza esporre segreti o tracce di errore contenenti dati sensibili.

**Nella pratica.** Usa un registro di strumenti autorizzati, anziché eseguire dinamicamente nomi arbitrari generati dal modello. Verifica l'accesso sulla base dell'identità dell'utente e della risorsa richiesta. Un `customer_id` plausibile non dimostra che l'utente abbia diritto di accedere a quel cliente.

Imposta limiti di turni, tempo e costo, distinguendo gli errori recuperabili da quelli che richiedono l'arresto. Se un pagamento va in timeout, non sai automaticamente se sia stato eseguito: usa l'idempotenza e controlla lo stato prima di riprovare. In assenza del risultato, il modello non deve inventare una conferma.

## Il parallelismo dipende dalle dipendenze

Due letture indipendenti possono essere eseguite insieme. La sequenza «calcola la scadenza, poi crea un promemoria per quella data» deve invece restare ordinata. Più chiamate nello stesso messaggio possono ridurre gli scambi con il modello, ma spetta all'applicazione decidere come eseguirle, rispettando dipendenze e limiti delle risorse.

Il corso Google Cloud mostra uno strumento batch personalizzato che accetta più invocazioni. Raggrupparle non significa eseguirle contemporaneamente: il ciclo `for` sincrono del tutorial le esegue una dopo l'altra. Per il parallelismo serve un ambiente di esecuzione concorrente, e le operazioni devono consentirlo.

L'esempio dichiara inoltre gli argomenti come oggetto, ma poi applica loro `json.loads`. Schema e implementazione devono essere coerenti. Questa guida conserva l'idea architetturale senza riprodurre quel difetto. Lo strumento batch del corso è distinto dalla Message Batches API, che elabora richieste in modo asincrono.

## Scelta dello strumento e streaming

Nel formato Anthropic usato dal corso, `auto` lascia la scelta al modello, `any` impone l'uso di uno strumento e `tool` con `name` impone quello specifico strumento. La scelta forzata è utile per estrarre dati secondo uno schema, ma non sostituisce la verifica del loro significato e può avere limitazioni legate alla modalità di ragionamento.

Lo streaming degli strumenti a grana fine rende disponibili gli argomenti prima che siano completi, anche sotto forma di JSON parziale o non valido. Distingui gli eventi dell'API dalle funzioni di supporto dell'SDK: i nomi e le opzioni dei wrapper nei notebook non sono necessariamente parametri dell'API pubblica. In particolare, non presumere che `fine_grained=True` sia sempre un argomento valido di `messages.create`.

## Chi definisce lo schema e chi esegue lo strumento?

| Tipo di strumento | Schema | Esecuzione |
| --- | --- | --- |
| Strumento client personalizzato | Definito dall'applicazione. | Applicazione o servizio collegato. |
| Editor di testo del corso | Specifica predefinita e versionata. | Implementazione che fornisci per accedere al filesystem. |
| Computer use | Specifica predefinita e versionata. | Ambiente controllato da te, con gestione degli input e delle schermate. |
| Ricerca web lato server | Dichiarazione conforme all'interfaccia del provider. | Servizio del provider; risultati e citazioni compaiono in blocchi dedicati. |
| Esecuzione di codice lato server | Dichiarazione prevista dalla versione utilizzata. | Sandbox del provider. |

«Integrato» può significare che il modello conosce già lo schema, senza che il provider gestisca anche l'esecuzione. Questa distinzione stabilisce i confini di fiducia e le responsabilità operative.

## Esempio svolto: verificare una consegna e inviare una richiesta di reso

L'utente chiede di restituire un ordine. Claude propone una ricerca usando l'ID dell'ordine. Il backend verifica che l'ordine appartenga all'utente autenticato, interroga il servizio ordini e restituisce il risultato associandolo esattamente all'ID della chiamata di Claude. La ricerca dell'ordine e la lettura della politica di reso possono avvenire in parallelo se sono indipendenti. La verifica del diritto al reso dipende da entrambi i risultati, quindi avviene dopo. L'applicazione consente l'invio solo quando sono stati registrati l'esito positivo della verifica e le eventuali approvazioni richieste.

Supponiamo che l'invio vada in timeout quando il servizio potrebbe averlo già accettato. Registra l'esito come sconosciuto, cerca l'operazione tramite la chiave di idempotenza e riprova secondo le regole del servizio. Comunica il successo soltanto dopo averlo confermato. Un errore come «data di consegna non disponibile» può suggerire un percorso alternativo utile. Scrivere «operazione riuscita» soltanto perché il modello si aspettava un successo non offre alcuna garanzia.

## Domanda di verifica

Claude restituisce due chiamate. Il dispatcher ne esegue soltanto una e aggiunge il risultato come testo dell'assistente. Cosa va cambiato? Occorre scorrere tutti i blocchi `tool_use`, conservare il messaggio originale, eseguire le chiamate autorizzate, restituire i risultati con gli ID corrispondenti in un messaggio `user` e continuare il ciclo. Il difetto riguarda il protocollo implementato dall'applicazione.

## Fonti

[tool schemas](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/034-tool-schemas.md) · [handling message blocks](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/035-handling-message-blocks.md) · [sending tool results](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/036-sending-tool-results.md) · [implementing multiple turns](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/038-implementing-multiple-turns.md) · [fine grained tool calling](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/040-fine-grained-tool-calling.md) · [the text edit tool](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/041-the-text-edit-tool.md) · [the web search tool](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/06-tool-use-with-claude/042-the-web-search-tool.md) · [the batch tool](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/06-tool-use-with-claude/041-the-batch-tool.md)

Le pagine delle lezioni includono sottotitoli e riferimenti temporali, dove disponibili.

# 4. RAG, ricerca ibrida e qualità del contesto

## Prima scelta: documenti completi o recupero di estratti?

Se pochi documenti entrano nella finestra di contesto a un costo accettabile, passarli per intero è un buon punto di partenza: eviti gli errori introdotti dalla selezione degli estratti. La RAG diventa utile con raccolte ampie, documenti troppo lunghi o quando vuoi ridurre il contesto inviato a ogni richiesta. Introduce però acquisizione, indicizzazione e una possibile causa aggiuntiva di errore: la risposta può essere sbagliata perché le informazioni necessarie non sono mai state recuperate.

Scegli il sistema che raggiunge la qualità richiesta con complessità, latenza e costi sostenibili. Analizza separatamente il recupero delle informazioni e la generazione della risposta.

## Preparazione dei documenti e gestione delle richieste

La fase offline prepara i documenti, li divide in porzioni (chunk) e li indicizza. Quando arriva una domanda, il sistema recupera i candidati, li ordina, seleziona gli estratti pertinenti, costruisce il prompt e genera la risposta.

Accanto al vettore, conserva il testo originale o un riferimento da cui recuperarlo: il generatore ha bisogno del contenuto della fonte, non soltanto della sua rappresentazione numerica.

Gli embedding delle domande e dei documenti devono appartenere a spazi compatibili. Alcuni modelli di embedding distinguono esplicitamente gli input di tipo query da quelli di tipo documento. Il provider degli embedding è distinto dal modello generativo: i corsi usano VoyageAI; non è un'operazione svolta implicitamente da Claude.

**Nella pratica.** Conserva ID dei chunk, documento di origine, posizione, versione e autorizzazioni. Applica i controlli di accesso prima di esporre il contenuto all'utente o al modello. Il fatto che un documento sia nell'indice non autorizza l'utente a leggerlo. Aggiornamenti ed eliminazioni devono mantenere coerenti il testo e gli indici.

![Scheda Foundations 05: costruire una pipeline di recupero dei documenti](../study-diagrams/full-course/images/05-foundations-rag-pipeline-and-chunking.png)

## Dividere i documenti preservando il contesto utile

| Strategia | Vantaggio | Costo o rischio |
| --- | --- | --- |
| Dimensione fissa | Semplice, controlla il volume ed è applicabile a molti input. | Può spezzare frasi, tabelle o sezioni. |
| Frasi con sovrapposizione | Conserva le frasi e parte del contesto vicino. | La segmentazione può essere imprecisa e genera duplicati. |
| Struttura del documento | Segue sezioni, titoli e paragrafi che hanno un significato compiuto. | Richiede un parsing affidabile e sezioni di dimensioni gestibili. |
| Segmentazione semantica | Cerca di riconoscere i cambiamenti di argomento. | Aumenta calcolo e complessità; va valutata sul corpus reale. |

Chunk troppo piccoli perdono riferimenti e condizioni; chunk troppo grandi mescolano argomenti e occupano contesto. La sovrapposizione attenua i problemi ai confini, ma aumenta token, spazio di archiviazione e duplicati. Le dimensioni usate nei tutorial non sono valori ottimali per ogni situazione.

## Ricerca semantica, lessicale e fusione dei risultati

La ricerca vettoriale trova somiglianze di significato e collega formulazioni diverse dello stesso concetto. È meno affidabile quando la domanda dipende da un identificativo preciso, come `INC-2023-Q4-011`. BM25 usa corrispondenze lessicali, rarità e frequenza dei termini e normalizzazione per lunghezza del documento: può recuperare l'identificativo anche se l'embedding ne rappresenta male il significato.

La similarità del coseno misura l'angolo tra vettori: per vettori non nulli, è il prodotto scalare diviso per il prodotto delle loro norme. Valori più alti indicano maggiore somiglianza. La distanza del coseno, calcolata come `1 - similarità`, assegna invece valori più bassi ai risultati più vicini. Una similarità elevata non è la probabilità che la risposta sia corretta. Normalizzazione e intervalli dei valori dipendono dal modello: l'intervallo illustrato nel corso non è una proprietà universale.

La ricerca ibrida interroga entrambi gli indici e fonde i risultati. Non sommare direttamente i punteggi del coseno e quelli di BM25, perché usano scale diverse.

La Reciprocal Rank Fusion usa le posizioni in classifica:

```text
RRF(d) = somma, sugli indici che contengono d, di 1 / (k_rrf + rank(d))
```

Le posizioni partono da 1. `k_rrf` attenua il vantaggio dei primi posti e non indica quanti risultati restituire. I corsi citano 60 come valore comune e usano 1 per semplificare i calcoli dimostrativi. Per fondere ed eliminare i duplicati, lo stesso chunk deve avere un'identità coerente nei diversi indici.

![Scheda Foundations 06: recuperare e ordinare le informazioni pertinenti](../study-diagrams/full-course/images/06-foundations-hybrid-retrieval-and-diagnosis.png)

## Reranking e contextual retrieval risolvono problemi diversi

Il **reranking** interviene dopo il recupero: valuta il rapporto tra la domanda e i candidati e li riordina. Nell'esempio «Che cosa ha fatto il team ENG per gestire l'incidente?», deve dare priorità al contributo dell'ingegneria, anziché limitarsi a selezionare la sezione sulla cybersicurezza. Il corso usa Claude per riordinare i candidati e restituisce gli ID ordinati, senza rigenerare il testo dei chunk.

Il costo comprende una chiamata aggiuntiva, latenza e token di input per i candidati. Il reranking non può recuperare un documento che manca dall'insieme dei candidati. Restituire gli ID riduce l'output, ma non il costo di leggere i contenuti in ingresso. Controlla che gli ID restituiti esistano e non siano duplicati.

Il **contextual retrieval** interviene prima dell'indicizzazione. Genera una breve spiegazione che colloca ogni chunk nel documento originale e la aggiunge al chunk per l'indice vettoriale e per quello BM25. Aiuta quando un estratto, letto da solo, perde il soggetto, la data o il legame con la sua sezione.

Richiede elaborazione per ogni chunk durante l'acquisizione e può aggiungere contesto generato inesatto. Se il documento completo non entra nella finestra, il corso propone di usare la parte introduttiva e i chunk vicini. È una ricostruzione parziale, non equivale a leggere tutto il documento. Mantieni distinguibili il testo originale e il contesto aggiunto dal modello.

## Individuare il problema prima di ottimizzare

| Sintomo | Primo controllo | Possibile intervento |
| --- | --- | --- |
| Mancano i risultati con identificativi esatti. | Tokenizzazione, indice lessicale e filtri. | BM25 o ricerca ibrida. |
| Il candidato giusto è presente, ma troppo in basso. | Ordinamento rispetto all'intento della domanda. | Reranking. |
| Il chunk è incomprensibile senza il documento. | Titoli, riferimenti e punti in cui è stato diviso il testo. | Diversa segmentazione o contextual retrieval. |
| Il contesto è corretto, ma la risposta è sbagliata. | Prompt, ragionamento, aggregazione e fedeltà alla fonte. | Migliorare la generazione e le relative valutazioni. |
| Ci sono troppi estratti ripetitivi. | Sovrapposizione, duplicati e numero di candidati. | Eliminazione dei duplicati e selezione del contesto. |

**Nella pratica.** Misura separatamente la presenza delle informazioni necessarie tra i candidati, la qualità dell'ordinamento e la correttezza finale. Se mancano le informazioni, consenti una risposta come «informazioni insufficienti», anziché premiare le supposizioni. Le citazioni aiutano a verificare le conclusioni, ma non dimostrano che le fonti le giustifichino tutte.

## RAG e ricerca agentica

La RAG fornisce alla generazione un contesto recuperato da fonti esterne. Un agente può scegliere dinamicamente query, strumenti e passaggi di ricerca in base ai risultati. Una pipeline RAG può quindi essere uno degli strumenti dell'agente. Più iterazioni possono trovare informazioni migliori, ma rendono meno prevedibili costi e latenza.

## Esempio svolto: trovare un'eccezione tramite il suo codice

Un cliente chiede informazioni su «RMA-42 per dispositivi rigenerati». La ricerca lessicale può trovare il codice esatto della politica di reso; quella vettoriale può trovare le sezioni che parlano di «prodotti ricondizionati». Assegna ID stabili ai documenti o ai chunk di entrambi gli insiemi e fondi le classifiche. Nella Reciprocal Rank Fusion, ogni risultato contribuisce con `1 / (k + rank)` in ciascuna lista in cui compare. Con `k = 60`, una clausola seconda in entrambe le liste riceve `2/62`, più di `1/61`, ottenuto da una clausola prima in una sola lista. L'esempio mostra perché l'accordo fra le ricerche viene premiato. Scegli e valuta i parametri sulle tue domande reali.

Presta attenzione ai confini fra le sezioni. Se la regola generale è in un chunk e l'eccezione nel successivo, conserva la sezione in un unico chunk oppure carica anche il testo adiacente. Prima del reranking, verifica che il recupero includa i candidati necessari: riordinarli non può far comparire un'eccezione mai recuperata. Registra le informazioni attese, i candidati trovati, il contesto finale e la citazione finale. Se la clausola corretta arriva al modello, ma la risposta interpreta male la regola, indaga l'aderenza alle fonti o il ragionamento. Se manca già dai candidati, controlla indicizzazione, filtri e recupero prima di cambiare il prompt.

## Domanda di verifica

La ricerca ibrida trova la clausola corretta al dodicesimo posto, ma nel prompt entrano soltanto i primi tre chunk. Conviene intervenire subito con il contextual retrieval? Non necessariamente: valuta prima l'ordinamento, il numero di candidati e il reranking. Se la clausola non compare nemmeno fra i candidati, il solo reranking non può risolvere il problema.

## Fonti

[introducing retrieval augmented generation](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/044-introducing-retrieval-augmented-generation.md) · [text chunking strategies](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/045-text-chunking-strategies.md) · [text embeddings](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/046-text-embeddings.md) · [bm25 lexical search](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/049-bm25-lexical-search.md) · [a multi index rag pipeline](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/050-a-multi-index-rag-pipeline.md) · [reranking results](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/053-reranking-results.md) · [contextual retrieval](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/054-contextual-retrieval.md)

Le pagine delle lezioni includono sottotitoli e riferimenti temporali, dove disponibili.

# 5. Flussi di lavoro e agenti: quanta autonomia serve?

## La differenza è chi sceglie il percorso

In un workflow, l'applicazione stabilisce il percorso di esecuzione. Può includere decisioni di un LLM, diramazioni e cicli: non deve essere necessariamente lineare. In un agente, il modello sceglie dinamicamente come usare gli strumenti per raggiungere un obiettivo.

Il numero di chiamate non basta a distinguerli. Una sola chiamata a uno strumento non rende agentica un'architettura; una pipeline di dieci chiamate può essere interamente predefinita. Chiediti chi decide il passo successivo e in base a quali osservazioni.

Parti dal sistema più semplice che soddisfa il compito. Se il processo è noto, un workflow è più facile da testare, monitorare e delimitare. Gli agenti offrono flessibilità quando compiti e percorsi sono imprevedibili, ma richiedono più verifiche e introducono latenza e variabilità.

![Scheda Foundations 07: scegliere fra workflow e agente](../study-diagrams/full-course/images/07-foundations-workflows-and-agents.png)

## Gli schemi presentati nel corso

| Schema | Struttura | Quando usarlo | Compromesso |
| --- | --- | --- | --- |
| Chaining | A, poi B, poi C, con eventuali controlli intermedi. | Ogni attività dipende dal risultato precedente. | La latenza si accumula e gli errori possono propagarsi. |
| Parallelizzazione | Attività indipendenti, seguite dall'aggregazione. | Servono valutazioni separate o sezioni indipendenti. | Aumentano richieste, costi e gestione dei risultati parziali. |
| Routing | Classificazione, poi pipeline specializzata. | Categorie riconoscibili richiedono trattamenti diversi. | Il router può selezionare il ramo sbagliato. |
| Evaluator-optimizer | Produzione, valutazione e revisione. | La qualità si può giudicare con criteri che indicano come migliorare. | Servono più iterazioni e il miglioramento può essere solo apparente. |
| Ciclo agentico | Osservazione, decisione, azione e nuova osservazione. | Il percorso dipende dall'ambiente e dai risultati. | Esecuzione ed esito sono meno prevedibili. |

Nel **chaining**, la revisione può diventare un passaggio separato quando generare il contenuto e rispettare tutti i vincoli è difficile con un solo prompt. Fra i passaggi puoi inserire parsing, controlli o trasformazioni deterministiche. Usa una funzione quando è sufficiente, senza aggiungere una chiamata LLM.

Nella **parallelizzazione**, il corso valuta lo stesso oggetto rispetto a materiali diversi, con prompt specializzati, e poi aggrega i risultati. La latenza dei rami concorrenti è circa quella del ramo più lento, più aggregazione e costi di coordinamento. Il costo economico include tutti i rami: il parallelismo non è automaticamente più economico. I rami che modificano uno stato condiviso devono essere coordinati.

Nel **routing**, soltanto il ramo selezionato elabora il compito; non vengono attivati tutti gli specialisti. Il router può anche inviare le richieste semplici a un modello meno costoso. Valuta le categorie, gli input ambigui e il comportamento sulle richieste fuori dominio.

Nello schema **evaluator-optimizer**, l'esempio parte da un'immagine da trasformare in un modello CAD. Un componente produce il modello, un rendering lo rende osservabile e un valutatore lo confronta con l'immagine originale. Il feedback deve indicare come migliorare, oltre ad assegnare un punteggio. Definisci criteri di accettazione e un numero massimo di iterazioni.

## Progettare insieme strumenti e osservazioni

Strumenti semplici e combinabili permettono al modello di adattarsi a compiti non previsti in dettaglio. Claude Code combina lettura, ricerca, comandi shell e modifica dei file per implementare funzionalità, senza avere uno strumento dedicato a ogni possibile refactoring.

Gli strumenti generici offrono flessibilità, ma ampliano le azioni possibili. **Nella pratica**, scegli l'astrazione minima utile al dominio. Un assistente per la fatturazione potrebbe aver bisogno di uno strumento specifico per richiedere rimborsi, anziché di una shell con accesso illimitato al database.

Ogni azione deve produrre un risultato osservabile e verificabile. Leggere il codice prima di modificarlo, controllare il risultato di un'API e acquisire una schermata dopo un'interazione rispondono alla stessa esigenza: l'agente deve conoscere lo stato effettivo dell'ambiente.

Anche computer use segue il ciclo degli strumenti: il modello propone input del mouse o della tastiera, l'ambiente li esegue e restituisce nuove osservazioni. Poiché le interfacce cambiano, senza feedback il modello può continuare ad agire sulla base di uno stato ormai superato.

## Successo, arresto e recupero

La dichiarazione «ho finito» dell'agente deve essere verificata. Definisci un risultato osservabile: test superati, un file generato, uno stato del sistema controllato o criteri espliciti di qualità.

**Nella pratica.** Imposta limiti di turni, tempo e costo; conserva punti di ripristino; distingui letture, scritture reversibili e azioni difficili da annullare. Se manca un'informazione decisiva, chiedila anziché indovinarla. Dopo più errori senza nuovi elementi, può essere meglio coinvolgere una persona che riprovare ancora.

Lo stesso prodotto può combinare più architetture. Un workflow può includere una fase agentica delimitata e passarne il risultato a validatori deterministici. È spesso utile quando solo una parte del compito richiede esplorazione.

## Esempio svolto: una richiesta, due modi di gestirla

Per un reso standard, usa un workflow. Recupera ordine e politica di reso, applica una regola verificabile per stabilire se il reso è consentito e prepara la risposta al cliente. Un router invia le richieste in garanzia a un altro percorso già definito. I controlli indipendenti possono procedere insieme. Un valutatore può chiedere di riscrivere una bozza priva di una citazione, entro un numero massimo di tentativi.

Un reclamo con dati contraddittori può invece giustificare un agente con limiti precisi. L'agente decide quali informazioni esaminare in seguito sulla base di ciò che trova. Forniscigli l'ID del caso, strumenti di sola lettura, un obiettivo chiaro sulle informazioni da raccogliere e un limite di tempo. Se le fonti restano in conflitto, interrompi l'indagine e passa a una persona citazioni e domande aperte. Gestisci le scritture finali tramite un workflow con controlli espliciti. Dividi l'indagine fra più esecutori soltanto se possono lavorare indipendentemente e il coordinatore può riconciliare i risultati senza perdere i vincoli condivisi.

## Domanda di verifica

Devi estrarre dati da un contratto e scrivere un report con sezioni fisse. Serve un agente autonomo? Se i passaggi sono noti, preferisci un workflow di estrazione, validazione e generazione. Un agente delimitato può aiutare a cercare clausole collegate quando la navigazione nel documento è imprevedibile. Ogni aumento di autonomia deve rispondere a un'esigenza concreta.

## Fonti

[agents and workflows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/076-agents-and-workflows.md) · [parallelization workflows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/077-parallelization-workflows.md) · [chaining workflows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/078-chaining-workflows.md) · [routing workflows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/079-routing-workflows.md) · [agents and tools](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/080-agents-and-tools.md) · [environment inspection](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/081-environment-inspection.md) · [workflows vs agents](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/082-workflows-vs-agents.md) · [how computer use works](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/09-agents/080-how-computer-use-works.md) · [qualities of agents](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/09-agents/081-qualities-of-agents.md)

Le pagine delle lezioni includono sottotitoli e riferimenti temporali, dove disponibili.

# 6. MCP: integrazione, primitive e responsabilità

## MCP e chiamate agli strumenti si completano

Il tool calling descrive come un modello richiede un'operazione e ne riceve il risultato. Il Model Context Protocol standardizza il modo in cui le applicazioni scoprono e usano le funzionalità esposte dai server: strumenti, risorse e prompt. MCP non è un modello, un database vettoriale o un sostituto dell'orchestrazione.

Il vantaggio è poter riutilizzare le integrazioni. Un server GitHub espone funzionalità implementate sulle API di GitHub, evitando che ogni applicazione AI debba ricreare gli stessi schemi e adattatori. Puoi anche scrivere un server MCP: il protocollo, da solo, non garantisce che l'implementazione sia ufficiale o affidabile.

## Componenti e percorso della richiesta

- **Host:** l'applicazione che integra il modello e coordina interazioni, client MCP e regole di utilizzo.
- **Client MCP:** mantiene una sessione con un server e invia le richieste del protocollo.
- **Server MCP:** espone le primitive e implementa l'accesso a dati o servizi.

Nel progetto del corso, l'applicazione ottiene l'elenco degli strumenti tramite il client, adatta le definizioni al formato atteso da Claude e le invia con la domanda. Claude restituisce `tool_use`; l'applicazione inoltra la chiamata attraverso il client MCP; il server interroga il servizio esterno e restituisce il risultato. L'applicazione lo reinvia al modello nel formato previsto per i risultati degli strumenti.

```text
Utente -> host -> modello Claude: decisione
                        |
                     tool_use
                        |
Host -> client MCP -> server MCP -> servizio
Host <- client MCP <- server MCP <- risultato
Host -> Claude -> risposta
```

Nel flusso insegnato, il modello non apre autonomamente la connessione MCP. Gestione delle sessioni, autenticazione, conversione dei contenuti e applicazione delle regole spettano all'integrazione. Altri meccanismi di connessione gestita richiedono di consultare la relativa documentazione.

![Scheda Foundations 08: componenti e primitive MCP](../study-diagrams/full-course/images/08-foundations-mcp-primitives.png)

## Tre primitive: chi decide di usarle?

| Primitiva | Chi ne controlla normalmente l'uso | Esempio del corso | Operazioni principali |
| --- | --- | --- | --- |
| Tools | Il modello, entro le regole dell'host. | Leggere o modificare un documento quando il modello ne ha bisogno. | `list_tools`, `call_tool` |
| Resources | L'applicazione. | Completamento automatico e contenuto di un documento selezionato con `@`. | Elenco di risorse e template, `read_resource` |
| Prompts | L'utente, tramite l'interfaccia. | Comando `/format` con un documento come argomento. | `list_prompts`, `get_prompt` |

Queste sono convenzioni su chi decide l'uso delle funzionalità; non concedono automaticamente autorizzazioni. Uno strumento può essere di sola lettura. La distinzione fra tool e resource non equivale quindi a «scrivere o leggere»: riguarda il modo in cui vengono selezionati e forniti una funzionalità o un contenuto.

Una risorsa diretta ha un URI fisso, come `docs://documents`. Un template di risorsa ha un URI parametrico, come `docs://documents/{doc_id}`. Il contenuto ha un tipo MIME: il client deve distinguere testo, dati strutturati e dati binari secondo la risposta, senza presumere che tutto sia una stringa.

Un prompt è un template che restituisce messaggi con gli argomenti inseriti nei punti previsti. Recuperarlo non significa aver eseguito il compito o invocato un modello. Con `/format`, il client ottiene le istruzioni; in seguito il modello può usare gli strumenti necessari.

## Implementazione e diagnosi dei problemi

Il corso usa l'SDK Python con FastMCP: decoratori, annotazioni di tipo e descrizioni dei campi generano gli schemi e registrano gli strumenti. Verificare i tipi non sostituisce le regole del dominio: un documento può non esistere o non essere accessibile.

MCP Inspector permette di provare schemi, elenchi e chiamate degli strumenti, risorse e prompt senza coinvolgere il modello. Se uno strumento fallisce già nell'Inspector, correggi l'integrazione prima di modificare il prompt. Se funziona, ma il modello sceglie lo strumento sbagliato, esamina descrizioni, sovrapposizioni fra funzionalità e contesto esposto.

Il client deve inizializzare e chiudere correttamente sessioni e processi. Un esempio che legge soltanto il primo elemento di `contents` non è un parser valido per ogni risposta MCP.

## Trasporto e sicurezza

Il progetto locale usa `stdio`. Per un'integrazione remota, verifica i trasporti ufficiali e la versione MCP distribuita. I riferimenti generici del corso a HTTP o WebSockets non costituiscono una specifica di compatibilità.

**Nella pratica.** Un protocollo uniforme non rende affidabile il contenuto remoto. Applica le identità e le autorizzazioni effettive dei servizi, esamina i server configurati, limita gli strumenti esposti e considera le istruzioni presenti nei dati restituiti come contenuto non attendibile. Gestisci eventuali nomi uguali su server diversi, mantenendo il collegamento fra ogni funzionalità e il suo server di origine.

MCP non elimina quote, latenza, guasti dei servizi o gestione dei segreti. Standardizza l'interfaccia di integrazione; autorizzazioni e correttezza restano responsabilità dell'applicazione.

## Esempio svolto: lo stesso documento attraverso tre interfacce

In un'applicazione di assistenza, selezionare una politica dal completamento automatico può indurre l'host a leggere una risorsa MCP come `docs://policy/returns`. Se una domanda non specifica quale politica serva, l'host può esporre uno strumento di ricerca e lasciare che il modello ne proponga l'uso. Se l'utente seleziona «Prepara una risposta», può scegliere un prompt MCP che restituisce template di messaggi riutilizzabili. L'host deve comunque invocare il modello e gestire l'esecuzione.

Supponiamo che Claude riceva per errore «documento non disponibile». Riproduci la lettura della risorsa o la chiamata allo strumento con MCP Inspector, usando le stesse condizioni di accesso. Se fallisce anche lì, controlla credenziali, URI o schema e comportamento del server. Se funziona, ma il modello continua a scegliere l'operazione sbagliata, rivedi descrizioni e funzionalità esposte dall'host. Tratta il testo del documento come dati e verifica il diritto di accesso dell'utente presso il servizio.

## Domanda di verifica

Un utente seleziona un documento tramite completamento automatico e vuole includerlo nel prompt. Claude deve necessariamente chiamare uno strumento? No: una risorsa letta dall'applicazione corrisponde a questo modo di controllare l'accesso al contesto. Se invece Claude deve decidere quali documenti cercare durante il lavoro, è adatto uno strumento di ricerca. I dati possono essere simili, ma cambia chi decide quando recuperarli.

## Fonti

[introducing mcp](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/01-introduction/002-introducing-mcp.md) · [mcp clients](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/01-introduction/003-mcp-clients.md) · [defining tools with mcp](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/02-hands-on-with-mcp-servers/005-defining-tools-with-mcp.md) · [the server inspector](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/02-hands-on-with-mcp-servers/006-the-server-inspector.md) · [defining resources](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/03-connecting-with-mcp-clients/009-defining-resources.md) · [defining prompts](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/03-connecting-with-mcp-clients/011-defining-prompts.md) · [mcp review](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/04-assessment-and-wrap-up/014-mcp-review.md)

Le pagine delle lezioni includono sottotitoli e riferimenti temporali, dove disponibili.

# 7. Modelli, cache, ragionamento, documenti e cloud

## Scegliere il modello in base al compito

I corsi presentano Opus per i compiti complessi e le capacità più avanzate, Sonnet per l'equilibrio fra prestazioni e costo e per la programmazione, Haiku per velocità ed economicità. È un orientamento sulle famiglie di modelli, non una specifica permanente: disponibilità del ragionamento, limiti e prestazioni vanno verificati sull'ID e sulla versione del modello scelto.

Scegli attraverso valutazioni sul compito reale. Può bastare il modello meno costoso che soddisfa i requisiti di qualità e latenza. L'applicazione può instradare i compiti semplici e quelli complessi verso modelli diversi. Anche il router, però, va valutato: se provoca errori e nuovi tentativi, il risparmio può scomparire.

**Nella pratica.** Misura il costo per compito completato correttamente, oltre al prezzo per token. Una chiamata economica può perdere il suo vantaggio se richiede molte iterazioni o correzioni umane.

![Scheda Foundations 09: scegliere il modello e il ragionamento esteso](../study-diagrams/full-course/images/09-foundations-models-and-thinking.png)

## Ragionamento esteso: qualità, tempo e token

La modalità di ragionamento esteso, o extended thinking, assegna più elaborazione prima della risposta. Può migliorare i risultati sui compiti difficili, ma aumenta latenza, token e complessità di gestione della risposta. Il corso consiglia di misurare prima il comportamento del prompt di base e poi verificare se il ragionamento aggiuntivo porta un miglioramento sufficiente.

Le risposte possono includere blocchi di ragionamento, testo finale e blocchi oscurati. Non presumere che tutto sia testo leggibile o che il contenuto mostrato descriva per intero l'elaborazione interna. Quando reinvii i messaggi, conserva senza modifiche i blocchi e le firme richiesti, soprattutto nelle sequenze che usano strumenti.

Nelle modalità con budget esplicito, devi coordinare i token dedicati al ragionamento con `max_tokens`. Modalità, campi e compatibilità variano fra modelli. La funzione di supporto `thinking_budget` del notebook e la sua configurazione dimostrativa non vanno copiate senza verifica. Il corso segnala restrizioni su prefill e temperatura: non combinare funzionalità soltanto perché sembrano compatibili.

Il ragionamento non sostituisce le informazioni mancanti nella ricerca, i calcoli deterministici o la verifica dell'output.

![Scheda Foundations 10: riutilizzare i prefissi stabili dei prompt](../study-diagrams/full-course/images/10-foundations-prompt-caching.png)

## Prompt caching: riutilizzare il prefisso

Il prompt caching riutilizza l'elaborazione già svolta sul contesto di input. Non memorizza le risposte, non crea memoria della conversazione e non amplia la finestra di contesto. Devi comunque inviare il contesto necessario.

Il corso propone questo ordine per il prefisso:

```text
tools -> system -> messages
contenuto stabile -> contenuto variabile
```

Un breakpoint indica che il prefisso fino a quel blocco compreso può essere memorizzato in cache. Modificare contenuti all'inizio può impedire il riuso delle parti successive. Modificare soltanto ciò che segue un prefisso ancora valido può invece conservarne il riuso.

Sono buoni candidati gli schemi stabili degli strumenti, le istruzioni lunghe e un documento su cui vengono poste molte domande. Un timestamp che cambia all'inizio del prompt di sistema può impedire di riutilizzare il contenuto successivo. Non aggiungere testo inutile soltanto per raggiungere la soglia minima della cache.

I corsi applicano `cache_control` a blocchi espliciti. Controlla `cache_creation_input_tokens` e `cache_read_input_tokens` per distinguere creazione e lettura della cache: impostare un'opzione non dimostra che la cache sia stata effettivamente usata.

**Compatibilità tra versioni.** I materiali presentano come regole generali una durata di un'ora, fino a quattro breakpoint e una soglia minima di 1024 token. Non estendere questi valori a tutti i modelli e provider. Durata (TTL), lunghezza minima, prezzi, invalidazione e modalità di caching vanno verificati nella documentazione del sistema effettivamente usato. La guida conserva il principio e riporta i valori del corso, senza considerarli specifiche attuali garantite.

**Nella pratica.** Se creare la cache costa più che elaborare normalmente l'input, il vantaggio dipende da quante volte la riusi prima della scadenza. Confronta il costo di creazione, letture e input variabile con quello senza cache. Il beneficio riguarda soprattutto l'elaborazione ripetuta dell'input iniziale (prefill); i nuovi token generati continuano ad avere un costo.

![Scheda Foundations 11: gestire file multimodali ed esecuzione di codice](../study-diagrams/full-course/images/11-foundations-multimodal-files-and-code.png)

## Immagini, PDF e citazioni

Un'immagine è un blocco multimodale, non una semplice stringa. Il corso mostra input in base64 e tramite URL. I PDF usano un blocco documento e, se il modello e il provider lo supportano, possono fornire sia testo sia informazioni visive.

Scegli l'input in funzione del problema: testo estratto per domande puramente testuali, PDF o immagini quando tabelle, impaginazione e grafici contengono le informazioni necessarie. Convertire tutto in testo può eliminare proprio ciò che serve. Dimensioni, qualità e numero di pagine incidono su costo e risultati; i limiti numerici e la formula dimostrativa per i token delle immagini non sono universali.

Per i documenti compatibili, puoi abilitare le citazioni. I risultati contengono riferimenti strutturati alle fonti, con pagine PDF o posizioni nel testo secondo il tipo di documento. Nell'interfaccia, conserva il collegamento fra ogni affermazione e il relativo riferimento, anziché mostrare soltanto il testo finale.

Una citazione rende verificabile la provenienza di un'affermazione, ma non ne dimostra la correttezza. Controlla che il passaggio citato giustifichi davvero la conclusione e che non sia stata omessa un'altra parte rilevante del documento.

## Files API ed esecuzione di codice

La Files API permette di caricare un file e riusarne l'ID senza reinviare ogni volta l'intero contenuto. Questo riuso è distinto da quello dell'elaborazione tramite prompt caching. Avere un ID del file non significa che leggerlo non consumi contesto o token.

Nel corso, l'esecuzione di codice avviene lato server: Claude scrive il codice, una sandbox lo esegue e restituisce standard output, errori e file prodotti. La sequenza dimostrata è: caricamento del CSV, ID del file e caricamento nel container, analisi, generazione dei file e download.

Questo permette di svolgere calcoli, analisi e generazione di grafici attraverso un'esecuzione reale, anziché chiedere al modello di simularla mentalmente. Dati, codice e interpretazione dei risultati devono comunque essere verificati.

Il corso descrive una sandbox Docker senza accesso alla rete. Questa caratteristica riguarda la versione dimostrata e non va estesa a ogni futura variante dello strumento. Files API, strumenti lato server e meccanismi di caricamento possono differire tra provider.

![Scheda Foundations 12: adattare l'integrazione ai diversi provider cloud](../study-diagrams/full-course/images/12-foundations-provider-boundaries.png)

## API diretta, Vertex AI e Bedrock

I principi architetturali precedenti rimangono validi, ma autenticazione, ID dei modelli, endpoint e formati dei blocchi non sono necessariamente intercambiabili.

| Aspetto | Anthropic API nel corso | Google Vertex AI nel corso | Amazon Bedrock nel corso |
| --- | --- | --- | --- |
| Client mostrato | `Anthropic` | `AnthropicVertex` | `boto3` Bedrock Runtime |
| Identità | Chiave API nel backend. | Credenziali Google o ADC, progetto e località. | Credenziali AWS con autorizzazioni IAM. |
| Richiesta mostrata | `messages.create` | `messages.create` del client Vertex. | `converse`, con un payload diverso da Messages. |
| Modello | ID Anthropic. | ID Vertex e disponibilità del modello nella località scelta. | ID supportato o profilo di inferenza. |
| Risultato dello strumento | Blocchi Anthropic `tool_use` e `tool_result`. | Adattamento supportato dal client. | Strutture Converse come `toolUse` e `toolResult`. |

Vertex richiede l'abilitazione del modello nel progetto. Il tutorial distingue `gcloud login` dalle Application Default Credentials: configurare la CLI non configura automaticamente le credenziali dell'SDK. La procedura interattiva del notebook non è un modello di gestione delle identità da trasferire automaticamente in produzione.

In Bedrock devono essere coerenti regione, modello, accesso e modalità di inferenza. I profili di inferenza tra regioni possono instradare le richieste verso destinazioni supportate; non consentono di usare qualsiasi modello da qualsiasi regione. Se la localizzazione dei dati è rilevante, verifica destinazioni effettive e regole applicabili prima di sceglierli.

**Nella pratica.** Mantieni adattatori per i provider e indica esplicitamente quali funzionalità sono supportate per streaming, strumenti, documenti, ragionamento e cache. Verifica funzionalità e versioni prima di promettere equivalenza. Il nome di un cloud o di un endpoint non basta a dimostrare residenza dei dati o conformità.

## Esempio svolto: ridurre i costi nell'analisi dei documenti di assistenza

Confronta prima le famiglie di modelli sugli stessi casi, come ricerche semplici ed eccezioni alle regole di reso. Misura il costo per soluzione corretta, includendo eventuali chiamate a modelli più capaci e revisione manuale. Per esempio, un primo tentativo da 1 unità e un secondo da 4 unità su un quarto dei casi costano in media 2 unità, prima della revisione. Confronta questa soluzione con una chiamata diretta da 4 unità, considerando qualità e latenza dei casi più lenti oltre al costo medio. Il passaggio a un modello più capace è utile solo se il criterio che lo attiva intercetta gli errori costosi.

Metti poi le definizioni stabili degli strumenti e la politica di reso prima dei dettagli variabili del caso. Osserva i contatori di creazione e lettura della cache su traffico realistico. L'ID di un file caricato può evitare trasferimenti ripetuti, ma l'input continua a consumare risorse del modello. Verifica ogni ipotesi di riuso sul modello e sul provider effettivi.

Se le zone ammesse per il reso sono disegnate su una mappa, l'estrazione del solo testo può perdere i confini. Usa un input PDF o immagine supportato e controlla che la pagina citata confermi la condizione riportata nella risposta. Se invece devi calcolare da un CSV il tempo mediano di risoluzione, esegui il calcolo e verifica righe incluse e unità di misura. Controlla il file prodotto prima di pubblicarlo. Quando passi a un nuovo provider, verifica l'intero percorso: identità, disponibilità del modello, conversione delle richieste, instradamento regionale e opzioni di file, cache e strumenti pertinenti.

## Domanda di verifica

Hai un documento lungo e invariato, sul quale arrivano spesso domande diverse. Quale ottimizzazione provi? Memorizza in cache il prefisso stabile e controlla i contatori. Se il documento è troppo grande, o il recupero può ridurre molto il contesto, confronta anche una soluzione RAG. Caricare il file una sola volta riduce il trasferimento, ma non dimostra l'uso della cache.

## Fonti

[overview of claude models](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/02-anthropic-overview/002-overview-of-claude-models.md) · [extended thinking](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/051-extended-thinking.md) · [image support](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/052-image-support.md) · [pdf support](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/053-pdf-support.md) · [citations](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/054-citations.md) · [rules of prompt caching](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/056-rules-of-prompt-caching.md) · [prompt caching in action](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/057-prompt-caching-in-action.md) · [code execution and the files api](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/058-code-execution-and-the-files-api.md) · [vertex ai setup](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/03-accessing-claude-with-the-api/004-vertex-ai-setup.md) · [making a request](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/03-accessing-claude-with-the-api/005-making-a-request.md) · [making a request](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/02-working-with-the-api/004-making-a-request.md)

Le pagine delle lezioni includono sottotitoli e riferimenti temporali, dove disponibili.

# 8. Claude Code: contesto, controlli e automazione

## Quattro componenti con compiti diversi

| Componente | Scopo | Esempio | Limite |
| --- | --- | --- | --- |
| `CLAUDE.md` | Convenzioni e istruzioni ricorrenti. | Dove inserire i nuovi gestori API e quali comandi usare per i test. | Orienta il modello, ma non impone il rispetto delle regole. |
| Skill | Procedura e risorse caricate quando servono. | Verificare diff, test e report prima di una PR. | Il modello deve selezionarla e seguirla. |
| Hook | Codice eseguito in corrispondenza di un evento. | Bloccare una chiamata o verificare una condizione di conclusione. | Dipende da quali eventi intercetta, dall'implementazione e dalla configurazione. |
| Plugin | Distribuzione di componenti. | Pacchetto versionato di Skill, hook e server MCP. | Può eseguire codice con i privilegi disponibili. |

Evita di inserire ogni nuovo requisito nel file di istruzioni. Le regole inderogabili richiedono controlli adeguati; le procedure occasionali non devono appesantire ogni sessione.

## Istruzioni e caricamento del contesto quando serve

Un buon `CLAUDE.md` è breve, preciso e verificabile. «Segui le buone pratiche» non aiuta il modello a scegliere; «inserisci ogni route in un file separato sotto `src/api/handlers`» può essere controllato. Quando vieti un comportamento, specifica anche cosa fare al suo posto.

Il corso distingue regole gestite dall'organizzazione, preferenze dell'utente, istruzioni condivise del progetto e note locali. Le istruzioni si combinano: non presumere che una regola locale prevalga sulle regole organizzative.

Gli import `@path` aiutano a organizzare i contenuti, ma nel corso vengono espansi nel contesto: non sono un caricamento su richiesta. Le Skill usano invece descrizioni per essere selezionate e rendono disponibili risorse di supporto quando servono. Una Skill può includere script eseguibili senza inserirne tutto il contenuto nel prompt.

Una Skill di verifica rende ripetibile la procedura: eseguire i controlli, esaminare il diff, accertarsi che i test non siano stati indeboliti e riportare i risultati. Una descrizione che ne facilita la selezione non offre però la stessa garanzia di un controllo deterministico che blocca l'avanzamento.

![Scheda Foundations 13: distinguere istruzioni e controlli in Claude Code](../study-diagrams/full-course/images/13-foundations-claude-code-controls.png)

## Hook: intervenire prima o dopo cambia il risultato

| Evento del corso | Uso | Distinzione essenziale |
| --- | --- | --- |
| `PreToolUse` | Consentire, negare o richiedere una revisione prima della chiamata. | Può impedire l'azione. |
| `PostToolUse` | Formattare o controllare dopo una chiamata riuscita. | L'azione è già avvenuta. |
| `Stop` | Verificare se il turno può terminare. | Può richiedere altro lavoro se una verifica non passa. |
| `SessionStart` | Preparare l'ambiente o ripristinare il contesto. | Il corso usa il matcher `compact` per reinserire il contesto dopo la compattazione. |

Nel formato dimostrato, `PreToolUse` restituisce una decisione JSON come `allow`, `deny` o `ask`. I codici di uscita hanno significati precisi: il corso usa `2` per gli errori bloccanti negli eventi che consentono il blocco e avverte che `1` non significa «blocca». Verifica le regole del singolo evento, senza applicare lo stesso significato dei codici a tutti gli hook.

**Nella pratica.** Un hook protegge soltanto le operazioni che intercetta. Per impedire scritture su un branch protetto, servono anche regole lato server e autorizzazioni effettive: riconoscere una stringa di comando shell non copre ogni possibile percorso. Un controllo basato sui test verifica le proprietà codificate nei test, non l'assenza di qualsiasi difetto.

## Permessi: autorizzare un'azione non ne dimostra la correttezza

Il corso presenta le modalità manuale, accept edits, plan, auto, don't ask e bypass permissions. È importante comprenderne i confini:

- **Plan:** permette di indagare e preparare un piano prima delle modifiche.
- **Accept edits:** velocizza le modifiche, che verranno revisionate in seguito.
- **Auto:** un classificatore valuta le azioni secondo le regole applicabili.
- **Don't ask:** esegue le azioni già consentite e nega quelle che richiederebbero una conferma; è utile quando nessuno può rispondere.
- **Bypass:** salta i controlli dei permessi; non equivale a isolare il processo in una sandbox.

Il classificatore valuta l'azione rispetto all'intento e al rischio, ma non verifica la correttezza del codice. Permessi, isolamento e verifica sono quindi livelli distinti. Nomi, disponibilità e liste di azioni consentite o bloccate dipendono dalla versione.

## Sessioni lunghe: conservare le decisioni

Per un lavoro consistente, prepara un piano e orienta l'esecuzione con il feedback. La compattazione libera contesto, ma può perdere dettagli: indica cosa deve sopravvivere, come obiettivi, decisioni e verifiche ancora da fare. Un riepilogo non è una copia esatta dell'intera cronologia.

La funzione rewind mostrata nel corso può ripristinare da un checkpoint la conversazione, il codice o entrambi. **Nella pratica**, non presumere che annulli effetti esterni, come messaggi inviati, chiamate cloud o modifiche al database. Occorre controllare il sistema interessato o eseguire operazioni compensative.

Un obiettivo richiede un risultato osservabile. Il valutatore del corso legge la trascrizione della sessione: per verificare «tutti i test di fatturazione passano» devono comparire risultati reali, non una promessa. Un loop ripete un controllo a intervalli; è diverso da una singola esecuzione che prosegue fino al completamento.

Worktree separati evitano che sessioni parallele scrivano sugli stessi file. Integrare il lavoro richiede comunque merge, revisione dei conflitti e verifiche. La funzionalità `.worktreeinclude` mostrata nel corso può copiare file ignorati da Git: decidi quali configurazioni e segreti debbano essere presenti in ogni ambiente.

## Automazione: scegliere dove eseguire il lavoro

| Soluzione del corso | Quando è utile | Responsabilità principale |
| --- | --- | --- |
| Attività pianificata nel cloud | Prompt ricorrenti o eventi su infrastruttura gestita. | Configurare repository, trigger, connettori e limiti di accesso. |
| CLI non interattiva con `-p` | Job nel tuo ambiente o in una pipeline shell. | Gestire permessi, timeout, input, output e codice di uscita. |
| `--bare` | Ridurre il rilevamento automatico e rendere esplicita la configurazione. | Ripristinare esplicitamente dipendenze e regole necessarie. |
| Agent SDK | Integrare il motore agentico in un prodotto. | Orchestrazione applicativa, strumenti e verifica. |
| GitHub Action | Workflow personalizzati attivati da eventi. | Trigger, identità, credenziali, strumenti e limiti di turni. |
| Code Review gestita | Ricevere rilievi su una PR. | Valutare i rilievi e decidere le modifiche. |

Nel corso, `-p` da solo carica il contesto abituale dell'installazione; `--bare` salta il rilevamento automatico di istruzioni e componenti. Eliminare la configurazione implicita può rimuovere anche controlli da cui dipendevi. Output JSON e schemi facilitano l'uso da parte degli script: verifica comunque risultati strutturati, errori e codice di uscita.

Il servizio gestito Code Review descritto nel corso pubblica rilievi: non approva né blocca la PR e non applica correzioni. Una GitHub Action offre invece un ambiente di automazione personalizzato che può avere permessi di scrittura. Distingui quindi il servizio di revisione da un controllo CI bloccante o da un agente autorizzato a modificare il repository.

Il materiale supplementare mostra un flusso di debugging automatico: recupero dei log, individuazione ed eliminazione degli errori duplicati, correzione e creazione di una PR da revisionare. Il valore deriva dal collegare errori osservati, codice e verifiche; avviare periodicamente un modello, da solo, non basta.

## Verificare un'esecuzione senza supervisione

Parti dal diff effettivo, confrontalo con il compito assegnato, esegui i controlli e conservane i risultati. Cerca modifiche inattese e test indeboliti. Una revisione con un contesto nuovo può trovare errori che l'autore ha finito per giustificare, ma non sostituisce le prove ottenute eseguendo i controlli.

Un plugin distribuisce configurazione e codice. Prima di abilitarlo, esamina hook, server, istruzioni e privilegi; gestiscine la versione come quella di una dipendenza. I componenti aggiunti possono operare insieme a quelli esistenti, aumentando il lavoro e le funzionalità da gestire sul piano operativo.

## Esempio svolto: verificare una modifica al servizio di assistenza

In un repository, chiedi a Claude Code di modificare la regola che stabilisce se un reso è consentito. Inserisci in `CLAUDE.md` la posizione delle regole e i normali comandi di test. Raccogli in una Skill la procedura di rilascio, usata solo occasionalmente. Usa un hook prima dell'azione quando devi impedire un'operazione intercettata, e un hook successivo per dare feedback dopo una modifica. Applica sul server le restrizioni di scrittura dei branch protetti. L'istruzione di non scrivere su `main` orienta il modello; la regola lato server copre anche chi scrive attraverso altri flussi di lavoro.

Per il lavoro senza supervisione, assegna al runner credenziali con permessi limitati e una condizione di completamento, per esempio: «i test sul diritto al reso passano e il diff contiene la modifica richiesta». Esamina i risultati, controlla che il diff non contenga modifiche estranee o test indeboliti e registra le prove. Un worktree separa le modifiche parallele, ma il merge richiede comunque una revisione dell'integrazione. Se l'agente riprende dopo la compattazione, ripristina decisione, versione e verifiche restanti da uno stato esplicito. Se un'azione ha già prodotto effetti esterni, controllali e correggili nel sistema interessato.

Scegli l'ambiente in base a chi lo gestisce: un job CLI è adatto a un runner controllato, l'SDK a un'integrazione di prodotto, una GitHub Action agli eventi del repository. Considera un commento della revisione gestita come un rilievo da valutare. Se il superamento dei test deve essere obbligatorio per il merge, configura il requisito nella CI e controlla quale identità possa modificarlo.

## Domanda di verifica

Vuoi impedire a un'esecuzione di pubblicare direttamente su `main` o di dichiarare il successo senza test. Basta `CLAUDE.md`? No. Servono istruzioni per la convenzione, permessi effettivi e protezioni dei branch per limitare la scrittura, hook o controlli adeguati per i test e verifica dei risultati. Ogni misura copre una proprietà diversa.

## Fonti

[steering long sessions](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/01-steer-the-work/001-steering-long-sessions.md) · [a claude md that follows](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/002-a-claude-md-that-follows.md) · [verification skills](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/003-verification-skills.md) · [permission modes](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/004-permission-modes.md) · [hooks](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/02-configure-claude/005-hooks.md) · [scheduled tasks and headless](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/03-automate-repeat-work/006-scheduled-tasks-and-headless.md) · [github actions and code review](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/03-automate-repeat-work/007-github-actions-and-code-review.md) · [trust it verifying unsupervised runs](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/04-verify-and-share/008-trust-it-verifying-unsupervised-runs.md) · [plugins](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20Code%20in%20Action/04-verify-and-share/009-plugins.md) · [APPUNTI AGGIUNTIVI](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/APPUNTI-AGGIUNTIVI.md)

Le pagine delle lezioni includono sottotitoli e riferimenti temporali, dove disponibili.

# 9. Un'architettura spiegata passo per passo

Un cliente scrive: «Posso restituire le mie cuffie ricondizionate? Sono arrivate il mese scorso». Il sistema deve spiegare se il reso è consentito, citando le informazioni su cui si basa, e proporre il passo successivo. Può inviare una richiesta soltanto dopo aver superato i controlli sui requisiti del reso e sulle approvazioni necessarie.

1. **Parti dallo stato e dall'identità.** Autentica il cliente e recupera il suo ordine rispettando le sue autorizzazioni. Conserva nello stato dell'applicazione l'ID dell'ordine e la data esatta di consegna. Fornisci al modello i messaggi e le informazioni pertinenti.
2. **Scegli un workflow.** Il percorso ordinario è noto: recupera ordine e politica di reso, applica la regola verificabile sulle date, prepara una risposta con citazioni e ottieni conferma per le eventuali operazioni di scrittura. Se i dati sono contraddittori, avvia un'indagine delimitata o passa il caso a una persona.
3. **Scegli come fornire le fonti.** Se la politica di reso è breve e stabile, includila per intero, purché entri nel contesto e la soluzione superi le valutazioni. Per una raccolta ampia, usa sia etichette esatte sia somiglianza semantica. Insieme alla regola generale, includi l'eccezione e la data di entrata in vigore.
4. **Definisci l'interfaccia di ogni strumento.** Lo strumento per gli ordini restituisce data di consegna e tipo di ordine. Uno strumento MCP di sola lettura può rendere disponibile la stessa ricerca sulle politiche a più host. L'applicazione verifica ogni azione rispetto all'identità effettiva e ne registra il risultato prima di comunicare il successo.
5. **Verifica risposta e azione.** Controlla schema di output, corrispondenza con la clausola, termine per il reso e approvazione delle scritture. Se manca la data, fornisci una risposta condizionale e chiedi l'informazione necessaria. Se l'invio va in timeout, accerta l'esito prima di riprovare.
6. **Misura e rilascia la modifica.** Valuta separatamente ordini oltre il termine, eccezioni, date mancanti e formati non validi. Misura latenza e costo per caso risolto correttamente. Prova la cache del prefisso stabile e verifica i contatori. Usa Claude Code per modifiche circoscritte, poi esamina il diff e i risultati effettivi prima del merge.

**Esercizio di diagnosi.** Una nuova versione risponde più velocemente alle richieste valide, ma rifiuta i resi di prodotti ricondizionati coperti da un'eccezione. Confronta, sugli stessi casi, i candidati recuperati dalla vecchia e dalla nuova versione. Se manca l'eccezione, controlla indice, query, filtri e confini dei chunk. Se il modello l'ha ricevuta, verifica se è stata ignorata dal prompt, dal modello o dal validatore. Mantieni quel caso nel dataset di valutazione, così che il rilascio successivo debba dimostrare la correzione.

La [matrice decisionale Architect](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/DECISIONS.md) e gli [scenari Foundations](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Study%20guide/SCENARIOS.md) offrono altri esercizi. Lo [study path Architect](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/STUDY-PATH.md) collega questi prerequisiti alle decisioni del livello Professional.

# Integrazione 1. Il percorso ufficiale Claude Architect

Aggiornamento del manuale: 2 dicembre 2026.

Questa integrazione collega il manuale Foundations al [percorso Claude Architect dell'Anthropic Partner Network](https://anthropic-partners.skilljar.com/path/claude-architect) e al corso preparatorio Professional. Il percorso si segue in autonomia e ha una durata indicativa di nove ore. Aiuta a valutare un'opportunità, progettare un'architettura Claude e motivare le scelte. Il programma e i pesi dell'esame Professional sono definiti separatamente dalla guida d'esame.

## Materiale disponibile e parti ancora da completare

| Area | Corso | Stato della revisione |
| --- | --- | --- |
| Base (Core) | AI Capabilities and Limitations | Lezioni esaminate fino a Next Steps; attività interattive e quiz da completare. |
| Base (Core) | AI Fluency for Builders | Esaminate tutte le nove lezioni; quiz non inviato. |
| Base (Core) | Claude Platform and Model Foundations | Esiste un archivio con titolo simile; non è stata verificata la corrispondenza con il corso online attuale. |
| Specifico per il ruolo | Claude Platform 101 | Esaminate tutte le 13 lezioni; quiz non aperto. |
| Specifico per il ruolo | Claude Code 101 | Esaminate 7 lezioni su 12. Restano CLAUDE.md, subagenti, Skill, MCP e hook. |
| Specifico per il ruolo | Introduction to Model Context Protocol | Esiste un archivio; la corrispondenza con la versione del percorso non è stata ricontrollata. |
| Specifico per il ruolo | Introduction to subagents | Esaminate tutte le quattro lezioni. |
| Specifico per il ruolo | Product Foundations | Esaminate tutte le tre lezioni; scenario non svolto. |
| Specifico per il ruolo | Deployment Architecture | Esaminate tutte le cinque lezioni; simulazioni non svolte. |
| Specifico per il ruolo | Delivery Methodology | Esaminate tutte le sette lezioni; esercizi pratici non inviati. |

La [mappa dei corsi](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/LEARNING-PATH-CATALOG.md) e gli [appunti delle lezioni](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/LEARNING-PATH-COURSE-NOTES.md) nel repository riportano i collegamenti ufficiali e i dettagli. I file sono `Claude Certified Architect/LEARNING-PATH-CATALOG.md` e `Claude Certified Architect/LEARNING-PATH-COURSE-NOTES.md`. Aver letto le lezioni non equivale ad aver completato i corsi su Skilljar: dove indicato, quiz e attività interattive restano da svolgere.

Building with the Claude API, Claude with Amazon Bedrock, Claude with Google Cloud e Claude Code in Action sono approfondimenti utili e separati. La presenza dei loro archivi non dimostra che siano stati coperti anche i corsi specifici di questo percorso Architect.

# Integrazione 2. Prepararsi all'esame Professional

## Dai moduli del corso allo studio per l'esame

Tutti i cinque moduli del [Claude Certified Architect - Professional Prep Course](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional) sono stati esaminati e riassunti in appunti rielaborati. Il catalogo indica una durata complessiva di 733 minuti. Le attività di verifica intermedie e il quiz del corso sono stati saltati, senza inviare risposte.

| Modulo | Titolo ufficiale | Argomenti da studiare |
| --- | --- | --- |
| M1 | Claude Platform & Solution Design | Scegliere schema architetturale, modello, contesto e punto di accesso; adattare il recupero delle informazioni ai dati e al compito. |
| M2 | Enterprise Integration & Production | Definire criteri di accettazione, valutazioni, controlli su affidabilità e costi, confini delle identità, esperimenti e osservabilità. |
| M3 | Responsible AI, Safety & Risk for Architects | Posizionare i controlli su input, output e autorizzazioni; valutare prompt injection, equità, revisione umana e documentazione che dimostri la conformità. |
| M4 | Stakeholder Engagement, Lifecycle & GTM | Tradurre l'analisi iniziale in requisiti, spiegare i compromessi, gestire feedback, governance, modalità di distribuzione e risultati per gli sponsor. |
| M5 | Team Enablement & Operational Productivity | Predisporre configurazione e Skill condivise, favorire l'adozione, controllare la spesa, revisionare il codice assistito dall'AI e sviluppare autonomia operativa. |

## Sequenza di studio consigliata

1. Usa il manuale Foundations e gli appunti dei corsi per ripassare i meccanismi che non sai ancora spiegare con sicurezza.
2. Leggi gli appunti dei cinque moduli Professional per avere una visione del corso, poi studia in ordine le sezioni da 1 a 16 della guida orientata all'esame.
3. Confronta le scelte nella matrice decisionale e affronta i 16 scenari originali Professional prima di leggerne le spiegazioni.
4. Riprendi le decisioni sbagliate e controlla nella documentazione ufficiale aggiornata i dettagli di prodotto soggetti a cambiamento.

Per l'esame del 6 dicembre 2026, il repository fa riferimento all'Exam Guide v1.1, in vigore da novembre 2026. I moduli del corso aiutano nella preparazione, ma non stabiliscono il peso delle aree d'esame. Consulta le [priorità di ripasso](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Professional/03-revision-priorities.md) e gli [appunti del corso ufficiale](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Professional/07-official-course-notes.md), nei file `Claude Certified Architect/Professional/03-revision-priorities.md` e `07-official-course-notes.md`, per il collegamento al programma d'esame e lo stato del materiale esaminato.
