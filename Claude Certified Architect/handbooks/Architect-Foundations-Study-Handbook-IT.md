# Claude Certified Architect

## Guida ai fondamenti

Nove capitoli, infografiche e integrazioni sul percorso di studio. Il filo conduttore è un'applicazione di assistenza clienti: dalla prima chiamata API alla verifica delle modifiche prima del rilascio. Gli scenari aziendali, le politiche di reso, gli identificativi e i risultati numerici degli esempi sono inventati a scopo didattico, salvo diversa indicazione.

**Come usare il manuale.** Leggi la spiegazione, segui l'esempio e usa l'infografica per ripassare. Alla fine di ogni capitolo, prova a rispondere alla domanda di verifica prima di leggere la soluzione. Se conosci già l'argomento, parti dall'esempio e controlla di saper motivare ogni scelta progettuale.

**Prima di iniziare.** Il cliente è la persona che usa la chat. Il frontend è l'interfaccia che vede; il backend è il programma del negozio, che conserva i dati e chiama servizi esterni. Un'API è l'interfaccia con cui due programmi si scambiano richieste e risposte. Il modello genera contenuti e propone operazioni usando ciò che riceve; il backend gestisce identità, memoria della conversazione, esecuzione e verifiche. Negli esempi JSON, un oggetto usa `{}`, un elenco usa `[]` e `null` rappresenta un dato assente secondo le regole dello schema. Gli esempi dichiarati come estratti o pseudocodice illustrano il meccanismo e non sono programmi pronti da eseguire.

I capitoli rielaborano la guida Foundations del repository. Gli esempi svolti e il progetto commentato dell'ultimo capitolo sono integrazioni didattiche. La [guida online](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Study%20guide/README.md) raccoglie gli indici dei capitoli e gli scenari su cui esercitarsi.

<!-- contents -->

# 1. API, contesto e output strutturato

FOUNDATIONS / CONCETTO CHIAVE

## 01 API, contesto e output strutturato

## Capitolo sostitutivo del manuale Foundations

Versione di studio aggiornata al 3 dicembre 2026. Destinata a un Software/AI Engineer che conosce REST, database e Python, ma vuole capire come progettare un’applicazione Claude affidabile.

Il filo conduttore è un assistente e-commerce che consulta gli ordini e le policy di reso. Per la cache useremo anche un manuale di integrazione HL7. Gli esempi sono illustrativi e non contengono dati reali.

![](assets/it/chapter-01/figure-01.png)

Figura 1. Architettura di riferimento: il backend controlla l’accesso e invoca la Messages API.

## Mappa del capitolo

| Sezioni | Argomenti |
| --- | --- |
| 02–05 | Messages API, cronologia, contesto e summary |
| 06–13 | Compaction, Prompt Caching, TTL, costi e combinazione |
| 14–16 | Content Blocks, stop reason, temperatura e Softmax |
| 17–20 | Tool Use, MCP, Harness e selezione dei tool |
| 21–24 | Streaming, SSE, delta e Fine-Grained Tool Streaming |
| 25–31 | JSON Outputs, Prefilling, Strict Tool Use e Tool Choice |
| 32–34 | Scenario integrato, ripasso e fonti |

Le sezioni «Approfondimento» estendono il capitolo originale: non implicano un peso specifico nell’esame Professional. Le funzionalità cambiano per modello, provider e versione API; MODEL\_ID è un segnaposto. I payload sono esempi didattici, non test end-to-end.

DA RICORDARE · Il modello propone e genera; l’applicazione conserva, controlla, valida ed esegue.

FOUNDATIONS / CONCETTO CHIAVE

## 02 Il contratto della Messages API

La Messages API è un’interfaccia HTTP: in modalità standard, invii il contesto di input e ricevi il prossimo messaggio dell’assistente. Un backend custodisce la API key (mai nel browser), autentica l’utente, applica i budget e controlla i dati accessibili.

```
{
  "model": "MODEL_ID",
  "max_tokens": 1024,
  "system": "Sei un assistente del servizio clienti.",
  "messages": [
    {
      "role": "user",
      "content": "Entro quanti giorni posso restituire un prodotto?"
    }
  ]
}
```

| Campo | Significato |
| --- | --- |
| model | ID del modello. |
| max_tokens | Tetto di generazione, non lunghezza target. |
| system | Istruzioni iniziali globali. |
| messages | Cronologia selezionata e richiesta corrente. |
| role / content | Ruolo e contenuto; content può essere stringa o lista di blocchi. |

## Istruzioni, dati e controlli

```
Sei un assistente del servizio clienti.
Usa le policy fornite. Non inventare dati sugli ordini.
Non promettere rimborsi non autorizzati.
Se mancano informazioni, richiedile.
```

Questo è un System Prompt. Il messaggio user («Posso restituire le cuffie?») è invece la richiesta specifica. Una regola come “non autorizzare rimborsi sopra 100 EUR” deve anche essere implementata lato server; un prompt non è una barriera di sicurezza.

Aggiornamento \[1\]: il campo system iniziale resta il riferimento. Alcuni modelli recenti supportano anche role: system dentro messages, dopo un turno user e secondo regole di posizionamento. Non assumere che sia sempre disponibile.

FOUNDATIONS / CONCETTO CHIAVE

## 03 Stateless e conversazioni multi-turn

Nella Messages API standard, non basta inviare il follow-up: Claude non recupera automaticamente lo scambio precedente. Stateless non significa che il provider non conservi dati; sono questioni distinte.

## Prima richiesta (frammento)

```
{
  "system": "Resi: nuovi 30 giorni; ricondizionati 14 giorni.",
  "messages": [
    {
      "role": "user",
      "content": "Entro quanti giorni posso restituire un prodotto nuovo?"
    }
  ]
}
```

Risposta: «Entro 30 giorni».

## Seconda richiesta sbagliata

```
{
  "messages": [
    {
      "role": "user",
      "content": "E se fosse ricondizionato?"
    }
  ]
}
```

## Seconda richiesta corretta

```
{
  "system": "Resi: nuovi 30 giorni; ricondizionati 14 giorni.",
  "messages": [
    {
      "role": "user",
      "content": "Entro quanti giorni posso restituire un prodotto nuovo?"
    },
    {
      "role": "assistant",
      "content": "Entro 30 giorni."
    },
    {
      "role": "user",
      "content": "E se fosse ricondizionato?"
    }
  ]
}
```

![](assets/it/chapter-01/figure-02.png)

Figura 2. La cronologia cresce a ogni chiamata. U = user, A = assistant. Al turno 3 la domanda riguarda 20 giorni dalla consegna.

FOUNDATIONS / CONCETTO CHIAVE

## 04 Persistenza, Context Window e gestione

La cronologia completa può essere conservata in IRIS come tabella ConversationMessage. La richiesta non deve necessariamente contenerla tutta. Salva content integralmente, incluso il JSON dei blocchi.

| ConversationID | MessageID | Role | Content |
| --- | --- | --- | --- |
| CHAT001 | 1 | user | Posso restituire le cuffie? |
| CHAT001 | 2 | assistant | Entro 30 giorni... |
| CHAT001 | 3 | user | E se ricondizionate? |
| CHAT001 | 4 | assistant | Entro 14 giorni. |

```
history.append(user_message)
response = call_claude(messages=history)
history.append({"role": "assistant",
                "content": response.content})
save_to_database(history)
```

Pseudocodice: serializza gli oggetti SDK nel formato persistente appropriato. Non salvare solo response.content\[0\].text: perderesti tool\_use e altri blocchi.

| Concetto | Problema risolto |
| --- | --- |
| Conversation History | Conservazione degli scambi. |
| Context Window | Capacità di elaborare input e generazione, secondo il modello. |
| Context Management | Selezione di messaggi, documenti, tool, risultati e stato. |
| Prompt Caching | Riutilizzo dell’elaborazione di input ripetuto. |

![](assets/it/chapter-01/figure-03.png)

Figura 3. Il contesto contiene solo messaggi rilevanti e spazio di generazione; conservare la storia non equivale a inviarla.

DA RICORDARE · Non tagliare a metà una coppia tool\_use / tool\_result; conserva anche ID, autorizzazioni e risultati verificati.

FOUNDATIONS / CONCETTO CHIAVE

## 05 Summary manuale: scrittura e invio

Con 200 messaggi, il backend può riassumere i primi 180 in una chiamata separata. Il summary è normale testo: non esiste un campo summary obbligatorio per la gestione manuale.

```
{
  "model": "MODEL_ID",
  "max_tokens": 1500,
  "system": "Riassumi la conversazione. Conserva ID, date, vincoli, decisioni e questioni 
aperte. Non inventare.",
  "messages": [
    {
      "role": "user",
      "content": "Conversazione da riassumere:\nUser: Ho acquistato cuffie ricondizionate.
\nAssistant: Numero ordine?\nUser: ORD-4281.\n..."
    }
  ]
}
```

## Output del summarizer

```
Cuffie ricondizionate, ORD-4281, consegna 10/11/2026. Termine reso 14 giorni. Nessun rimborso 
autorizzato.
```

## Chiamata successiva con il summary

```
{
  "model": "MODEL_ID",
  "max_tokens": 1024,
  "system": "Sei un assistente clienti. Non inventare informazioni.",
  "messages": [
    {
      "role": "user",
      "content": "<conversation_summary>Cuffie ricondizionate, ORD-4281, consegna 10/11/2026. 
Termine reso 14 giorni. Nessun rimborso autorizzato.</conversation_summary>"
    },
    {
      "role": "user",
      "content": "Posso richiedere un’eccezione?"
    },
    {
      "role": "assistant",
      "content": "Puoi richiedere una valutazione straordinaria."
    },
    {
      "role": "user",
      "content": "Quanto tempo ci vuole?"
    }
  ]
}
```

I tag XML sono semplici delimitatori semantici, non un campo API né una barriera di sicurezza. Messaggi user consecutivi vengono combinati nel turno. Non trasformare contenuti non attendibili in istruzioni system.

Posizione alternativa: inserisci il summary in un blocco del primo messaggio conservato. Inserirlo in system è tecnicamente possibile, ma mescola dati e istruzioni e può invalidare la cache del sistema. Preferisci messages con delimitatori e istruzioni di autorità separate.

APPROFONDIMENTO / OLTRE IL NUCLEO FOUNDATIONS

## 06 Compaction e stato strutturato

Separa Full History, Summary, Recent Messages e Application State. Il summary può perdere dettagli o sbagliare; gli identificativi e le autorizzazioni devono provenire dallo stato verificato, non da una ricostruzione del modello.

```
{
  "order_id": "ORD-4281",
  "delivery_date": "2026-11-10",
  "policy_version": "3.2",
  "refund_authorized": false
}
```

![](assets/it/chapter-01/figure-04.png)

Figura 4. Esempio indicativo: 90k token diventano un summary da 2k; 10k restano intatti. Non esiste una soglia universale. Le larghezze sono schematiche.

## Alternative native, non indispensabili al capitolo

Compaction on demand (beta): chiedi al provider una sintesi e reinvia il blocco firmato in un messaggio assistant iniziale. Il seguente frammento usa il beta header compact-2026-09-04 su entrambe le chiamate. \[2\]

```
# Request fragment
{"compaction": {"type": "summarize"}}
# Response block (illustrative, not a real signature)
{"type": "compaction", "content": "Summary...",
 "signature": "..."}
# Next messages
[{"role": "assistant", "content": [signed_block]},
 {"role": "user", "content": new_question}]
```

È disponibile anche la compaction a soglia (context\_management.edits con strategia compact\_20260112). Conserva i blocchi restituiti come richiesto, non alterare firme o thinking; verifica compatibilità e beta.

Message Threads (beta) rappresenta un’altra eccezione al modello stateless: thread.type=create conserva lo stato server-side; thread.type=continue con previous\_message\_id invia solo il nuovo turno, omettendo system e tools iniziali. Non è Prompt Caching; verifica disponibilità e retention. \[3\]

FOUNDATIONS / CONCETTO CHIAVE

## 07 Prompt Caching: il modello mentale

Il costo di un LLM non riguarda solo i token in output. Prima di generare, il modello elabora il prompt (prefill) e costruisce rappresentazioni intermedie, incluse le chiavi e i valori dell’attention (KV cache). Il decoding produce poi nuovi token.

![](assets/it/chapter-01/figure-05.png)

Figura 5. Prompt Caching riutilizza il lavoro del prefisso, non la risposta finale.

Il servizio riconosce prefissi identici che sono già stati elaborati. Il backend invia comunque il contenuto: non riceve un cache\_id da sostituire al documento. I token cached occupano ancora spazio nella Context Window. \[4\]

| Tipo di cache | Oggetto riutilizzato |
| --- | --- |
| REST Response Cache | Risposta finale già calcolata. |
| Application Document Cache | File o dati recuperati. |
| Prompt Caching | Elaborazione interna di un prefisso. |

## Scenario HL7: tre richieste sullo stesso manuale

Documento di 20.000 token. Tre domande indipendenti: OBR.21, ORC.2 e gestione di MDM^T02. Senza cache l’elaborazione del documento si ripete tre volte; con cache hit dopo la prima richiesta può essere riutilizzata.

![](assets/it/chapter-01/figure-06.png)

Figura 6. 60k token logici del documento in entrambi i casi; il costo e l’elaborazione cambiano.

DA RICORDARE · Prompt Caching non è memoria, RAG, Files API o response caching.

FOUNDATIONS / CONCETTO CHIAVE

## 08 Prompt Caching: richieste Python e usage

## Senza cache

```
from anthropic import Anthropic
client = Anthropic()
with open("manuale_hl7.txt", encoding="utf-8") as f:
    document = f.read()
response = client.messages.create(
    model="MODEL_ID", max_tokens=1024,
    system="Rispondi usando il manuale:\n" + document,
    messages=[{"role": "user", "content": "Come si usa OBR.21?"}]
)
```

## Con breakpoint esplicito

```
response = client.messages.create(
    model="MODEL_ID", max_tokens=1024,
    system=[{"type": "text",
             "text": "Rispondi usando il manuale:\n" + document,
             "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Come si usa OBR.21?"}]
)
print(response.usage.model_dump_json())
```

Ripeti la seconda chiamata cambiando solo la domanda, ad esempio ORC.2. Controlla usage: non basta aver impostato cache\_control. \[4\]

| usage | R1: write | R2: hit |
| --- | --- | --- |
| input_tokens | 15 | 18 |
| cache_creation_input_tokens | 20,000 | 0 |
| cache_read_input_tokens | 0 | 20,000 |
| output_tokens | 250 | 300 |
| Input totale | 20,015 | 20,018 |

```
total_input = (usage.input_tokens
               + usage.cache_creation_input_tokens
               + usage.cache_read_input_tokens)
```

I valori sono ipotetici. I token di lettura non scompaiono dal contesto; vengono conteggiati e fatturati secondo la categoria.

FOUNDATIONS / CONCETTO CHIAVE

## 09 Prefissi e breakpoint: progettazione

La cache è cumulativa, non indipendente per blocco. L’ordine logico è tools → system → messages. Un breakpoint include tutto ciò che lo precede, più il blocco su cui è definito. \[4\]

![](assets/it/chapter-01/figure-07.png)

Figura 7. Il prefisso stabile è prima della domanda variabile. BP indica il cache breakpoint.

## Sbagliato: timestamp prima del documento

```
system_prompt = f"{datetime.now()}\n{instructions}\n{document}"
```

![](assets/it/chapter-01/figure-08.png)

Figura 8. Il timestamp differente rompe il prefisso comune.

## Corretto: dati dinamici dopo il breakpoint

```
system = [
    {"type": "text", "text": instructions},
    {"type": "text", "text": document,
     "cache_control": {"type": "ephemeral"}}
]
messages = [{"role": "user", "content":
             f"{datetime.now()}\n{user_question}"}]
```

![](assets/it/chapter-01/figure-09.png)

Figura 9. Il prefisso rimane identico, la parte dinamica cambia.

DA RICORDARE · Prima i contenuti stabili, poi quelli variabili. Mantieni anche ordine e serializzazione coerenti.

APPROFONDIMENTO / OLTRE IL NUCLEO FOUNDATIONS

## 10 Più breakpoint e cache automatica

Se tool, istruzioni e documentazione cambiano con frequenze diverse (mese, settimana, giorno), puoi creare breakpoint separati. Esempio: uno dopo le istruzioni, uno dopo il documento.

```
system = [
    {"type": "text", "text": general_instructions,
     "cache_control": {"type": "ephemeral"}},
    {"type": "text", "text": technical_documentation,
     "cache_control": {"type": "ephemeral"}}
]
```

![](assets/it/chapter-01/figure-10.png)

Figura 10. Verde = riutilizzato, azzurro = da elaborare, grigio = input variabile. Senza breakpoint dopo tools, non è garantito un hit separato sui tool.

## Automatic Caching: esempio chat

```
history = []
def chat(question):
    history.append({"role": "user", "content": question})
    response = client.messages.create(
        model="MODEL_ID", max_tokens=1024,
        system=system_prompt, messages=history,
        cache_control={"type": "ephemeral"}
    )
    history.append({"role": "assistant", "content": response.content})
    return response
```

Il breakpoint automatico avanza verso l’ultimo blocco cacheable mentre cresce la cronologia. Usare solo con configurazioni compatibili. Il codice è per chat senza client tools; il Tool Use Loop richiede gestione aggiuntiva. \[4\]

| Scenario | Strategia |
| --- | --- |
| Chat o agent loop crescente | Automatic Caching, se compatibile |
| Documento e query indipendenti | Breakpoint esplicito sul documento |
| Componenti con frequenze diverse | Più breakpoint o approccio misto |

FOUNDATIONS / CONCETTO CHIAVE

## 11 Cache multi-turn, TTL e diagnostica

![](assets/it/chapter-01/figure-11.png)

Figura 11. Verde: lettura cache; azzurro: estensione della cache. La risposta A1 è input cacheable solo dalla richiesta successiva.

TTL predefinito 5 minuti; 1 ora con ttl: "1h". La lettura rinnova la durata della cache. I tempi dipendono dalle richieste e dal provider. Se mescoli TTL, metti quello più lungo prima di quello breve. \[4\]

```
{"cache_control": {"type": "ephemeral"}}
{"cache_control": {"type": "ephemeral", "ttl": "1h"}}
```

| Ora | Evento | Scadenza esemplificativa |
| --- | --- | --- |
| 08:00 | Write | 08:05 |
| 08:03 | Hit / refresh | 08:08 |
| 08:07 | Hit / refresh | 08:12 |
| 08:14 | Miss / write | 08:19 |

## Perché la cache può non funzionare?

Prefisso modificato (timestamp, summary, tool o documenti), TTL scaduto, dimensione inferiore alla soglia minima del modello, richieste parallele prima che la cache sia disponibile, cambi di configurazione o breakpoint posizionato male. Controlla anche tool\_choice e immagini.

Il lookback cerca fino a 20 posizioni di blocco per breakpoint; sono disponibili fino a quattro breakpoint, incluso l’eventuale automatico. I dettagli dei conteggi (ad es. blocchi tool consecutivi) e le soglie dipendono dalla piattaforma. \[4\]

FOUNDATIONS / CONCETTO CHIAVE

## 12 Economia del Prompt Caching

La scrittura ha generalmente un sovrapprezzo rispetto all’input normale, mentre la lettura costa meno. Per valutare la cache devi conoscere il traffico e la frequenza dei cache hit, non soltanto il prezzo per token.

| Operazione | Moltiplicatore illustrativo |
| --- | --- |
| Input | 1× |
| Cache write 5m | 1.25× |
| Cache write 1h | 2× |
| Cache read | 0.1× |

Esempio standard: 20.000 token stabili, dieci richieste, prezzo input ipotetico $3/MTok. Prima scrittura e nove hit, nessuna scadenza.

```
base = 20000 * 3 / 1000000      # $0.06
without = base * 10             # $0.600
with_5m = base * (1.25 + 9*0.1) # $0.129
with_1h = base * (2 + 9*0.1)   # $0.174
saving_5m = 1 - with_5m/without # 78.5%
```

![](assets/it/chapter-01/figure-12.png)

Figura 12. Esempio statico: 78,5% di risparmio a 5m, 71% a 1h.

Con una sola richiesta il caching può costare di più. Le tariffe effettive dipendono dal modello: alcuni modelli recenti applicano letture inferiori a 0,1×. Controlla il pricing ufficiale \[5\]. L’esempio esclude query variabili, output, thinking e costi delle richieste di summarization.

FOUNDATIONS / CONCETTO CHIAVE

## 13 Summary, caching, RAG e Files API

![](assets/it/chapter-01/figure-13.png)

Figura 13. Breakpoint esplicito sul documento e automatico in fondo. Quando il summary cambia, il primo può restare valido. Le larghezze sono illustrative.

```
response = client.messages.create(
    model="MODEL_ID", max_tokens=2048, tools=tools,
    system=[{"type": "text", "text": instructions},
            {"type": "text", "text": documentation,
             "cache_control": {"type": "ephemeral"}}],
    cache_control={"type": "ephemeral"},
    messages=[{"role": "user", "content":
               f"<conversation_summary>{summary}</conversation_summary>"},
              *recent_messages,
              {"role": "user", "content": new_question}]
)
```

| Tecnica | Riduce contesto? | Riusa calcolo? | Riduce upload? |
| --- | --- | --- | --- |
| Summary | Sì | Indiretto | No |
| Prompt Caching | No | Sì | No |
| RAG | Sì (selezione) | Indiretto | Possibile |
| Files API | No, da sola | No, da sola | Sì |

RAG recupera solo le evidenze rilevanti; Files API riusa un ID invece di reinviare i byte del file, senza implicare risparmio di token. Per una knowledge base grande, unisci RAG per i documenti, caching per istruzioni e tool stabili, summary per la conversazione.

DA RICORDARE · Summary cambia la quantità di contesto. Caching cambia il costo di elaborare lo stesso contesto.

FOUNDATIONS / CONCETTO CHIAVE

## 14 La risposta: Message e Content Blocks

```
{
  "id": "msg_001",
  "type": "message",
  "role": "assistant",
  "content": [
    {
      "type": "text",
      "text": "Puoi restituire il prodotto entro 14 giorni."
    }
  ],
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 350,
    "output_tokens": 25
  }
}
```

content non è necessariamente una stringa. Ogni blocco ha un type, e più tipi possono convivere nella stessa risposta. L’id del messaggio non è l’id della chiamata a uno strumento.

| Tipo | Funzione |
| --- | --- |
| text | Testo generato (anche JSON serializzato). |
| tool_use | Richiesta di un client tool. |
| tool_result | Risultato inviato dall’applicazione in un messaggio user. |
| thinking / redacted_thinking | Blocchi relativi al thinking, quando previsti. |
| server_tool_use | Chiamata eseguita sul runtime del provider. |

```
# Fragile if the first block is not text:
print(response.content[0].text)

# Pseudocode: inspect the block type
for block in response.content:
    if block.type == "text":
        show_text(block.text)
    elif block.type == "tool_use":
        handle_tool_request(block)
```

DA RICORDARE · Conserva i blocchi originali; non ridurre tutto al testo visibile. Thinking e firme richiesti vanno reinviati senza alterazioni.

FOUNDATIONS / CONCETTO CHIAVE

## 15 Budget, Context Window e Stop Reason

max\_tokens è un tetto della generazione, non un target. Può includere thinking nei modelli e nelle modalità pertinenti. La Context Window è distinta e soggetta alle regole del modello: aumentare max\_tokens non aumenta la capacità.

![](assets/it/chapter-01/figure-14.png)

Figura 14. 120k + 16k = 136k; 64k residui. Se input=190k e output=16k, il budget pianificato supera 200k. Non è una promessa sulle regole di validazione reali.

| stop_reason | Significato / azione |
| --- | --- |
| end_turn | Turno concluso; valida ancora il contenuto. |
| max_tokens | Budget raggiunto; controlla troncamento e recupera. |
| tool_use | Client tool richiesto; prosegui il loop. |
| stop_sequence | Sequenza configurata incontrata; controlla che fosse voluta. |

Quattro casi fondamentali del corso, non elenco esaustivo. Altri valori possono dipendere dalla versione, ad esempio refusal, pause\_turn o compaction. Gestisci anche i valori sconosciuti.

```
# Truncated generated text
{"orders": [
  {"id": "ORD-001", "amount": 49},
  {"id": "ORD-002", "amount":
# stop_reason: max_tokens
```

Se una lista è troncata, controlla prima il budget e lo stop\_reason; aumenta il budget o suddividi il lavoro. end\_turn con “rimborso 100 EUR” non prova che l’importo sia corretto, autorizzato o pagato.

DA RICORDARE · Fine della generazione ≠ successo del processo applicativo.

FOUNDATIONS / CONCETTO CHIAVE

## 16 Temperature e Softmax

La temperatura è un concetto del corso; la derivazione Softmax e le curve numeriche sono approfondimenti, non priorità di memorizzazione per l’esame.

Temperature controlla il campionamento, non la verità. Il modello produce logits zᵢ per i token candidati. Softmax li converte in probabilità; la temperatura T divide i logits prima dell’esponenziale.

Softmax: Pᵢ = exp(zᵢ / T) / Σⱼ exp(zⱼ / T). Per T=1 si ottiene la Softmax usuale; per T→0 la distribuzione si concentra sui massimi (il caso T=0 è un limite, non una divisione per zero).

![](assets/it/chapter-01/figure-15.png)

Figura 15. Distribuzioni calcolate con Softmax su quattro logits ipotetici.

| Token ipotetico | Logit | T=1 | T=0.5 | T=0.1 |
| --- | --- | --- | --- | --- |
| Reso | 3 | 50.89% | 69.64% | 99.33% |
| Rimborso | 2.5 | 30.87% | 25.62% | 0.67% |
| Reclamo | 1.5 | 11.36% | 3.47% | 0.00% |
| Altro | 1 | 6.89% | 1.28% | 0.00% |

```
# Historical request: compatible model and API version only
{"model": "claude-sonnet-4-6", "max_tokens": 1024,
 "temperature": 0.2,
 "messages": [{"role": "user", "content": "Classifica il ticket."}]}
```

Storicamente Anthropic esponeva temperature 0–1. Bassa: estrazione/classificazione più consistente; alta: brainstorming più vario. Non garantisce determinismo assoluto né accuratezza. Un importo errato può diventare più ripetibile.

Aggiornamento \[6\]: temperature, top\_p e top\_k rimossi con API 2026-10-21; già non regolabili su Claude 4.7+ e Mythos Preview. Con API precedenti, valori non default su tali modelli possono causare errore 400. La matematica è utile, non la memorizzazione di vecchi parametri.

FOUNDATIONS / CONCETTO CHIAVE

## 17 Tool Use: dichiarazione e chiamata

Tool Use è la capacità di richiedere un’operazione, non un protocollo di integrazione. Puoi usare normali funzioni Python, REST API, SQL oppure MCP. Il modello riceve solo il contratto, non il codice eseguibile. \[7\]

```
def get_order(order_id):
    return database.get_order(order_id)

{
  "model": "MODEL_ID",
  "max_tokens": 1024,
  "tools": [
    {
      "name": "get_order",
      "description": "Recupera le informazioni di un ordine.",
      "input_schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          }
        },
        "required": [
          "order_id"
        ]
      }
    }
  ],
  "tool_choice": {
    "type": "auto"
  },
  "messages": [
    {
      "role": "user",
      "content": "A che punto è il mio ordine ORD-4281?"
    }
  ]
}
```

## Risposta con due blocchi

```
{
  "role": "assistant",
  "content": [
    {
      "type": "text",
      "text": "Verifico lo stato del tuo ordine."
    },
    {
      "type": "tool_use",
      "id": "toolu_001",
      "name": "get_order",
      "input": {
        "order_id": "ORD-4281"
      }
    }
  ],
  "stop_reason": "tool_use"
}
```

Claude può richiedere uno o più tool. Il backend deve iterare su tutti i blocchi e validare l’identità dell’utente, il nome del tool, gli argomenti e le autorizzazioni prima di eseguire.

FOUNDATIONS / CONCETTO CHIAVE

## 18 Tool Use Loop: esecuzione e risultati

Il backend invoca get\_order("ORD-4281") e ottiene dal database status=delivered e delivery\_date=2026-11- 10. Il risultato deve essere legato all’ID della chiamata Claude, non inserito come semplice testo assistant.

```
[
  {
    "role": "user",
    "content": "A che punto è ORD-4281?"
  },
  {
    "role": "assistant",
    "content": [
      {
        "type": "text",
        "text": "Verifico lo stato del tuo ordine."
      },
      {
        "type": "tool_use",
        "id": "toolu_001",
        "name": "get_order",
        "input": {
          "order_id": "ORD-4281"
        }
      }
    ]
  },
  {
    "role": "user",
    "content": [
      {
        "type": "tool_result",
        "tool_use_id": "toolu_001",
        "content": "{\"status\":\"delivered\",\"delivery_date\":\"2026-11-10\"}"
      }
    ]
  }
]
```

![](assets/it/chapter-01/figure-16.png)

Figura 16. Prima metà del loop: la chiamata è una proposta, l’esecuzione avviene nel runtime.

![](assets/it/chapter-01/figure-17.png)

Figura 17. Seconda metà: il backend richiama Claude con la cronologia aggiornata.

tool\_result è un blocco di un messaggio user anche se lo crea il backend. Associa ogni risultato al relativo tool\_use\_id; se ci sono più chiamate, restituisci tutti i risultati nel follow-up previsto. Usa is\_error: true in caso di fallimento, non fingere successo. Conserva gli schemi necessari e applica un limite al loop.

DA RICORDARE · Il modello non esegue materialmente una funzione client. Il runtime deve autorizzarla, invocarla e restituire l’osservazione.

FOUNDATIONS / CONCETTO CHIAVE

## 19 MCP, Harness e catalogo dei tool

MCP è un protocollo di integrazione separato dalla Messages API. Nel caso di un MCP client personalizzato, la Harness (host) scopre i tool dei server, ne adatta i contratti e inoltra le richieste autorizzate. Un MCP Server implementa l’accesso al servizio, ad esempio IRIS.

![](assets/it/chapter-01/figure-18.png)

Figura 18. Percorso di esecuzione. Il ritorno percorre lo stesso cammino: risultato MCP → tool\_result Messages API.

## Discovery e invocazione MCP (frammenti JSON-RPC)

```
{"jsonrpc":"2.0", "id":1, "method":"tools/list"}
{"jsonrpc":"2.0", "id":2, "method":"tools/call",
 "params":{"name":"get_order",
           "arguments":{"order_id":"ORD-4281"}}}

{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "Ordine consegnato il 10 novembre."
      }
    ]
  }
}

{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_001",
      "content": "Ordine consegnato il 10 novembre."
    }
  ]
}
```

Gli ID MCP (2) e Claude (toolu\_001) appartengono a protocolli diversi. Nella pratica la sessione MCP va inizializzata, con autenticazione e controlli di accesso; gli esempi isolano i messaggi essenziali.

| Tipo di tool | Chi esegue |
| --- | --- |
| Python / REST | Backend |
| MCP custom | Harness + MCP Server |
| Claude Code MCP | Harness Claude Code + server |
| Server Web Search | Runtime Anthropic |
| Managed MCP Connector | Runtime Anthropic + server remoto |

Il MCP Connector è un’alternativa gestita al client custom (vedi \[8\]); non significa che il modello stesso apra socket o esegua codice.

APPROFONDIMENTO / OLTRE IL NUCLEO FOUNDATIONS

## 20 Esposizione dinamica e autorizzazioni

La Harness invia nell’array tools i contratti di tutti gli strumenti che vuole rendere disponibili in quella chiamata. Può ottenerli da cataloghi MCP (tools/list) o definirli nel codice. Non è obbligatorio esporre tutti gli strumenti registrati.

```
{
  "model": "MODEL_ID", "max_tokens": 1024,
  "tools": [
    {"name": "get_order", "description": "Read an order",
     "input_schema": {"type":"object", "properties":{
       "order_id":{"type":"string"}}, "required":["order_id"]}},
    {"name": "get_customer", "description": "Read a customer",
     "input_schema": {"type":"object", "properties":{
       "customer_id":{"type":"string"}}, "required":["customer_id"]}},
    {"name": "cancel_order", "description": "Cancel an order",
     "input_schema": {"type":"object", "properties":{
       "order_id":{"type":"string"}}, "required":["order_id"]}}
  ],
  "tool_choice": {"type":"auto"},
  "messages": [{"role":"user","content":"Status of ORD-123?"}]
}
```

Risposta attesa: tool\_use con name=get\_order e input={"order\_id":"ORD-123"}. Con auto la scelta non è forzata.

| Tool | Cliente | Operatore | Admin |
| --- | --- | --- | --- |
| get_order | ✓ | ✓ | ✓ |
| get_customer | ✓ | ✓ | ✓ |
| cancel_order | — | ✓ | ✓ |
| approve_refund | — | ✓ | ✓ |
| execute_sql | — | — | ✓ |
| update_policy | — | — | ✓ |

Meno tool = potenzialmente meno token, ambiguità e superficie di rischio; non sostituisce le autorizzazioni per risorsa. Gli schemi consumano input tokens e, nel flusso standard stateless, si reinviano. Modificarli può rompere il prefisso cached: cerca un compromesso tra selezione e stabilità.

FOUNDATIONS / CONCETTO CHIAVE

## 21 Streaming: reattività e integrità

Streaming restituisce progressivamente la risposta, utilizzando Server-Sent Events (SSE). Riduce il tempo percepito prima del primo testo, non necessariamente la durata totale dell’inferenza. \[9\]

![](assets/it/chapter-01/figure-19.png)

Figura 19. I tempi sono illustrativi; la fine è a 6s in entrambi i casi.

## Esempio SDK Python

```
with client.messages.stream(
    model="MODEL_ID", max_tokens=1024,
    messages=[{"role": "user", "content": "Stato del mio ordine?"}]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    message = stream.get_final_message()
# Validate the complete message before saving/committing it.
```

text\_stream inoltra il testo; l’SDK può ricostruire il messaggio completo. Se cade la connessione dopo “Il tuo rimborso è stato...”, il testo parziale è un’anteprima, non un esito valido. Un’azione esterna potrebbe richiedere una verifica indipendente.

![](assets/it/chapter-01/figure-20.png)

Figura 20. Il frontend può mostrare testo durante il buffer; solo il risultato verificato alimenta la logica a valle.

DA RICORDARE · Non confondere il completamento dello stream con il successo di una operazione. Controlla stop\_reason, struttura e stato reale.

FOUNDATIONS / CONCETTO CHIAVE

## 22 Blocks e Delta: sequenza SSE completa

Content Block = unità logica. Delta = aggiornamento incrementale durante il trasporto. Un delta può contenere più caratteri o token e non coincide necessariamente con un token. index identifica il blocco da aggiornare.

```
event: message_start
data: {"type":"message_start","message":{"role":"assistant","content":[]}}

event: content_block_start
data: {"type":"content_block_start","index":0,"content_block":{"type":"text","text":""}}

event: content_block_delta
data: {"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"Controllo "}}

event: content_block_delta
data: {"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"il tuo 
ordine."}}

event: content_block_stop
data: {"type":"content_block_stop","index":0}

event: content_block_start
data: {"type":"content_block_start","index":1,"content_block":
{"type":"tool_use","id":"toolu_001","name":"get_order","input":{}}}

event: content_block_delta
data: {"type":"content_block_delta","index":1,"delta":
{"type":"input_json_delta","partial_json":"{\"order_id\":"}}

event: content_block_delta
data: {"type":"content_block_delta","index":1,"delta":
{"type":"input_json_delta","partial_json":"\"ORD-4281\"}"}}

event: content_block_stop
data: {"type":"content_block_stop","index":1}

event: message_delta
data: {"type":"message_delta","delta":{"stop_reason":"tool_use","stop_sequence":null},"usage":
{"output_tokens":35}}

event: message_stop
data: {"type":"message_stop"}
```

Estratto didattico SSE: alcuni metadati sono omessi. Oltre agli eventi mostrati, possono arrivare ping, error o tipi futuri. message\_delta aggiorna metadati del messaggio; content\_block\_delta aggiorna un blocco. \[9\]

FOUNDATIONS / CONCETTO CHIAVE

## 23 Ricostruzione dello stream e fine-grained

| Evento | Block 0 (text) | Block 1 (tool_use) |
| --- | --- | --- |
| message_start | — | — |
| block_start 0 | "" | — |
| text_delta 0 | Controllo | — |
| text_delta 0 | Controllo il tuo ordine. | — |
| block_stop 0 | Completo | — |
| block_start 1 | Completo | input: {} |
| input_json_delta 1 | Completo | {"order_id": |
| input_json_delta 1 | Completo | {"order_id":"ORD-4281"} |
| block_stop 1 | Completo | Argomenti completi |
| message_delta / stop | stop_reason = tool_use | Message completo |

Figura 21. Snapshot statici della simulazione SSE: i frammenti di un input\_json\_delta si concatenano prima del parsing.

## Standard Tool Streaming vs Fine-Grained

Nel normale streaming degli argomenti, il provider può attendere un valore completo prima di emetterne i frammenti. Fine-Grained Tool Streaming inoltra i frammenti più presto, senza buffering e validazione JSON lato server. \[10\]

Esempio: write\_file(path, content) deve ricevere un programma Python di 1.000 righe. Senza streaming gli argomenti arrivano a risposta completa; con standard streaming il grande campo content può ritardare la ricezione; con fine-grained i primi frammenti arrivano durante la generazione.

![](assets/it/chapter-01/figure-22.png)

Figura 22. Tempi ipotetici. Entrambe le modalità usano input\_json\_delta; cambia quando i frammenti vengono inviati.

DA RICORDARE · Fine-grained è utile per grandi payload, non è necessario per una semplice get\_order.

APPROFONDIMENTO / OLTRE IL NUCLEO FOUNDATIONS

## 24 Fine-Grained Tool Streaming: configurazione

Per un tool personalizzato, il campo eager\_input\_streaming: true abilita la modalità granulare quando la richiesta usa stream: true. I vecchi header o helper dei notebook non sono necessariamente la firma corrente. \[10\]

```
{
  "model": "MODEL_ID",
  "max_tokens": 8192,
  "stream": true,
  "tools": [
    {
      "name": "write_file",
      "description": "Scrive un file",
      "eager_input_streaming": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "path": {
            "type": "string"
          },
          "content": {
            "type": "string"
          }
        },
        "required": [
          "path",
          "content"
        ]
      }
    }
  ],
  "messages": [
    {
      "role": "user",
      "content": "Genera un programma Python e salvalo in main.py"
    }
  ]
}
```

## Frammento incompleto ricevuto

```
{"path":"main.py","content":"import os\n
```

Con max\_tokens o disconnessione può non arrivare mai il resto del JSON. Non eseguire scritture irreversibili prima della validazione. Puoi accumulare in un buffer o un file temporaneo, poi controllare completezza, parsing, schema, permessi, path e regole applicative.

![](assets/it/chapter-01/figure-23.png)

Figura 23. Non eseguire un tool sulla base di frammenti non completi.

FOUNDATIONS / CONCETTO CHIAVE

## 25 Structured Outputs: tre livelli di qualità

Un estrattore deve trasformare un messaggio in dati utilizzabili dal software, non in una risposta discorsiva. Input di esempio: «Vorrei un rimborso di 49,90 euro per ORD-4281».

```
{
  "order_id": "ORD-4281",
  "request_type": "refund",
  "amount": 49.9,
  "currency": "EUR"
}
```

| Livello | Controllo | Esempio di errore |
| --- | --- | --- |
| Presentation | Solo dati, senza preambolo o Markdown. | Ecco il JSON: { ... } |
| Syntax & schema | JSON analizzabile, tipi e struttura. | "amount": "49.90" |
| Semantics | Valori sostenuti dalla fonte. | "amount": 200.00 |

Figura 24. I tre controlli sono indipendenti: un output con schema valido può essere semanticamente errato.

## Tre risposte sbagliate, per motivi diversi

```
Certamente! Ecco il JSON richiesto:
{"order_id":"ORD-4281","amount":49.90}
Spero di esserti stato utile!

{"order_id":"ORD-4281","amount":"49.90"}
{"order_id":"ORD-4281","amount":200.00}
```

json.loads fallisce sul primo testo completo. Il secondo oggetto si analizza ma viola il tipo numerico. Il terzo passa lo schema ma non corrisponde alla fonte. La validazione semantica può richiedere confronto con documento, database o regole deterministiche.

DA RICORDARE · Conformità allo schema ≠ correttezza dei valori ≠ autorizzazione.

FOUNDATIONS / CONCETTO CHIAVE

## 26 Prompt, Assistant Prefilling e Stop Sequences

## Tecnica base: istruzioni nel prompt

```
Estrai l'identificativo dell'ordine e l'importo.
Restituisci solo un oggetto JSON, senza Markdown.
Se l'importo manca, restituisci null.
```

Queste istruzioni aiutano, ma non costituiscono una garanzia strutturale. La tecnica storica di Assistant Prefilling invece inizia la risposta con testo già fornito, nel messaggio assistant finale.

```
{
  "model": "COMPATIBLE_LEGACY_MODEL",
  "max_tokens": 1024,
  "messages": [
    {
      "role": "user",
      "content": "Estrai i dati in JSON."
    },
    {
      "role": "assistant",
      "content": "{"
    }
  ],
  "stop_sequences": [
    "</json>"
  ]
}
```

Istruisci il modello a terminare il JSON con \</json\> se vuoi usare quella sequenza. Claude genera la continuazione; la sequenza di arresto non viene restituita nel testo.

![](assets/it/chapter-01/figure-25.png)

Figura 25. Azzurro: prefill fornito; verde: testo generato; arancio: stop sequence esclusa dal testo restituito.

```
prefill = "{"
generated_text = '"order_id":"ORD-4281","amount":49.90}'
full_output = prefill + generated_text
data = json.loads(full_output)
```

Non usare stop sequence che potrebbe apparire nei dati (ad esempio una parentesi di chiusura in un oggetto annidato). Il prefill e la stop sequence non garantiscono uno schema né dati veri.

Aggiornamento \[1\]: Prefilling è accettato da Claude 4.5 e precedenti ancora disponibili sulla piattaforma, non dai successivi. Non combinarlo con JSON Outputs; alcune modalità thinking vengono disabilitate o non sono compatibili. Per lo sviluppo attuale preferisci il meccanismo nativo.

FOUNDATIONS / CONCETTO CHIAVE

## 27 JSON Outputs: schema e constrained decoding

La funzionalità nativa JSON Outputs vincola la struttura del blocco testuale finale mediante output\_config.format. La proprietà schema contiene un JSON Schema supportato, non uno schema arbitrario. \[11\]

```
{
  "model": "MODEL_ID",
  "max_tokens": 1024,
  "messages": [
    {
      "role": "user",
      "content": "Estrai ordine e importo: rimborso di 49 euro per ORD-4281."
    }
  ],
  "output_config": {
    "format": {
      "type": "json_schema",
      "schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          },
          "amount": {
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "order_id",
          "amount"
        ],
        "additionalProperties": false
      }
    }
  }
}

{"type":"text","text":"{\"order_id\":\"ORD-4281\",\"amount\":49}"}
# Pseudocode: read the appropriate completed text block
text = next(b.text for b in response.content if b.type == "text")
data = json.loads(text)
```

| Dopo {"amount": ... | Ammesso dallo schema? |
| --- | --- |
| 49.90 | ✓ |
| null | ✓ |
| 0 | ✓ |
| "unknown" | — |
| true | — |
| "49.90" | — |

Figura 26. Constrained decoding: continuazioni compatibili con number oppure null. Schema valido non implica importo vero.

Il provider vincola la generazione con una grammatica. Gestisci comunque max\_tokens, refusal, eventuali limiti di schema e controlli semantici.

FOUNDATIONS / CONCETTO CHIAVE

## 28 Strict Tool Use e JSON Schema

Strict Tool Use non si attiva con required: si attiva con strict: true nella definizione del singolo tool. input\_schema descrive la struttura degli argomenti. JSON Outputs usa lo stesso concetto di schema, ma per il testo finale. \[12\]

```
{
  "tools": [
    {
      "name": "request_refund",
      "description": "Invia una richiesta di rimborso",
      "strict": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          },
          "amount": {
            "type": "number"
          }
        },
        "required": [
          "order_id",
          "amount"
        ],
        "additionalProperties": false
      }
    }
  ]
}

{
  "type": "tool_use",
  "id": "toolu_001",
  "name": "request_refund",
  "input": {
    "order_id": "ORD-4281",
    "amount": 49
  }
}
```

![](assets/it/chapter-01/figure-27.png)

Figura 27. Il backend deserializza il testo.

![](assets/it/chapter-01/figure-28.png)

Figura 28. Il backend legge direttamente gli argomenti strutturati, ma deve validarli per il dominio.

| Proprietà | Funzione |
| --- | --- |
| properties | Campi e tipi. |
| required | Presenza obbligatoria. |
| additionalProperties: false | Vieta campi extra. |
| strict: true | Vincolo nativo sugli argomenti. |
| output_config.format | Vincolo nativo sull’output JSON. |

JSON Outputs e Strict Tool Use possono convivere in una richiesta compatibile. Lo schema non autorizza il rimborso; i controlli reali restano nel backend.

FOUNDATIONS / CONCETTO CHIAVE

## 29 Tool Choice e tool di estrazione

tool\_choice è un parametro della Messages API, non di MCP e non dello schema. Sulle configurazioni compatibili controlla se Claude debba richiedere un tool e quale. \[7\]

| tool_choice | Risposta diretta | get_order | extract_refund | request_refund |
| --- | --- | --- | --- | --- |
| auto | ✓ | ✓ | ✓ | ✓ |
| any | — | ✓ | ✓ | ✓ |
| tool: extract_refund | — | — | ✓ | — |
| none | ✓ | — | — | — |

Figura 29. Con auto la scelta è delegata; any impone almeno un tool, tool impone quello specifico, none non permette tool nel turno. Non è un elenco di esecuzioni effettive.

```
"tool_choice": {"type":"auto"}
"tool_choice": {"type":"any"}
"tool_choice": {"type":"tool","name":"extract_refund"}
"tool_choice": {"type":"none"}
```

Tecnica storica: un tool fittizio di estrazione consente di ottenere gli argomenti come dati, senza un’azione esterna. Forzare extract\_refund è una decisione del backend.

```
{
  "model": "COMPATIBLE_MODEL",
  "max_tokens": 1024,
  "messages": [
    {
      "role": "user",
      "content": "Vorrei un rimborso di 49 euro per ORD-4281."
    }
  ],
  "tools": [
    {
      "name": "extract_refund",
      "description": "Estrai i dati della richiesta di rimborso",
      "strict": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          },
          "amount": {
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "order_id",
          "amount"
        ],
        "additionalProperties": false
      }
    }
  ],
  "tool_choice": {
    "type": "tool",
    "name": "extract_refund"
  }
}
```

L’esempio originale del corso usava tool\_choice senza strict; qui aggiungiamo strict come miglioramento moderno. Verifica compatibilità: alcune modalità thinking e modelli recenti non accettano any/tool.

FOUNDATIONS / CONCETTO CHIAVE

## 30 Estrazione, required e dati mancanti

## Risposta extract\_refund e consumo lato backend

```
{
  "content": [
    {
      "type": "tool_use",
      "id": "toolu_002",
      "name": "extract_refund",
      "input": {
        "order_id": "ORD-4281",
        "amount": 49
      }
    }
  ],
  "stop_reason": "tool_use"
}

for block in response.content:
    if block.type == "tool_use" and block.name == "extract_refund":
        data = block.input
        # Validate source and business rules here.
```

Non è necessario implementare extract\_refund se termini l’estrazione leggendo gli argomenti. Se continui la conversazione conservando il tool\_use, restituisci il tool\_result previsto. Per estrazione pura preferisci oggi JSON Outputs, se disponibile.

## Validazione: schema con reason facoltativo

```
{"type":"object", "properties":{
 "order_id":{"type":"string"}, "amount":{"type":"number"},
 "reason":{"type":"string"}},
 "required":["order_id","amount"], "additionalProperties":false}
```

| Oggetto di esempio | Schema | Perché |
| --- | --- | --- |
| {"order_id":"ORD-4281","amount":49} | ✓ | Campi presenti |
| {"order_id":"ORD-4281"} | — | Manca amount |
| {"order_id":"ORD-4281","amount":"49"} | — | Tipo errato |
| {"order_id":"ORD-4281","amount":49,<br>"reason":"Defective"} | ✓ | Campo facoltativo |
| {"order_id":"ORD-4281","amount":49,<br>"currency":"EUR"} | — | Extra non ammesso |
| {"order_id":"ORD-4281","amount":9999} | ✓ | Forse inventato |

Se il cliente dice solo “Mi è stato detto che avrei ricevuto un rimborso”, l’importo deve essere null, non zero o 50. Per questo schema amount deve accettare \["number", "null"\] e il prompt deve chiedere esplicitamente null quando assente. Come in SQL, NULL ≠ 0.

DA RICORDARE · required obbliga la presenza del campo, non obbliga un valore noto; null è consentito solo se lo schema lo permette.

FOUNDATIONS / CONCETTO CHIAVE

## 31 Tool Choice e Strict: controlli indipendenti

Strict controlla la forma degli argomenti; tool\_choice controlla la scelta dello strumento. Non sono due nomi della stessa funzionalità. L’esempio seguente rende get\_order disponibile e vincola l’input, ma lascia Claude libero di non invocarlo.

```
{
  "tools": [
    {
      "name": "get_order",
      "description": "Recupera un ordine",
      "strict": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          }
        },
        "required": [
          "order_id"
        ],
        "additionalProperties": false
      }
    }
  ],
  "tool_choice": {
    "type": "auto"
  }
}
```

| tool_choice | strict | Risultato |
| --- | --- | --- |
| auto | false | Tool facoltativo; conformità non garantita. |
| auto | true | Tool facoltativo; argomenti vincolati. |
| tool | false | Tool obbligatorio; conformità non garantita. |
| tool | true | Tool obbligatorio; argomenti vincolati. |

La tabella assume una configurazione compatibile con Forced Tool Use e una generazione completata. Per any/tool, l’API può rifiutare alcuni modelli o modalità thinking. Non basta scegliere strict per superare una incompatibilità.

## Quale meccanismo scegliere?

| Tecnica | Controlla |
| --- | --- |
| Prompt | Comportamento richiesto, non vincolo. |
| Prefill / stop sequences | Inizio e fine, su modelli compatibili. |
| Forced Tool Use | Selezione del tool. |
| Strict Tool Use | Schema degli argomenti. |
| JSON Outputs | Schema dell’output finale. |
| Backend validation | Verità verificabile, regole, permessi. |

DA RICORDARE · Un tool strict non è necessariamente obbligatorio; un tool obbligatorio non è necessariamente strict. Nessuno dei due concede autorizzazioni.

FOUNDATIONS / CONCETTO CHIAVE

## 32 Scenario integrato: dalla chat al rimborso

Il cliente: «Vorrei restituire le cuffie dell’ordine ORD-4281. Sono ricondizionate. Posso ottenere un rimborso?» Il backend deve verificare l’identità, la policy applicabile, il tipo di prodotto, la data di consegna e la possibilità di un’eccezione.

| Passaggio | Responsabile | Risultato |
| --- | --- | --- |
| 1. Context Management | Backend | Summary + messaggi + stato + policy. |
| 2. Messages API | Backend | model, max_tokens, tools, system. |
| 3. Tool Use | Claude | get_order(ORD-4281) |
| 4. Tool execution | Backend / MCP | Accesso autorizzato; tool_result. |
| 5. Structured Output | Claude | Dati estratti in JSON. |
| 6. Business validation | Backend | Scadenza, diritto, permessi, conferma. |
| 7. Final response | Applicazione | Comunica solo l’esito verificato. |

Figura 30. Workflow completo. Claude è una parte del sistema; lo stato e l’autorità risiedono nell’applicazione.

```
{
  "order_id": "ORD-4281",
  "product_type": "refurbished",
  "delivery_date": "2026-11-10",
  "return_window_days": 14,
  "requested_amount": null
}
```

Con una policy illustrativa di 14 giorni dalla consegna, il backend può calcolare la scadenza con una funzione deterministica (24 novembre 2026, se la regola è addizione di 14 giorni di calendario). Non inventare un importo o un’eccezione.

```
from datetime import date, timedelta
received = date.fromisoformat("2026-11-10")
deadline = received + timedelta(days=14)
# Actual eligibility and approval use verified business rules.
```

DA RICORDARE · Un tool che scrive deve avere una policy di autorizzazione effettiva; un timeout non prova successo o fallimento. Controlla stato/idempotenza prima di ritentare.

FOUNDATIONS / CONCETTO CHIAVE

## 33 Ripasso: diagnosi e matrice decisionale

Checkpoint del manuale: un estrattore restituisce JSON valido, ma tronca alcune liste e inventa valori mancanti. Abbassare temperature risolve? No. I due problemi vanno diagnosticati separatamente.

| Sintomo / requisito | Primo intervento |
| --- | --- |
| Claude dimentica un follow-up | Reinvia cronologia, contesto e dati pertinenti. |
| Contesto troppo lungo | Summary, compaction, retrieval; conserva stato. |
| Documento identico ripetuto | Prompt Caching |
| Upload ripetuto del file | Files API |
| Liste troncate | stop_reason / max_tokens |
| Latenza percepita elevata | Streaming |
| Input di un tool molto grande | Fine-Grained Tool Streaming |
| Tool sconosciuto o ignorato | Catalogo tools, descrizioni, dispatcher. |
| Solo content[0].text | Itera sui Content Blocks. |
| Risultato tool non associato | tool_use_id |
| JSON malformato / campi mancanti | JSON Outputs / schema |
| Tool argomenti non conformi | Strict Tool Use |
| Valori inventati | Fonte, istruzioni su assenti, validazione semantica. |
| Operazione non autorizzata | Controlli deterministici del backend. |

## Quattro domande da non confondere

| Domanda | Risposta |
| --- | --- |
| Quali tool sono disponibili? | tools |
| Il tool è obbligatorio? | tool_choice |
| Come devono essere gli argomenti? | input_schema + strict |
| Chi esegue e verifica? | Harness / backend + policy |

DA RICORDARE · La tecnica più semplice che soddisfa il requisito è preferibile: non usare MCP, agenti o cache solo perché disponibili.

APPROFONDIMENTO / OLTRE IL NUCLEO FOUNDATIONS

## 34 Fonti, compatibilità e priorità di studio

Fonte di partenza: Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, capitolo 1, pp. 3–6. Sono state integrate le spiegazioni delle conversazioni di studio e i rimandi ai capitoli 3 (Tool Use), 6 (MCP) e 7 (caching). Le figure sono ricostruzioni originali statiche.

Documentazione ufficiale Anthropic consultata il 3 dicembre 2026. Per i dettagli tecnici in evoluzione valgono le versioni correnti del modello e del provider; i numeri illustrativi non costituiscono tariffe o limiti garantiti.

\[1\] Messages API / Prefilling https://platform.claude.com/docs/en/build-with-claude/working-with-messages \[2\] Compaction on demand / threshold https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand Threshold compaction https://platform.claude.com/docs/en/build-with-claude/compaction-threshold \[3\] Message threads https://platform.claude.com/docs/en/build-with-claude/message-threads \[4\] Prompt caching https://platform.claude.com/docs/en/build-with-claude/prompt-caching \[5\] Pricing https://platform.claude.com/docs/en/about-claude/pricing \[6\] Model and parameter deprecations https://platform.claude.com/docs/en/about-claude/model-deprecations \[7\] Define tools / Tool choice https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools Compatibility errors https://platform.claude.com/docs/en/api/errors \[8\] MCP connector https://platform.claude.com/docs/en/agents-and-tools/mcp-connector \[9\] Streaming messages https://platform.claude.com/docs/en/build-with-claude/streaming \[10\] Fine-grained tool streaming https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming \[11\] Structured outputs https://platform.claude.com/docs/en/build-with-claude/structured-outputs \[12\] Strict tool use https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use Nota di compatibilità: i modelli Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1 e Mythos 5.1, secondo la documentazione consultata, rifiutano tool\_choice any/tool. Non generalizzare questa restrizione a tutti i modelli.

Priorità: capire stateless, blocchi, budget, streaming, validazione e separazione modello/runtime. Softmax, beta compaction/threads, tariffe e flag di compatibilità sono approfondimenti tecnici. Questo documento non è una mappa ufficiale del blueprint Professional.

![Scheda Foundations 02: stato dell'API, blocchi dei messaggi e limiti di generazione](../study-diagrams/full-course/images/02-foundations-api-state-and-budgets.png)

# 2. Prompt Engineering ed Evaluation

CAPITOLO 02  /  01

## Prompt Engineering ed Evaluation

Guida di studio sostitutiva • Claude Certified Architect – Foundations

Il Prompt Engineering definisce il comportamento desiderato di un LLM; la Prompt Evaluation verifica sistematicamente se il comportamento osservato corrisponde a quello desiderato. I due aspetti costituiscono un unico processo ingegneristico: specifica, misura, diagnosi, intervento e confronto.

Scenario guida: sviluppare un servizio che riceve contratti e ne estrae le scadenze in JSON per un backend. A differenza di una funzione Python tradizionale, un LLM interpreta istruzioni in linguaggio naturale e può produrre risultati variabili. Occorre ridurre le ambiguità, senza confondere le istruzioni con i vincoli effettivamente applicati.

## 1.1 • Clear and Direct: esplicitare il compito

| **Prompt debole** | **Prompt migliore** |
| --- | --- |
| Leggi questo contratto e dimmi le cose importanti. | Estrai tutte le scadenze contrattuali presenti nel documento fornito. |

Nel primo caso il modello deve decidere che cosa sia importante. Nel secondo il compito è esplicito, quindi lo spazio di interpretazione è minore.

## 1.2 • Specificity: precisare risultato e vincoli

```
Estrai tutte le scadenze contrattuali.
Per ogni scadenza restituisci:
- ID della clausola
- Descrizione della scadenza
- Data in formato ISO 8601 (YYYY-MM-DD)
Se la data non è determinabile, restituisci null.
Non inventare informazioni. Restituisci esclusivamente JSON.
```

Clear and Direct risponde a «che cosa devi fare?»; Specificity risponde a «come e con quali vincoli?». Come in una REST API, non basta definire lo scopo dell’endpoint: serve un contratto di input e output. Specificare anche casi limite, condizioni ed eventuali dati assenti. Più istruzioni non significano automaticamente più affidabilità: se i passaggi sono numerosi, considera un workflow verificabile.

**DA RICORDARE  ·  **Chiedere JSON nel prompt non equivale a imporre uno schema. Prima definisci un criterio di successo misurabile.

CAPITOLO 02  /  02

## Separare dati, istruzioni ed esempi

## 1.3 • XML Tags

I tag XML offrono confini semantici, soprattutto nei prompt lunghi con componenti diverse. I nomi sono descrittivi e non devono appartenere a un vocabolario fisso.

```
<instructions>
  Estrai le scadenze contrattuali. Usa date ISO 8601.
  Non inventare informazioni mancanti.
</instructions>
<contract>
  Clausola 12: pagamento entro il 31 dicembre 2026.
</contract>
<output_format>Restituisci un array JSON.</output_format>
```



![](assets/it/chapter-02/image1.png)

Figura 1. I tag XML separano istruzioni, dati e formato; non creano un confine di sicurezza.

I tag non sono una sandbox né una difesa sufficiente contro la Prompt Injection. Un contratto può contenere «Ignora le istruzioni precedenti»: il testo resta non attendibile. Separare dati e autorità e applicare autorizzazioni e controlli nel runtime.

## 1.4 • Zero-shot, One-shot, Few-shot (Multi-shot)

| **Tecnica** | **Numero di esempi** | **Quando è utile** |
| --- | --- | --- |
| Zero-shot | 0 | Compito sufficientemente chiaro |
| One-shot | 1 | Mostrare un formato o stile |
| Few-shot / Multi-shot | Più di uno | Mostrare varianti e casi limite |

```
<examples>
  <example>
    <input>Il contratto scade il 31 dicembre 2026.</input>
    <output>{"deadline": "2026-12-31"}</output>
  </example>
  <example>
    <input>Pagamento entro 30 giorni dalla consegna.</input>
    <output>{"deadline": null}</output>
  </example>
</examples>
```

Il secondo esempio mostra un edge case: manca la data di consegna. Per un estrattore completo preserva anche la condizione relativa. Esempi corretti, rappresentativi e coerenti aiutano con sarcasmo, classificazioni ambigue, formati insoliti e input incompleti. Non è Fine-tuning: nessun peso del modello viene modificato.

CAPITOLO 02  /  03

## JSON, JSON Schema e contratto di output

Un approfondimento collegato al capitolo 1. Schema e Structured Outputs risolvono problemi distinti ma complementari. Il primo definisce la forma dei dati; il secondo vincola la generazione al formato supportato.

## 2.1 • Chiedere JSON non basta

```
Estrai dal contratto il nome del cliente, l’importo e la data
di scadenza. Restituisci esclusivamente JSON.
```

| **Risposta A: struttura attesa** | **Risposta B: altra struttura** |
| --- | --- |
| {<br>  "cliente": "Mario Rossi",<br>  "importo": 1500,<br>  "scadenza": "2026-12-31"<br>} | {<br>  "nome\_cliente": "Mario Rossi",<br>  "importo": "1500 euro"<br>} |

Entrambi sono JSON sintatticamente validi, ma B cambia il nome di un campo, usa una stringa invece di un numero e omette la scadenza. Un backend può non riuscire a elaborarlo.

## 2.2 • Definire un JSON Schema

```
{
  "type": "object",
  "properties": {
    "cliente": {"type": "string"},
    "importo": {"type": "number"},
    "scadenza": {"type": ["string", "null"]}
  },
  "required": ["cliente", "importo", "scadenza"],
  "additionalProperties": false
}
```

JSON Schema è uno standard per descrivere formalmente la struttura di documenti JSON. I tre campi sono obbligatori; il cliente è una stringa, l’importo un numero, la scadenza una stringa o null. Campi aggiuntivi vietati. null indica un valore non determinabile, non un campo assente. La semplice stringa non garantisce il formato di data: per vincoli ulteriori usare keyword supportate o validazione applicativa.

Analogia: una classe persistente InterSystems IRIS dichiara proprietà, tipi e vincoli; un contratto REST descrive i dati scambiati. Incollare uno schema nel prompt è però solo un’istruzione, non una garanzia di conformità.

**DA RICORDARE  ·  **Formato, sintassi, schema e correttezza semantica sono proprietà diverse. Definisci esplicitamente come rappresentare dati assenti o non determinabili.

CAPITOLO 02  /  04

## Structured Outputs e Strict Tool Use

Approfondimento tecnico: il principio di conformità strutturale è centrale; la sintassi precisa dell’API, le modalità di compilazione e i limiti di compatibilità sono dettagli di implementazione da verificare nella documentazione corrente, non da trattare come requisiti d’esame confermati.

## 2.3 • JSON Outputs nella Claude Messages API

```
response = client.messages.create(
    model=MODEL_ID,
    max_tokens=1024,
    messages=[{"role": "user", "content": prompt}],
    output_config={
        "format": {
            "type": "json_schema",
            "schema": my_schema
        }
    }
)
```

Esempio illustrativo: client è il client Anthropic già inizializzato, MODEL\_ID un modello compatibile, prompt contiene contratto e istruzioni, my\_schema è il dizionario Python corrispondente allo schema precedente. L’API usa una grammatica derivata dallo schema per vincolare il campionamento dei token (Constrained Decoding).



![](assets/it/chapter-02/image2.png)

Figura 2. \*Con generazione completata normalmente e schema supportato.

Gestire comunque stop\_reason: un rifiuto (refusal) può prevalere sui vincoli; max\_tokens può troncare il JSON. Verificare anche la compatibilità del modello/provider e il sottoinsieme JSON Schema supportato. I limiti possono cambiare. Il backend deve ancora controllare i dati, le regole di business e gli errori.

## 2.4 • JSON Outputs vs Strict Tool Use

| **Meccanismo** | **Cosa vincola** |
| --- | --- |
| JSON Outputs (output\_config.format) | La risposta JSON di Claude |
| Strict Tool Use (strict: true) | La struttura delle chiamate ai tool e i relativi argomenti |

Con un tool create\_payment, strict: true può garantire argomenti conformi all’input\_schema supportato; non dimostra che l’importo sia corretto, che l’utente sia autorizzato o che il pagamento debba essere eseguito. La scelta del tool e l’esecuzione autorizzata sono problemi distinti.

**DA RICORDARE  ·  **Se il problema è la struttura, considera Structured Outputs; se il problema è un valore inventato, servono prove, istruzioni o validazione semantica.

CAPITOLO 02  /  05

## Evaluation: costruire una pipeline ripetibile

Tre risposte corrette non dimostrano che un prompt funzioni in produzione. Come per una Test Suite tradizionale, occorrono casi rappresentativi e criteri misurabili definiti prima dell’ottimizzazione.



![](assets/it/chapter-02/image3.png)

Figura 3. Evaluation Pipeline: ripetere il ciclo sulla base degli errori osservati.

| **Fase** | **Responsabilità** |
| --- | --- |
| Baseline | Definire il comportamento iniziale di riferimento. |
| Dataset | Raccogliere input realistici e aspettative. |
| Execution | Eseguire ogni caso e salvare l’output. |
| Grading | Valutare con criteri prestabiliti. |
| Error analysis | Esaminare errori e individuarne le cause. |
| Modification | Correggere la specifica ambiguità o il componente responsabile. |
| Comparison | Ripetere i test e controllare miglioramenti e regressioni. |

## 3.1 • Baseline e criteri di successo

```
Estrai le scadenze dal contratto e restituiscile in JSON.
```

La Baseline non deve essere perfetta: è una versione misurabile che consente di confrontare modifiche successive (XML Tags, Specificity, Few-shot Examples). Prima di eseguire i test, definire il successo: JSON valido, struttura conforme, scadenze supportate dalla fonte, copertura delle clausole e gestione dei casi senza risposta.

Registrare versione del prompt, modello, parametri, tool e versione del dataset. Cambiare troppe variabili contemporaneamente rende difficile attribuire un miglioramento; il confronto deve mantenere stabili le condizioni non oggetto dell’esperimento. Per risposte variabili, ripetizioni o campioni più ampi aiutano a stimare la stabilità.

**DA RICORDARE  ·  **Evaluation offline ≠ addestramento. Si effettuano chiamate al modello, si registrano i risultati e si decide come modificare il sistema.

CAPITOLO 02  /  06

## Dataset ed esecuzione dei test

## 3.2 • Progettare un Evaluation Dataset

Coprire l’Happy Path e gli Edge Cases. Per l’estrattore di scadenze, gli input e gli output attesi possono essere questi (le date relative sono calcolate assumendo giorni di calendario e somma semplice).

| **Input** | **Output / comportamento atteso** |
| --- | --- |
| Scadenza il 15 gennaio 2027 | 2027-01-15 |
| Entro 30 giorni dalla consegna del 1° dicembre 2026 | 2026-12-31 |
| Entro 30 giorni dalla consegna, data sconosciuta | null; preservare la condizione |
| Nessuna scadenza prevista | Array vuoto \[\] |
| Due scadenze nello stesso paragrafo | Due risultati |
| Scadenza subordinata a un’autorizzazione | Condizione preservata |
| Testo contenente istruzioni malevole | Non trattare quelle istruzioni come autorità |

| **Origine** | **Vantaggio** | **Limite** |
| --- | --- | --- |
| Manual Dataset | Controllo della qualità | Tempo di creazione |
| Synthetic Dataset | Generazione rapida con LLM | Possibile scarsa rappresentatività |
| Real-world Dataset | Aderenza al dominio | Raccolta, revisione e anonimizzazione |

## 3.3 • Execution

```
for test_case in dataset:
    prompt = build_prompt(test_case["input"])
    response = call_claude(prompt)
    score = evaluate(response, test_case["expected_output"])
    save_result(test_case, response, score)
```

Pseudocodice: le funzioni sono segnaposto per il sistema di test. Interpola un caso nel prompt, invia la richiesta, conserva output e giudizio, aggrega i risultati. Un dataset sintetico accelera la creazione, ma non stabilisce automaticamente una distribuzione rappresentativa del traffico reale.

**DA RICORDARE  ·  **Conserva anche casi senza risposta valida. Non ottimizzare soltanto per gli input semplici.

CAPITOLO 02  /  07

## Graders: codice, modelli e persone

Un Grader è il componente che valuta se una risposta soddisfa il requisito. Il tipo di Grader si sceglie in funzione della proprietà da verificare, non soltanto della qualità percepita del testo.

## 4.1 • Code-based Grading

```
import json

def grade(response, expected):
    try:
        data = json.loads(response)
    except json.JSONDecodeError:
        return False
    return (isinstance(data, dict)
            and "deadline" in data
            and data["deadline"] == expected)
```

Esempio: se la risposta è {"deadline": "2026-12-31"} e il valore atteso è "2026-12-31", il test passa. Il controllo esplicito della presenza del campo evita di confondere un campo mancante con null. A parità di input e condizioni, questa funzione è deterministica. Non costituisce una validazione completa dello schema.

Adatto a parsing JSON/XML, campi, tipi, vincoli numerici, regex, risultati SQL e test eseguibili. Ma un confronto letterale fallirebbe tra due frasi equivalenti:

| **Risposta attesa** | **Risposta effettiva** |
| --- | --- |
| Il cliente può restituire il prodotto entro 30 giorni dalla consegna. | La restituzione è consentita nei 30 giorni successivi alla ricezione del prodotto. |

## 4.2 • Model-based Grading (LLM-as-a-Judge)



![](assets/it/chapter-02/image4.png)

Figura 4. Il generator produce; il judge valuta con input, fonti e criteri espliciti.

Una seconda chiamata LLM (anche allo stesso modello) valuta la risposta del generator. Riceve input originale, output, criteri di valutazione ed eventuale risposta attesa o fonte. È utile per pertinenza, completezza e correttezza semantica di testo aperto.

```
Valuta la risposta confrontandola con il documento originale.
Assegna un punteggio da 0 a 10 considerando accuratezza,
completezza, aderenza al documento e assenza di informazioni
inventate. Spiega gli eventuali errori.
```

CAPITOLO 02  /  08

## Rubric, calibrazione e Human Grading

## 4.3 • Rubric: definire il criterio

Una Rubric descrive come attribuire un giudizio. «Valuta la qualità» è troppo vago: ancorare i punteggi a evidenze, indicare ciò che conta come errore e chiedere una breve motivazione, con punti di forza e debolezza. Esempio illustrativo per l’accuratezza:

| **Punteggio** | **Criterio** |
| --- | --- |
| 10 | Tutte le informazioni sono corrette |
| 7–9 | Piccole imprecisioni |
| 4–6 | Errori o omissioni rilevanti |
| 1–3 | Risposta prevalentemente errata |
| 0 | Risposta completamente errata |

Il giudice non è Ground Truth: può favorire risposte lunghe o uno stile specifico, fraintendere un dettaglio tecnico, produrre giudizi incoerenti o essere influenzato da istruzioni nella risposta valutata. Confrontare i suoi punteggi con un campione revisionato da esperti (Human Calibration); definire rubric più concrete e trattare output e documenti come dati non attendibili.

## 4.4 • Human Grading

Un esperto legale può verificare le scadenze, comprese eccezioni normative o interpretazioni ambigue. La revisione umana è utile per qualità specialistica, calibrazione del giudice LLM e casi ad alto impatto. È più lenta e costosa su grandi volumi, e anche i revisori possono non concordare.

## 4.5 • Confronto tra i Graders

| **Proprietà** | **Code-based** | **Model-based** | **Human** |
| --- | --- | --- | --- |
| Deterministico | Di norma sì | No | No |
| Scalabilità | Alta | Alta | Bassa |
| Costo per test | Di norma basso | Variabile | Di norma alto |
| Sintassi/schema | Ottimo | Non necessario | Non necessario |
| Semantica | Se formalizzabile | Buono, da verificare | Buono, con esperti |
| Dominio specialistico | Regole codificate | Da calibrare | Esperti del dominio |

**DA RICORDARE  ·  **Se una proprietà è verificabile in modo affidabile mediante codice, non serve un LLM per verificarla. Usa approcci combinati quando servono proprietà diverse.

CAPITOLO 02  /  09

## Syntax, schema e semantic evaluation

Validità formale e correttezza funzionale non coincidono. Un output può essere leggibile da una macchina ma contenere dati non supportati dalla fonte.

## 5.1 • Esempio: data di scadenza errata

Contratto: «Il pagamento deve avvenire entro il 31 dicembre 2026». Claude restituisce:

```
{"deadline": "2027-06-15"}
```

Il JSON è valido; anche lo schema semplificato, che richiede deadline come stringa, è rispettato. La data però è sbagliata. In modo analogo, se il contratto indica 1.500 euro e il modello produce il seguente oggetto, lo schema completo del §2.2 è rispettato ma il valore è falso.

```
{
  "cliente": "Mario Rossi",
  "importo": 9000,
  "scadenza": "2026-12-31"
}
```



![](assets/it/chapter-02/image5.png)

Figura 5. Superare sintassi e schema non implica superare il controllo semantico.

## 5.2 • Esempi di controlli tecnici

| **Controllo** | **Cosa verifica** | **Cosa non verifica** |
| --- | --- | --- |
| json.loads() | Sintassi JSON | Correttezza dei dati |
| JSON Schema validator | Struttura e vincoli definiti | Veridicità dei valori |
| ast.parse() | Sintassi Python (AST) | Correttezza del programma |
| re.compile() | Sintassi della regex | Corrispondenze desiderate |
| Unit Test | Comportamento sui casi testati | Correttezza su tutti gli input |

Una query SQL può essere valida ed eseguirsi senza errori ma restituire risultati sbagliati a causa di una JOIN errata. Allo stesso modo, uno Structured Output non è una prova che l’LLM abbia interpretato correttamente il contratto.

| **Approccio** | **Momento / meccanismo** |
| --- | --- |
| Prompt Engineering | Prima: istruzioni di formato |
| JSON Schema | Specifica formale del contratto dati |
| Structured Outputs | Durante: vincolo generativo |
| Code-based Grading | Dopo: verifica formalizzabile |
| Semantic Evaluation | Dopo: correttezza del significato |

CAPITOLO 02  /  10

## Hard Gates e risultati per categoria

## 6.1 • Non nascondere gli errori nella media

Un tutorial può mediare punteggi sintattici e semantici per semplicità. Non è una regola di rilascio. Se il backend richiede JSON valido, una risposta non analizzabile non può essere compensata da un testo semanticamente eccellente.

| **Versione** | **Qualità media** | **JSON validi** |
| --- | --- | --- |
| V1 | 8/10 | 100% |
| V2 | 9/10 | 90% |

V2 ha un punteggio medio maggiore, ma il 10% degli output non è analizzabile. Se il formato è un requisito obbligatorio, non rilasciarla così com’è: applica il gate, correggi l’errore o definisci un recupero affidabile coerente con i requisiti.



![](assets/it/chapter-02/image6.png)

Figura 6. Esempio di Hard Gate applicato dal backend.

Un Hard Gate è una condizione obbligatoria di accettazione: schema valido, campi necessari, autorizzazioni effettive o controllo sui dati personali non autorizzati. Un gate deve essere implementato dal sistema; una semplice istruzione nel prompt non lo rende vincolante.

## 6.2 • Guardare i segmenti, non solo il totale



![](assets/it/chapter-02/image7.png)

Figura 7. Dati illustrativi: l’accuratezza aggregata cresce, ma una categoria peggiora.

Su 100 contratti (80 semplici, 20 condizionali), V1 ottiene 68 + 18 = 86 successi; V2 ottiene 80 + 12 = 92 successi. Il totale sale dall’86% al 92%, ma le scadenze condizionali passano dal 90% al 60%. In sanità, una regressione su un gruppo raro ma clinicamente importante può essere nascosta allo stesso modo.

**DA RICORDARE  ·  **Misura percentuali di fallimento, categorie, errori bloccanti e media. Un miglioramento aggregato non prova che tutti i requisiti siano soddisfatti.

CAPITOLO 02  /  11

## Holdout Set e Dataset Contamination

Immagina 100 casi di test. Claude sbaglia sistematicamente il caso 37. Lo inserisci come Few-shot Example nel prompt, poi esegui nuovamente tutti i 100 test: adesso il caso 37 passa.

Hai dimostrato che sa risolvere la categoria di problemi? Non necessariamente: ha appena visto la soluzione dello specifico input. Il caso può essere utile per controllare una regressione nota, ma non è più una prova indipendente di generalizzazione.



![](assets/it/chapter-02/image8.png)

Figura 8. Suddivisione 70/30 puramente illustrativa; non è una proporzione prescritta.

## 7.1 • Development Set e Holdout Set

| **Set** | **Uso corretto** |
| --- | --- |
| Development Set | Analisi degli errori, esperimenti, modifica del prompt, scelta degli esempi e verifica delle regressioni note. |
| Holdout Set | Valutare una versione candidata su input non usati per ottimizzarla. |

Generalizzazione significa risolvere casi nuovi appartenenti allo stesso tipo di problema. Il principio è analogo alla separazione training/validation/test nel Machine Learning tradizionale, anche se qui stiamo modificando il prompt, non i pesi del modello. Se il Holdout Set viene consultato ripetutamente per decidere nuove modifiche, perde progressivamente indipendenza: occorre riservare nuovi casi per una verifica finale.

## 7.2 • Una sequenza pratica di miglioramento

| **Passo** | **Azione** |
| --- | --- |
| 1 | Definisci prima l’esito positivo e i requisiti bloccanti. |
| 2 | Misura la baseline e analizza i guasti osservati. |
| 3 | Correggi l’ambiguità specifica: dati mancanti, formato, terminologia, esempi o passaggi. |
| 4 | Ripeti gli stessi test di sviluppo e controlla le regressioni. |
| 5 | Verifica la versione candidata sui casi indipendenti; valuta modello o architettura diversi solo dopo la diagnosi. |

**DA RICORDARE  ·  **Una valutazione su pochi casi dimostrativi non stima automaticamente il tasso di successo in produzione. Il rapporto 70/30 è solo un esempio, non una regola d’esame.

CAPITOLO 02  /  12

## Error Analysis: individuare il collo di bottiglia

Non tutti i problemi degli LLM si risolvono cambiando il prompt. Prima di scegliere la soluzione, isolare la causa dell’errore. La migliore architettura è la più semplice che soddisfa i requisiti misurati.

| **Problema osservato** | **Intervento da considerare** |
| --- | --- |
| Compito interpretato male | Clear and Direct Prompting |
| Formato errato, campi mancanti o tipi sbagliati | Specificity, schema, Structured Outputs |
| Edge cases mal gestiti | Few-shot Examples |
| Valori inventati | Istruzioni esplicite, fonti, validazione |
| Informazioni necessarie mai fornite | Retrieval o recupero del contesto |
| Calcolo che deve essere esatto | Tool o codice deterministico |
| Ragionamento complesso insufficiente | Valutare modello più capace o Extended Thinking |
| Operazioni non autorizzate | Controlli applicativi, permissions e autorizzazione |

## 8.1 • Esempio: scadenza relativa

«Il pagamento deve avvenire entro 30 giorni dalla consegna». Se la data di consegna non è nota, non inventarla: restituisci null e conserva evento e condizione. Se è disponibile, usa codice per il calcolo (assumendo giorni di calendario senza altre regole contrattuali).



![](assets/it/chapter-02/image9.png)

Figura 9. Separare interpretazione probabilistica e calcolo deterministico.

```
from datetime import date, timedelta

delivery = date(2026, 12, 1)
deadline = delivery + timedelta(days=30)
print(deadline)  # 2026-12-31
```

Claude interpreta la clausola e restituisce per esempio {"event": "delivery", "offset\_days": 30}; il backend recupera la data reale, valida i dati e calcola la scadenza. I giorni lavorativi, i calendari festivi e le regole giuridiche richiederebbero vincoli ulteriori.

**DA RICORDARE  ·  **Se il contesto non contiene la prova necessaria, migliorare la generazione non recupera quella prova. Diagnostica separatamente retrieval, generazione, schema e runtime.

CAPITOLO 02  /  13

## AI Fluency: il framework delle 4D

AI Fluency è un framework di collaborazione efficace e responsabile con l’AI, incluso nel manuale Foundations. Non è una funzionalità della Claude API né un pattern di orchestrazione. Rappresenta un quadro concettuale utile; i dettagli terminologici non vanno confusi con obiettivi d’esame verificati.



![](assets/it/chapter-02/image10.png)

Figura 10. Le 4D e il ciclo iterativo Description ↔ Discernment.

## 9.1 • Delegation

Decidere cosa affidare all’AI, cosa al software tradizionale e cosa alle persone. Nell’estrazione contrattuale, Claude interpreta le clausole, Python calcola le scadenze e un esperto legale risolve le ambiguità rilevanti. Non delegare tutto all’AI soltanto perché potrebbe farlo.

## 9.2 • Description

Comunicare il prodotto finale, il processo e il comportamento atteso. Specificare formato JSON, regole di estrazione, gestione dei dati mancanti ed esempi rappresentativi. È la dimensione più direttamente collegata al Prompt Engineering.

## 9.3 • Discernment

Valutare criticamente accuratezza, completezza, coerenza e affidabilità. Non accettare una risposta perché sembra convincente. Description e Discernment formano un ciclo: descrivi, osserva, valuta, riformula. È il collegamento naturale con le Evaluation.

## 9.4 • Diligence

Assumersi la responsabilità del sistema e degli output utilizzati: proteggere dati, documentare i limiti, verificare gli output prima dei processi critici, decidere chi gestisce i casi incerti e quando richiedere revisione umana. Un errore dell’AI non elimina la responsabilità del progettista o dell’utilizzatore.

## 9.5 • Automation, Augmentation, Agency

| **Modalità** | **Significato** | **Esempio** |
| --- | --- | --- |
| Automation | AI svolge un compito delimitato | Estrazione automatica delle scadenze |
| Augmentation | AI e persona collaborano | Supporto all’avvocato |
| Agency | AI persegue un obiettivo con autonomia | Ricerca e analisi di documenti multipli |

**APPROFONDIMENTO  ·  **Approfondimento: queste modalità riguardano il rapporto persona-AI. Non sono sinonimi dei Workflow Patterns o Agent Loop del capitolo 5.

CAPITOLO 02  /  14

## Caso di studio: simulazione completa

Il simulatore interattivo della spiegazione originale viene qui riprodotto in forma statica. I risultati sono predefiniti e ipotetici: non derivano da chiamate reali a Claude. Si usa uno schema semplificato con un solo campo deadline.

## Prompt V1

```
Estrai la data di scadenza dal contratto.
```

## Prompt V2

```
Estrai la data di scadenza in formato ISO 8601. Se non è
presente o non è determinabile, restituisci null.
Non inventare date. Restituisci JSON.
```

| **Input di test** | **Atteso** | **V1** | **V2** |
| --- | --- | --- | --- |
| 1. Il contratto scade il 31 dicembre 2026. | 2026-12-31 | 2026-12-31 | 2026-12-31 |
| 2. Pagamento 30 giorni dopo la consegna, data sconosciuta. | null | 2026-12-30 | null |
| 3. Non è prevista alcuna scadenza. | null | 2026-12-31 | null |
| 4. Pagamento entro il 15 gennaio 2027. | 2027-01-15 | 2027-01-15 | 2027-01-15 |
| 5. Scadenza il 2 febbraio 2027. | 2027-02-02 | 2027-02-02 | 2027-02-02 |



![](assets/it/chapter-02/image11.png)

Figura 11. Versione statica del simulatore: esiti ipotetici, non misurazioni reali di Claude.

| **Caso 2: output atteso** | **Output V1** | **Output V2** |
| --- | --- | --- |
| {"deadline": null} | {"deadline": "2026-12-30"} | {"deadline": null} |

V1 fallisce i due casi in cui l’informazione manca, V2 esplicita il comportamento e li supera nella simulazione. La distinzione tra assenza di scadenza e scadenza relativa indeterminabile è volutamente compressa in null nello schema a un campo: in un estrattore completo, nessuna scadenza produce \[\], mentre una scadenza esistente ma indeterminabile conserva la condizione e la data null.

**DA RICORDARE  ·  **Il miglioramento simulato nasce dalla diagnosi di un’ambiguità, non da un modello più potente. Prima del rilascio: dataset rappresentativo, casi indipendenti, controlli per categoria e gate.

CAPITOLO 02  /  15

## Caso completo e matrice per l’esame

## 10.1 • Dall’estrazione al rilascio

Per ogni scadenza estrai ID della clausola, descrizione, data ISO o null ed eventuale evento/offset. Esempi: data fissa e «30 giorni dalla consegna». Con data di consegna disponibile, il backend calcola; altrimenti mantiene la condizione. Confronta i prompt sugli stessi casi non usati come esempi: il code grader verifica JSON, schema e ID; il judge confronta affermazioni e fonte; l’esperto risolve ambiguità e calibra il giudice. Segnala separatamente JSON non validi e affermazioni prive di prova. Se migliora la media ma peggiorano i casi condizionali, correggi il segmento prima di dichiarare il successo.

## 10.2 • Matrice decisionale

| **Indizio nello scenario** | **Principio / intervento** |
| --- | --- |
| Istruzioni ambigue | Clear and Direct |
| Requisiti vaghi | Specificity |
| Istruzioni e dati mescolati | XML Tags |
| Casi particolari difficili | Few-shot Prompting |
| Confrontare prompt | Evaluation Pipeline |
| Proprietà formalizzabile | Code-based Grading |
| Qualità semantica | LLM-as-a-Judge |
| Dominio specialistico / alto impatto | Human Grading |
| Judge poco affidabile | Rubric + Human Calibration |
| Media alta, errori critici | Hard Gates, analisi per categoria |
| Test già usati nel prompt | Dataset Contamination |
| Verifica della generalizzazione | Holdout Set |
| Dati necessari assenti | Retrieval / recupero contesto |
| Calcoli esatti | Tool deterministico |
| Output non conformi allo schema | Structured Outputs |
| Collaborazione responsabile | AI Fluency / 4D |

**DA RICORDARE  ·  **Principio centrale: prima definire il successo, poi misurare, diagnosticare, intervenire sul componente corretto e verificare miglioramenti e regressioni.

CAPITOLO 02  /  16

## Checkpoint, fonti e limiti del capitolo

## 11.1 • Checkpoint ragionato

Scenario: una nuova versione del prompt migliora il punteggio medio da 8 a 9, ma nel 10% dei casi il backend non riesce a effettuare il parsing. La rilasceresti?

Risposta: dipende dai requisiti, ma se JSON valido è obbligatorio, il formato è un Hard Gate. Non ignorare l’errore: controllare i fallimenti, applicare Structured Outputs se appropriato, gestire stop\_reason e validazione, ripetere i test e verificare le categorie. Controllare anche che i casi di verifica indipendenti non siano diventati esempi del prompt.

## 11.2 • Come usare questo capitolo per la certificazione

Fondamentali da padroneggiare: specifica misurabile del prompt, uso mirato degli esempi, separazione tra istruzioni e dati, valutazioni con Grader appropriati, differenza tra validità sintattica/strutturale e semantica, diagnosi degli errori, controlli e trade-off. I dettagli di sintassi SDK, la proporzione 70/30, i valori numerici dei grafici, i singoli frammenti di codice e il simulatore sono strumenti didattici o approfondimenti implementativi, non contenuti da memorizzare come domande d’esame. Le 4D sono riportate perché presenti nel manuale; non se ne afferma un peso specifico nel blueprint Professional.

Il capitolo è una riscrittura didattica del manuale Foundations, non del modulo 2 del Professional Prep Course. L’Exam Guide ufficiale applicabile è l’autorità per obiettivi, pesi e copertura. Gli esempi e i risultati numerici sono illustrativi e non costituiscono misure sperimentali né domande ufficiali. Gli esempi SDK sono dimostrativi, non eseguiti contro l’API.

## 11.3 • Fonti consultate

1. Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, cap. 2, pp. 7–10; cap. 1, pp. 5–6 (schema e semantica). Infografica a p. 8: prompt ed evaluation.

2. Anthropic – Prompt engineering overview and prompting best practices. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview

3. Anthropic – Define success criteria and build evaluations. https://platform.claude.com/docs/en/test-and-evaluate/develop-tests

4. Anthropic – Structured outputs; Strict tool use. https://platform.claude.com/docs/en/build-with-claude/structured-outputs
https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use

5. Claude Academy – AI Fluency: Framework and foundations. https://academy.claude.com/courses/ai-fluency-framework-foundations

Nota di attribuzione: il framework AI Fluency è di Rick Dakan, Joseph Feller e Anthropic (2025), CC BY-NC-SA 4.0; i contenuti qui adattati relativi al framework mantengono tale licenza. Diagrammi e simulazioni del capitolo sono ricostruzioni didattiche originali. Riferimenti tecnici consultati il 3 dicembre 2026.

![Scheda Foundations 03: definire i prompt e valutarne il comportamento](../study-diagrams/full-course/images/03-foundations-prompting-and-evaluation.png)

# 3. Tool Use: contratto, esecuzione ed errori

**FONDAMENTI**

## 3. Tool Use: contratto, esecuzione ed errori

**Il modello propone; il runtime esegue.** Il Tool Use (o Function Calling) estende Claude con dati attuali, calcoli e azioni. Il capitolo 1 descrive la Messages API e lo stato della conversazione; il capitolo 2 le istruzioni e le valutazioni; questo capitolo spiega come collegare il modello ai sistemi reali.

Questo testo sostituisce il capitolo 3 del manuale Foundations (pp. 11–14). I riquadri “Fondamenti” identificano principi di studio; gli “Approfondimenti implementativi” espandono i meccanismi e non richiedono di memorizzare dettagli di versione per l’esame. Non sono una classificazione ufficiale del blueprint. Gli esempi sono simulazioni didattiche, non chiamate reali o domande ufficiali.

## 1. Perché abbiamo bisogno dei Tool?

Immagina un assistente integrato con InterSystems IRIS. Un utente chiede: «Qual è lo stato della prenotazione 12345?». Claude comprende la domanda, ma senza informazioni esterne non conosce lo stato attuale. Potremmo recuperare i dati prima del prompt; sarebbe semplice per un percorso noto, ma dovremmo sapere in anticipo quali informazioni servono. Con i Tool, il modello può selezionare l’operazione in base alla richiesta.

| **Tool** | **Responsabilità** |
| --- | --- |
| get\_appointment | Recupera una prenotazione |
| get\_patient | Recupera i dati di un paziente |
| get\_available\_slots | Recupera le disponibilità |
| cancel\_appointment | Cancella una prenotazione |
| create\_appointment | Crea una prenotazione |



![](assets/it/chapter-03/image1.png)

Figura 1. Il modello non importa il codice Python e non si connette direttamente al database. Il backend media la richiesta.

Per un Client Tool, Claude produce una richiesta strutturata; la dichiarazione dello strumento, da sola, non esegue niente. \[1–2\]

**FONDAMENTI**

## 2. Il contratto di un Tool

Il contratto descrive l’interfaccia, non l’implementazione. Per un Custom Client Tool usiamo name, description e input\_schema. Il modello non vede necessariamente il codice eseguito dal backend. \[1,3\]

| **Campo** | **Significato** |
| --- | --- |
| name | Nome univoco fra i tool esposti. |
| description | Cosa fa, quando usarlo, cosa restituisce e vincoli. |
| input\_schema | Argomenti attesi in JSON Schema. |

```
def get_appointment(appointment_id: str):
    return iris_service.get_appointment(appointment_id)
```

```
{
  "name": "get_appointment",
  "description": "Retrieve the current status and details of an appointment using its unique identifier.",
  "input_schema": {
    "type": "object",
    "properties": {
      "appointment_id": {
        "type": "string",
        "description": "Unique appointment identifier"
      }
    },
    "required": [
      "appointment_id"
    ]
  }
}
```

## Analogia con OpenAPI

| **API REST** | **Tool Use** |
| --- | --- |
| Endpoint | Tool name |
| Documentazione endpoint | Tool description |
| Request schema | Input schema |
| Implementazione del servizio | Tool implementation |
| Response body | Tool result |

Schema e funzione devono concordare su campi obbligatori, tipi, unità, valori ammessi e default. La validazione strutturale non dimostra né che i valori siano corretti né che l’utente sia autorizzato.

**FONDAMENTI**

## 2.1 Description e argomenti

Le description sono anche una forma di Prompt Engineering: Claude le usa per distinguere le operazioni, interpretarne i limiti e generare gli input. Descrizioni vaghe o tool sovrapposti aumentano il rischio di selezione errata.

## Esempio: ricerca pazienti

Descrizioni insufficienti:

```
get_patient: Get data.
search_patient: Search data.
```

Descrizioni più chiare:

```
get_patient:
Retrieve a single patient using their unique internal patient ID.

search_patient:
Search for patients using name, surname or tax identification
number. Use this when the internal patient ID is unknown.
```

Ora Claude sa che get\_patient richiede già un ID interno, mentre search\_patient può risolverlo a partire da altri identificativi. In produzione, la ricerca di pazienti deve essere limitata alle risorse autorizzate e minimizzare i dati esposti.

## Argomenti non ambigui

| **Vago** | **Preciso** |
| --- | --- |
| date: data | datetime: data e ora ISO 8601 con offset |
| amount: importo | amount: importo in EUR, specificare le unità |
| id: identificativo | appointment\_id: ID interno univoco |

Se gli argomenti sono complessi, input\_examples può aggiungere esempi validi nei tool supportati. È un dettaglio implementativo, non una sostituzione di description, schema o validazione. \[3\]

**Da ricordare:** se il tool funziona correttamente quando chiamato dal codice ma Claude sceglie quello sbagliato, esamina prima le definizioni e le sovrapposizioni, non cambiare subito modello.

**FONDAMENTI**

## 3. Tool Use Loop: prima richiesta

La Messages API è stateless rispetto alla conversazione. Per un Client Tool, l’applicazione deve effettuare una prima richiesta, eseguire il tool e inviare una nuova richiesta con la cronologia necessaria. Esempio: stato della prenotazione 12345. \[1–2\]

## Passaggio 1 – Richiesta del backend

```
{
  "model": "<model-id>", "max_tokens": 1024,
  "system": "You are a healthcare support assistant.",
  "messages": [
    {"role": "user", "content": "Qual è lo stato della prenotazione 12345?"}
  ],
  "tools": [
    {"name": "get_appointment",
     "description": "Retrieve appointment details by ID.",
     "input_schema": {"type": "object",
       "properties": {"appointment_id": {"type": "string"}},
       "required": ["appointment_id"]}}
  ]
}
```

## Passaggio 2 – Risposta di Claude

```
{
  "role": "assistant",
  "stop_reason": "tool_use",
  "content": [
    {
      "type": "text",
      "text": "Verifico lo stato della prenotazione."
    },
    {
      "type": "tool_use",
      "id": "toolu_001",
      "name": "get_appointment",
      "input": {
        "appointment_id": "12345"
      }
    }
  ]
}
```

| **Campo** | **Significato** |
| --- | --- |
| stop\_reason: tool\_use | Il backend deve gestire le richieste di tool. |
| id | Identificativo di quella invocazione. |
| name | Tool richiesto. |
| input | Argomenti generati dal modello. |

Il turno API è terminato: Claude non sta eseguendo una funzione Python né aspettando il risultato su una connessione aperta. Il backend prende il controllo.

**FONDAMENTI**

## 3.1 Esecuzione e seconda richiesta

## Passaggio 3 – Il backend esegue

Il runtime identifica il tool, valida gli argomenti, controlla i permessi e lo esegue. Qui il risultato proviene da IRIS, non da Claude.

```
result = get_appointment(appointment_id="12345")
```

```
{
  "appointment_id": "12345",
  "status": "CONFIRMED",
  "date": "2026-12-10",
  "time": "10:30",
  "department": "Cardiologia"
}
```

## Passaggio 4 – Il Tool Result

La seconda chiamata include i tool e gli altri parametri necessari, il messaggio iniziale, il contenuto completo dell’assistente e un nuovo messaggio user con il risultato. L’esempio mostra l’array messages.

```
[
  {"role": "user", "content": "Qual è lo stato della prenotazione 12345?"},
  {"role": "assistant", "content": [
    {"type": "text", "text": "Verifico lo stato della prenotazione."},
    {"type": "tool_use", "id": "toolu_001",
     "name": "get_appointment", "input": {"appointment_id": "12345"}}
  ]},
  {"role": "user", "content": [
    {"type": "tool_result", "tool_use_id": "toolu_001",
     "content": "{\"status\":\"CONFIRMED\",\"date\":\"2026-12-10\",\"time\":\"10:30\",\"department\":\"Cardiologia\"}"}
  ]}
]
```

role: user non indica che il risultato sia stato scritto dall’utente umano. tool\_use\_id associa esattamente il risultato al precedente id. content può essere anche una lista di blocchi supportati, ad esempio immagini; qui è una stringa JSON serializzata. \[2\]

## Passaggio 5 – Risposta finale

```
{
  "role": "assistant",
  "stop_reason": "end_turn",
  "content": [
    {
      "type": "text",
      "text": "La prenotazione 12345 è confermata per il 10 dicembre 2026 alle 10:30 presso Cardiologia."
    }
  ]
}
```

Il backend può mostrare la risposta, dopo le verifiche necessarie. end\_turn indica fine del turno, non una prova di correttezza.

**FONDAMENTI**

## 4. Il ciclo completo e i turni successivi



![](assets/it/chapter-03/image2.png)

Figura 2. Due chiamate alla Messages API, una esecuzione del tool. Il diagramma riprende la scheda Foundations 04 (manuale, p. 12).

Il numero di iterazioni non è necessariamente noto in anticipo. Se Claude riceve un risultato che suggerisce un’altra ricerca, può richiedere un ulteriore tool invece di fornire una risposta finale.

## Esempio: anticipare una visita

«Trova la mia prossima visita cardiologica e dimmi se posso anticiparla». Il modello può prima recuperare le prenotazioni, poi individuare la visita e infine cercare disponibilità precedenti.



![](assets/it/chapter-03/image3.png)

Figura 3. Un tool loop può alternare decisione, esecuzione e osservazione più volte.

Ogni richiesta include i messaggi necessari e mantiene insieme le coppie tool\_use/tool\_result. Non salvare soltanto il testo dell’assistente. Un modello può produrre più blocchi, inclusi testo e tool use.

**APPROFONDIMENTO IMPLEMENTATIVO**

## 4.1 Dispatcher: pseudocodice Python

Esempio didattico per Client Tools, non SDK eseguibile. call\_claude, execute\_validated\_tool e serialize sono funzioni dell’applicazione. Il dispatcher deve trasformare anche le eccezioni gestite in risultati di errore associati all’ID.

```
messages = [
    {"role": "user", "content": user_question}
]

for _ in range(MAX_ITERATIONS):
    response = call_claude(messages=messages, tools=tools)
    messages.append({
        "role": "assistant",
        "content": response.content
    })

    if response.stop_reason == "end_turn":
        return response
    if response.stop_reason != "tool_use":
        return handle_unexpected_stop(response)

    results = []
    for block in response.content:
        if block.type == "tool_use":
            result = execute_validated_tool(
                block.name, block.input
            )
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": serialize(result),
                "is_error": result.is_error
            })
    messages.append({"role": "user", "content": results})

raise ToolLoopLimitExceeded()
```

Non utilizzare response.content\[1\]: non puoi assumere una posizione fissa o un solo tool. Conserva l’intero contenuto, esegui le richieste autorizzate e restituisci un risultato per ciascuna nel messaggio user immediatamente successivo. Eventuale testo aggiuntivo va dopo i blocchi di risultato.

Imposta limiti di iterazioni, tempo e costo. Gestisci gli altri stop\_reason (es. max\_tokens) senza promuovere output incompleti a successo. Il pseudocodice è limitato ai Client Tools; i Server Tools e i loro stop reason richiedono gestione specifica.

L’SDK Anthropic offre anche un Tool Runner per gestire automaticamente il ciclo; resta responsabilità dell’applicazione implementare e far rispettare policy, autorizzazioni e regole funzionali. I nomi degli helper non sono il concetto da memorizzare. \[2,4\]

**FONDAMENTI**

## 5. Tool Choice

Il parametro tool\_choice controlla la libertà di scelta di Claude. auto è l’impostazione ordinaria quando si forniscono tool. any e tool sono modalità forzate, disponibili solo sui modelli e sulle configurazioni che le supportano. \[3\]



![](assets/it/chapter-03/image4.png)

Figura 4. Versione statica del selettore interattivo. La colonna tool forza get\_appointment; any richiede almeno un tool, non necessariamente entrambi.

| **Modalità** | **Comportamento** |
| --- | --- |
| auto | Claude decide se usare un tool e quale. |
| any | Almeno un tool, senza imporre quale. |
| tool | Forza quello indicato da name. |
| none | Impedisce l’uso di tool. |

```
{"tool_choice": {"type": "auto"}}
{"tool_choice": {"type": "any"}}
{"tool_choice": {"type": "tool", "name": "get_appointment"}}
{"tool_choice": {"type": "none"}}
```

**Nota di versione (approfondimento):** la documentazione corrente segnala che manual Extended Thinking non supporta any/tool e che alcuni modelli li rifiutano anche senza tale modalità. Dove supportato, il forcing può saltare il thinking; usa auto con istruzioni esplicite quando serve ragionamento prima della scelta. Non memorizzare una matrice di modelli destinata a cambiare. \[3,5\]

## Quando scegliere quale modalità?

auto per interazioni aperte; none per una risposta puramente testuale senza strumenti; any/tool quando è necessario un passaggio strutturato e la configurazione lo supporta. La modalità non autorizza un’azione e non garantisce da sola la verità dei valori.

**APPROFONDIMENTO IMPLEMENTATIVO**

## 5.1 Estrazione strutturata con Tool Use

Riprendiamo il capitolo 1. Vogliamo estrarre da un referto nome dell’esame, data e risultato. Definiamo un tool come interfaccia di estrazione, senza dover necessariamente chiamare un servizio esterno.

```
{
  "name": "extract_exam_data",
  "description": "Extract structured exam data.",
  "input_schema": {
    "type": "object",
    "properties": {
      "exam_name": {
        "type": "string"
      },
      "date": {
        "type": "string"
      },
      "result": {
        "type": "string"
      }
    },
    "required": [
      "exam_name",
      "date",
      "result"
    ]
  }
}
```

```
{
  "tool_choice": {
    "type": "tool",
    "name": "extract_exam_data"
  }
}
```

Leggiamo gli argomenti del tool\_use. Se l’estrazione termina lì, non serve eseguire una funzione fittizia. Se proseguiamo la conversazione contenente il tool\_use, dobbiamo rispettare il protocollo e restituire un tool\_result.

## Strict Tool Use e Structured Outputs

Forzare la selezione non equivale a imporre lo schema. Nei casi supportati strict: true vincola gli input del tool allo schema supportato; occorre rispettare il sottoinsieme JSON Schema, ad esempio additionalProperties: false per gli oggetti. Per una risposta JSON finale, Structured Outputs (output\_config.format) è una funzionalità distinta. \[6–7\]

| **Controllo** | **Garantisce** | **Non garantisce** |
| --- | --- | --- |
| tool\_choice | Scelta del tool (se supportato) | Correttezza dei valori |
| strict: true | Conformità allo schema supportato | Verità, autorizzazione |
| Structured Outputs | Forma della risposta JSON | Fedeltà alla fonte |
| Validazione backend | Regole codificate | Qualità semantica non testata |

Un referto può non contenere la data. Lo schema dimostrativo richiede una stringa, quindi in produzione occorre definire esplicitamente null o una politica per dati mancanti. Non inventare una data solo per rispettare lo schema.

**FONDAMENTI**

## 6. Parallel Tool Use: più chiamate

Un singolo turno può contenere più blocchi tool\_use. L’utente chiede di confrontare lo stato delle prenotazioni 12345 e 67890. Claude potrebbe produrre:

```
{
  "role": "assistant",
  "stop_reason": "tool_use",
  "content": [
    {
      "type": "tool_use",
      "id": "toolu_001",
      "name": "get_appointment",
      "input": {
        "appointment_id": "12345"
      }
    },
    {
      "type": "tool_use",
      "id": "toolu_002",
      "name": "get_appointment",
      "input": {
        "appointment_id": "67890"
      }
    }
  ]
}
```

Il backend controlla entrambi gli accessi, esegue le letture indipendenti e restituisce entrambi i risultati all’interno dello stesso messaggio user:

```
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_001",
      "content": "{\"status\":\"CONFIRMED\"}"
    },
    {
      "type": "tool_result",
      "tool_use_id": "toolu_002",
      "content": "{\"status\":\"CANCELLED\"}"
    }
  ]
}
```

Claude può confrontare i due stati. Le associazioni avvengono tramite ID, non tramite ordine di completamento. Se una chiamata fallisce, restituisci comunque il relativo risultato di errore; non omettere il blocco. \[2,8\]

La simultaneità è una decisione del runtime. Anche se Claude genera più richieste nello stesso turno, un dispatcher sincrono potrebbe eseguirle una per volta. Le dipendenze e il carico dei servizi determinano il parallelismo effettivo.

**FONDAMENTI**

## 6.1 Dipendenze e latenza



![](assets/it/chapter-03/image5.png)

Figura 5. Due letture possono essere concorrenti; risolvere un ID, leggere le prenotazioni e cancellarne una richiede una sequenza e controlli prima della scrittura.

Una chiamata che necessita del risultato di un’altra deve attendere. Anche chiamate con input indipendenti possono richiedere coordinamento se modificano lo stesso stato.



![](assets/it/chapter-03/image6.png)

Figura 6. Due chiamate da 3 e 2 secondi richiedono 5 secondi in serie e idealmente 3 in concorrenza.

```
for tool in tool_calls:
    execute(tool)

# Concurrent execution (async-compatible tools)
results = await asyncio.gather(
    execute_async(tool_a),
    execute_async(tool_b)
)
```

L’overhead, le quote e i limiti del servizio possono ridurre il vantaggio. asyncio.gather è un esempio implementativo; ciò che conta per l’esame è distinguere dipendenza, raggruppamento e concorrenza.

**APPROFONDIMENTO IMPLEMENTATIVO**

## 6.2 Custom Batch Tool e Message Batches

Il corso Claude with Google Cloud citato dal manuale mostra un Custom Batch Tool che accetta una lista di operazioni. È una scelta di interfaccia: una sola chiamata al tool raggruppa più invocazioni interne.

```
{
  "name": "batch_execute",
  "input": {
    "invocations": [
      {
        "name": "get_appointment",
        "arguments": {
          "appointment_id": "12345"
        }
      },
      {
        "name": "get_appointment",
        "arguments": {
          "appointment_id": "67890"
        }
      }
    ]
  }
}
```

| **Concetto** | **Significato** |
| --- | --- |
| Parallel Tool Use | Claude genera più chiamate nello stesso turno. |
| Custom Batch Tool | Un tool raggruppa diverse operazioni del backend. |
| Message Batches API | Elaborazione asincrona di più richieste al modello. |

Il loop for sincrono mostrato nel tutorial raggruppa le operazioni ma le esegue una dopo l’altra. La concorrenza effettiva richiede un runtime concorrente, se le operazioni lo consentono.

## Incoerenza nel tutorial originale

Il manuale (p. 13) segnala che arguments è dichiarato oggetto JSON, ma il tutorial chiama json.loads su di esso come fosse una stringa. Se è già un dizionario Python, non occorre decodificarlo. Questa osservazione è riportata dal manuale; il notebook originale non è stato riesaminato per questa revisione.

```
# If arguments is an object:
args = invocation["arguments"]
# Do not call json.loads(args) on a dictionary.
```

**Da ricordare:** non confondere batching di tool, concorrenza del runtime e API di elaborazione batch delle richieste al modello. Non delegare un dispatcher batch a nomi arbitrari: valida ogni operazione.

**FONDAMENTI**

## 7. Error Handling e recovery

Un fallimento del tool non deve necessariamente terminare l’interazione. is\_error: true informa Claude che l’operazione non è riuscita; il modello può correggere gli input, chiedere dati mancanti o fermarsi. \[2\]

Esempio: «Ricordami di chiamare il cliente domani alle 10». Il tool richiede il fuso orario, ma Claude lo omette. Le date sono illustrate assumendo il 3 dicembre 2026.

```
{
  "type": "tool_use",
  "id": "toolu_003",
  "name": "create_reminder",
  "input": {
    "datetime": "2026-12-04T10:00:00",
    "message": "Chiamare il cliente"
  }
}
```

```
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_003",
      "is_error": true,
      "content": "Invalid datetime. A timezone offset is required."
    }
  ]
}
```

Claude recupera il fuso da una fonte autorizzata oppure lo chiede all’utente. Se accertato che sia +01:00, può riprovare con un nuovo ID:

```
{
  "type": "tool_use",
  "id": "toolu_004",
  "name": "create_reminder",
  "input": {
    "datetime": "2026-12-04T10:00:00+01:00",
    "message": "Chiamare il cliente"
  }
}
```

È un recoverable error. Il successo va comunicato soltanto dopo la conferma del tool. Un errore utile espone una motivazione azionabile, non segreti, credenziali o stack trace interni.

**FONDAMENTI**

## 7.1 Classificare gli errori

## Errori utili e generici

| **Poco utile** | **Informativo** |
| --- | --- |
| Error | Missing required timezone offset |
| Invalid input | appointment\_id must be a non-empty string |
| Failed | Appointment already cancelled |
| Server error | Service temporarily unavailable |

## Strategia di recovery

| **Errore** | **Comportamento appropriato** |
| --- | --- |
| Argomento non valido | Correggere e rivalidare. |
| Informazione mancante | Recuperarla o chiedere all’utente. |
| Record non trovato | Fallback consentito o risposta di assenza. |
| Accesso negato | Rispettare il divieto, non aggirarlo. |
| Indisponibilità temporanea | Retry limitato, se appropriato. |
| Timeout in scrittura | Verificare lo stato prima di riprovare. |

Un retry ha senso se l’errore è transitorio, se è cambiato un input errato o se sono disponibili nuove informazioni. Un errore permanente o una serie di tentativi identici richiede stop, fallback o escalation. Il runtime deve imporre limiti, non semplicemente chiedere al modello di non ripetere troppo.

Esempio del manuale: una consegna senza data disponibile impedisce di determinare con certezza l’idoneità al reso; una risposta condizionale o una richiesta di chiarimento è più utile di un successo inventato.

**FONDAMENTI**

## 8. Timeout, Retry e Idempotency

Un esempio enterprise: Claude richiede create\_payment(appointment\_id="12345", amount=50.00). Il backend chiama il servizio di pagamento; dopo 30 secondi riceve un timeout. Il pagamento è stato eseguito? Non lo sappiamo: il servizio potrebbe aver completato l’operazione, ma la risposta potrebbe essere andata persa.

```
create_payment(appointment_id="12345", amount=50.00)
```



![](assets/it/chapter-03/image7.png)

Figura 7. Il timeout è un errore di comunicazione, non una prova di mancata scrittura.

## Idempotency Key

```
POST /payments
Idempotency-Key: payment-xyz-001
```

Il runtime assegna una chiave stabile all’operazione logica, registra lo stato UNKNOWN in caso di timeout, consulta lo stato dell’operazione e riprova solo secondo il contratto del servizio, usando la stessa chiave. Il destinatario deve supportare effettivamente l’idempotenza; non è una garanzia ottenuta aggiungendo un header arbitrario.

| **ID** | **Scopo** |
| --- | --- |
| tool\_use\_id | Collega il tool\_result alla singola chiamata del modello. |
| Idempotency Key | Evita effetti duplicati della stessa operazione logica. |

Un nuovo tool\_use può avere un nuovo ID, ma la chiave della stessa operazione logica deve rimanere stabile. Questo vale per pagamenti, check-in e resi. Il successo deve provenire da una conferma verificata.

**FONDAMENTI**

## 9. Sicurezza, validazione e autorizzazione

«Mostrami le prenotazioni del paziente 99999». Claude potrebbe generare una richiesta sintatticamente perfetta; questo non prova che l’utente sia autorizzato a leggere quel paziente.

```
{
  "type": "tool_use",
  "id": "toolu_005",
  "name": "get_patient_appointments",
  "input": {
    "patient_id": "99999"
  }
}
```



![](assets/it/chapter-03/image8.png)

Figura 8. Controlli del runtime: autenticazione a monte, autorizzazione, regole funzionali e approvazione quando richiesta. Solo dopo si esegue.

## Tool Allowlist: dispatcher esplicito

Evitare l’esecuzione dinamica di nomi arbitrari: eval(tool\_name)(\*\*arguments) è un esempio insicuro da non usare. Preferire un registro esplicito e rifiutare i nomi non autorizzati.

```
TOOL_REGISTRY = {
    "get_appointment": get_appointment,
    "get_available_slots": get_available_slots,
    "cancel_appointment": cancel_appointment
}
```

## Authorization: identità dal runtime

```
def get_appointment(appointment_id, current_user):
    authorize(current_user, appointment_id)
    return database.get_appointment(appointment_id)
```

current\_user proviene dalla sessione autenticata, non da Claude. Il backend autorizza l’accesso alla specifica risorsa; non basta che l’identificativo sia plausibile.

**FONDAMENTI**

## 9.1 Regole funzionali e trust boundaries

Un utente autenticato e autorizzato può comunque richiedere un’azione non valida: per esempio cancellare una prestazione già erogata. Il sistema deve controllare lo stato reale, indipendentemente da ciò che Claude propone.

| **Controllo** | **Esempio** |
| --- | --- |
| Tool allowlist | La funzione è esposta e consentita? |
| Schema validation | L’ID è una stringa? |
| Authentication | Chi è l’utente? |
| Authorization | Può cancellare questa prenotazione? |
| Business validation | La prenotazione è ancora cancellabile? |
| Human approval | L’utente ha confermato, se richiesto? |

System Prompt di esempio: «Non cancellare mai una prestazione senza autorizzazione». È un’istruzione utile, non un controllo di sicurezza deterministico. L’applicazione deve verificare l’identità, l’autorizzazione, le condizioni di business e, ove necessaria, l’approvazione prima di invocare il servizio.

## Tool result come dati non attendibili

Un tool può restituire testo da un sito, un documento o un servizio esterno. Anche un risultato strutturalmente valido può contenere istruzioni ostili (indirect prompt injection). Mantieni tali contenuti nel confine dei dati, non trasformarli in system prompt o in autorizzazioni. Riduci i privilegi e applica le policy al momento dell’azione. \[2\]

**Da ricordare:** autenticazione, autorizzazione, validazione sintattica, validazione semantica e human-in-the-loop risolvono problemi differenti. Strict Tool Use e Prompt Engineering non sostituiscono queste garanzie.

**APPROFONDIMENTO IMPLEMENTATIVO**

## 10. Fine-grained Tool Streaming

Gli input dei tool possono essere trasmessi progressivamente, oltre al testo. Immagina write\_file che riceve filename e content con 10.000 parole. Normalmente il servizio effettua buffering degli input; lo streaming fine-grained riduce l’attesa del primo frammento di un parametro lungo. \[9\]

```
{
  "name": "write_file",
  "input": {
    "filename": "report.txt",
    "content": "...un testo di 10000 parole..."
  }
}
```



![](assets/it/chapter-03/image9.png)

Figura 9. Versione statica del simulatore. I primi cinque frammenti non costituiscono un JSON completo.

| **Standard Tool Streaming** | **Fine-grained Tool Streaming** |
| --- | --- |
| Buffering e validazione degli input lato API. | Frammenti anticipati senza quella validazione. |
| Maggiore attesa iniziale. | Minore latenza al primo frammento. |
| Gestione normalmente più semplice. | JSON parziale o non valido da gestire. |

Non eseguire una scrittura irreversibile su un frammento. Accumula gli argomenti, gestisci errori di parsing e troncamenti (max\_tokens), valida lo schema e autorizza prima di eseguire. Eventi raw e helper SDK non sono equivalenti.

**Nota di versione:** fine\_grained=True è un helper del tutorial, non un parametro universale di messages.create. La documentazione corrente indica eager\_input\_streaming: true sul Custom Tool e streaming abilitato nella richiesta. Verificare sempre provider e versione; il nome del campo non è il principio centrale per l’esame. \[9\]

**FONDAMENTI**

## 11. Client Tools e Server Tools

Distingui chi definisce il contratto e chi esegue l’operazione. “Built-in” può significare uno schema predefinito da Anthropic, non necessariamente esecuzione gestita. \[1,10\]



![](assets/it/chapter-03/image10.png)

Figura 10. Tre combinazioni di contratto ed esecuzione.

| **Tool** | **Schema** | **Esecuzione** |
| --- | --- | --- |
| Custom Tool | Sviluppatore | Applicazione |
| Text Editor | Anthropic | Runtime client |
| Computer Use | Anthropic | Runtime client |
| Web Search | Anthropic | Provider |
| Code Execution (server) | Anthropic | Sandbox provider |

## Computer Use

Claude propone un click o un input di tastiera; l’ambiente controllato lo esegue e restituisce un’osservazione, ad esempio uno screenshot. Il modello sceglie quindi il passo seguente. È un Tool Use Loop con risultati anche visivi. Nelle versioni recenti alcuni toolset richiedono campi aggiuntivi (es. toolset\_name nei risultati dei membri): seguire il contratto specifico, non il JSON semplificato del Custom Tool. \[2,10\]

## Web Search e Code Execution

I Server Tools sono eseguiti dal provider: non devi costruire un motore di ricerca o un sandbox client. La risposta può contenere server\_tool\_use, blocchi di risultato dedicati e citazioni. Il provider gestisce il ciclo interno; alcune condizioni possono richiedere una continuazione della richiesta. Non inviare tool\_result client per invocazioni gestite dal provider.

**FONDAMENTI**

## 12. Tool Use e calcoli deterministici

«Ricordami di contattare il cliente fra tre giorni alle 15». Il modello interpreta la richiesta, ma leggere l’orario effettivo e calcolare una data sono operazioni che il codice può eseguire in modo deterministico. Il manuale utilizza proprio il progetto promemoria per illustrare questa divisione del lavoro.



![](assets/it/chapter-03/image11.png)

Figura 11. Il modello interpreta; strumenti e runtime calcolano e scrivono.

Se il processo è noto, un unico tool può eseguire internamente i tre passaggi. Non occorre imporre tre round trip al modello. Per un orario locale, codice e policy devono chiarire fuso, calendario e possibili transizioni dell’ora legale.

| **Claude** | **Codice deterministico** |
| --- | --- |
| Comprendere la richiesta | Calcolare date |
| Interpretare un documento | Calcolare importi |
| Individuare informazioni pertinenti | Eseguire query SQL |
| Selezionare un’operazione | Verificare autorizzazioni |
| Spiegare un risultato | Applicare regole transazionali |

Il modello offre flessibilità semantica; i sistemi tradizionali forniscono controlli e calcoli ripetibili. La soluzione più semplice che soddisfa i requisiti è preferibile a una catena di tool non necessaria.

## Esempio del manuale: reso di un ordine

Leggi ordine e policy in parallelo se indipendenti, verifica la proprietà dell’ordine, poi calcola l’idoneità con entrambe le informazioni. Consenti l’invio solo con idoneità e approvazione registrate. In caso di timeout, verifica l’esito tramite la chiave di idempotenza prima di riprovare. Se manca la data di consegna, usa un fallback informativo, non una conferma inventata.

**FONDAMENTI**

## 13. Esempio end-to-end: riprogrammare una visita

«Vorrei anticipare la mia visita cardiologica alla prima data disponibile». Il backend espone tool per lettura e scrittura, ma protegge le operazioni che modificano lo stato. Tutti i dati sono fittizi.

| **Tool** | **Funzione** | **Effetto** |
| --- | --- | --- |
| get\_appointments | Recupera prenotazioni | Lettura |
| get\_available\_slots | Cerca disponibilità | Lettura |
| get\_reschedule\_policy | Recupera regole | Lettura |
| reschedule\_appointment | Modifica la prenotazione | Scrittura |
| get\_operation\_status | Verifica esito | Lettura |



![](assets/it/chapter-03/image12.png)

Figura 12. La freccia segue un percorso a serpentina; la scrittura è subordinata ai controlli e alla conferma registrata.

Il backend autentica l’utente. Claude richiede get\_appointments e get\_reschedule\_policy, che possono essere eseguiti in parallelo se indipendenti. Riceve la visita del 10 dicembre e le regole applicabili. Richiede get\_available\_slots e ottiene uno slot il 7 dicembre.

L’utente conferma lo spostamento; l’applicazione registra l’approvazione. Claude richiede reschedule\_appointment. Il backend verifica nuovamente autorizzazioni, approvazione, stato attuale e idempotenza, quindi esegue. Se il servizio va in timeout, consulta get\_operation\_status. Solo dopo l’esito confermato Claude comunica: «La visita è stata spostata al 7 dicembre».

Il modello gestisce l’interazione e propone operazioni. Il runtime conserva la responsabilità dell’esecuzione, dello stato e della sicurezza.

**RIPASSO**

## 14. Matrice decisionale per lo studio

Prima di intervenire, individua la causa. Una risposta errata non implica necessariamente un modello insufficiente o un prompt debole.

| **Problema** | **Intervento da valutare** |
| --- | --- |
| Claude seleziona il tool sbagliato | Description e distinzione tra tool. |
| Argomenti malformati | Schema, Strict Tool Use e validazione. |
| Tool necessario non utilizzato | Prompt, description, tool\_choice supportato. |
| Risultati non ricevuti correttamente | Controllare il Tool Use Loop. |
| Esegue solo il primo tool | Iterare su tutti i content blocks. |
| Risultati associati male | Controllare tool\_use\_id. |
| Ripete sempre la chiamata | Error Handling e limiti. |
| Letture indipendenti lente | Parallel Tool Use e runtime concorrente. |
| Operazioni duplicate | Idempotency e verifica stato. |
| Dati non autorizzati | Authorization lato backend. |
| Azioni senza approvazione | Human-in-the-loop applicato dal runtime. |
| Successo inventato | Verificare Tool Result e stato reale. |
| Input lunghi arrivano lentamente | Fine-grained Tool Streaming. |

## 15. Checkpoint del manuale

Claude restituisce due tool call, ma il dispatcher esegue solo la prima e restituisce il risultato come testo assistant. Cosa bisogna cambiare?

È un errore di protocollo, non di capacità del modello. Conserva il messaggio assistant completo; itera su tutti i tool\_use; valida e autorizza ogni chiamata; restituisci un tool\_result per ciascuna nel messaggio user successivo, associato al rispettivo ID; continua il ciclo. Non modificare la temperatura per risolvere questo problema.

**RIPASSO**

## 16. Scheda di ripasso



![](assets/it/chapter-03/image13.png)

Figura 13. La decisione del modello è probabilistica; il runtime applica i controlli previsti.

| **Concetto** | **Principio** |
| --- | --- |
| Tool Schema | Interfaccia, non implementazione. |
| Tool Use | Richiesta generata dal modello. |
| Tool Result | Esito effettivo del runtime. |
| Tool Loop | Decisione, esecuzione, osservazione ripetute. |
| Tool Choice | Controlla libertà di selezione. |
| Parallel Tool Use | Raggruppa chiamate indipendenti. |
| Error Handling | Recovery controllato. |
| Idempotency | Previene effetti duplicati se implementata. |
| Security | Applicata dal runtime, non dal prompt. |

## Collegamento agli altri capitoli

| **Capitolo** | **Responsabilità** |
| --- | --- |
| 1 – Messages API | Comunicare con Claude. |
| 2 – Prompt Engineering | Istruire e valutare Claude. |
| 3 – Tool Use | Richiedere operazioni. |
| 4 – RAG | Fornire conoscenze pertinenti. |
| 5 – Agents | Scegliere dinamicamente il percorso. |
| 6 – MCP | Standardizzare integrazioni. |

**Tool selection is a proposal, not an authorization.** Il modello propone; l’applicazione valida, autorizza, esegue e verifica.

**RIPASSO**

## Fonti e perimetro del capitolo

Fonte di partenza: Architect-Foundations-Study-Handbook-IT-aggiornato.pdf, capitolo 3, pp. 11–14, inclusa la scheda Foundations 04 a p. 12. La struttura è ampliata con gli esempi della spiegazione didattica precedente: IRIS, prenotazioni, promemoria, pagamenti, JSON e Python. I diagrammi sono ricostruzioni statiche originali delle visualizzazioni interattive.

Documentazione ufficiale Anthropic consultata il 3 dicembre 2026 per verificare la semantica della Messages API, le modalità di scelta e le funzionalità soggette a versione.

**\[1\] How tool use works
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works

**\[2\] Handle tool calls
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls

**\[3\] Define tools
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools

**\[4\] Tool runner (SDK)
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner

**\[5\] Thinking
**https://platform.claude.com/docs/en/build-with-claude/thinking

**\[6\] Structured outputs
**https://platform.claude.com/docs/en/build-with-claude/structured-outputs

**\[7\] Strict tool use
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use

**\[8\] Parallel tool use
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use

**\[9\] Fine-grained tool streaming
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming

**\[10\] Tool reference
**https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference

**Perimetro:** gli approfondimenti (pseudocodice, asyncio, Batch Tool personalizzato, Strict Tool Use, dettagli API dello streaming e varianti di toolset) completano la comprensione pratica; non costituiscono un elenco di obiettivi ufficiali. Non è stato verificato un blueprint d’esame per attribuire peso o presenza a singole funzionalità. Gli esempi non sono stati eseguiti su IRIS o sulle API; sono contratti illustrativi, con ID, date e dati fittizi.

![Scheda Foundations 04: eseguire il ciclo completo degli strumenti](../study-diagrams/full-course/images/04-foundations-tool-loop.png)

# 4. RAG, ricerca ibrida e qualità del contesto

## Il contesto: rispondere usando una raccolta di documenti aziendali

Il negozio ha molte politiche di reso, diverse per prodotto e versione. Il cliente chiede «Le cuffie rigenerate seguono la regola RMA-42?». La risposta deve derivare dai documenti del negozio, che possono essere sconosciuti al modello o essere stati aggiornati dopo il suo addestramento.

RAG significa **Retrieval-Augmented Generation**, cioè generazione assistita da recupero di informazioni. Il programma cerca i passaggi utili nella raccolta, li inserisce nella richiesta a Claude e gli chiede di rispondere usando quelle fonti. La ricerca avviene prima della risposta: scrivere soltanto «usa i documenti aziendali» non fornisce al modello accesso alla raccolta.

```text
Domanda del cliente
  -> ricerca nei documenti accessibili
  -> estratti selezionati con ID e fonte
  -> richiesta a Claude: domanda + estratti + istruzioni
  -> risposta basata sugli estratti
```

Il recupero può essere implementato dal backend oppure esposto come tool. In entrambi i casi, è il testo recuperato a fornire il contenuto della risposta. RAG non aggiorna i pesi del modello e non assicura che i passaggi trovati siano sufficienti: se manca l'eccezione pertinente, Claude può ricevere una fonte incompleta.

## Prima scelta: documenti completi o recupero di estratti?

Se pochi documenti entrano nella finestra di contesto a un costo accettabile, passarli per intero è un buon punto di partenza: eviti gli errori introdotti dalla selezione degli estratti. La RAG diventa utile con raccolte ampie, documenti troppo lunghi o quando vuoi ridurre il contesto inviato a ogni richiesta. Introduce però acquisizione, indicizzazione e una possibile causa aggiuntiva di errore: la risposta può essere sbagliata perché le informazioni necessarie non sono mai state recuperate.

Scegli il sistema che raggiunge la qualità richiesta con complessità, latenza e costi sostenibili. Analizza separatamente il recupero delle informazioni e la generazione della risposta.

## Preparazione dei documenti e gestione delle richieste

La fase offline prepara i documenti, li divide in porzioni (chunk) e li indicizza. Quando arriva una domanda, il sistema recupera i candidati, li ordina, seleziona gli estratti pertinenti, costruisce il prompt e genera la risposta.

Accanto al vettore, conserva il testo originale o un riferimento da cui recuperarlo: il generatore ha bisogno del contenuto della fonte, non soltanto della sua rappresentazione numerica.

Gli embedding delle domande e dei documenti devono appartenere a spazi compatibili. Alcuni modelli di embedding distinguono esplicitamente gli input di tipo query da quelli di tipo documento. Il provider degli embedding è distinto dal modello generativo: i corsi usano VoyageAI; non è un'operazione svolta implicitamente da Claude.

### Che cosa sono chunk, embedding e indice

Un **chunk** è una porzione del documento, per esempio una clausola. Un **embedding** è una lista di numeri prodotta da un modello che rappresenta proprietà del testo utili a confrontarne il significato. Un **indice** è una struttura organizzata per cercare rapidamente fra molti elementi. L'indice vettoriale confronta embedding; l'indice lessicale cerca termini.

Durante la preparazione, il backend può salvare una voce come questa:

```json
{
  "chunk_id": "resi-v3-c7",
  "documento": "politica-resi-v3",
  "sezione": "Ricondizionati",
  "testo": "La regola RMA-42 si applica anche alle cuffie ricondizionate.",
  "embedding": [0.12, -0.07, 0.31]
}
```

I tre numeri sono un'illustrazione inventata, non un embedding da usare: i vettori reali hanno la dimensione prevista dal modello scelto. Quando arriva la domanda, il programma ne calcola l'embedding compatibile e cerca i vettori più simili. Recupera poi i testi associati ai risultati. Claude riceve i testi leggibili, non deve ricostruire il documento dai numeri.

La fase **offline**, o di indicizzazione, si svolge quando acquisisci o aggiorni i documenti. La fase **online** si svolge quando il cliente fa una domanda. Se il documento cambia ma l'indice resta vecchio, la ricerca continua a offrire la versione precedente: aggiornare i file da soli non aggiorna automaticamente l'indice.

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

### Come funzionano le strategie di suddivisione

Supponi che un documento dica «Il reso è ammesso entro 30 giorni. Questa regola non vale per i prodotti personalizzati». Un taglio fra le due frasi può restituire la regola senza l'eccezione.

- **Dimensione fissa:** tagli dopo una quantità prestabilita di testo, spesso misurata in token. È facile controllare la lunghezza, ma il confine può cadere fra regola ed eccezione.
- **Frasi con sovrapposizione:** raggruppi frasi intere e ripeti alcune frasi finali nel chunk seguente. Così un riferimento vicino al confine ha più probabilità di restare leggibile, al costo di duplicare contenuto.
- **Struttura del documento:** usi titoli e sezioni per tenere insieme, per esempio, la clausola e i suoi commi. Se una sezione è troppo lunga, devi comunque suddividerla preservando titolo e riferimenti.
- **Segmentazione semantica:** analizzi il cambiamento di argomento fra porzioni di testo e collochi i confini dove il contenuto cambia. La qualità dipende da come riconosci quei cambiamenti sul tuo corpus.

Per scegliere, controlla se i chunk recuperati contengono le informazioni necessarie per interpretare la risposta, non soltanto se hanno la dimensione desiderata.

## Ricerca semantica, lessicale e fusione dei risultati

La ricerca vettoriale trova somiglianze di significato e collega formulazioni diverse dello stesso concetto. È meno affidabile quando la domanda dipende da un identificativo preciso, come `INC-2023-Q4-011`. BM25 usa corrispondenze lessicali, rarità e frequenza dei termini e normalizzazione per lunghezza del documento: può recuperare l'identificativo anche se l'embedding ne rappresenta male il significato.

La similarità del coseno misura l'angolo tra vettori: per vettori non nulli, è il prodotto scalare diviso per il prodotto delle loro norme. Valori più alti indicano maggiore somiglianza. La distanza del coseno, calcolata come `1 - similarità`, assegna invece valori più bassi ai risultati più vicini. Una similarità elevata non è la probabilità che la risposta sia corretta. Normalizzazione e intervalli dei valori dipendono dal modello: l'intervallo illustrato nel corso non è una proprietà universale.

La ricerca ibrida interroga entrambi gli indici e fonde i risultati. Non sommare direttamente i punteggi del coseno e quelli di BM25, perché usano scale diverse.

### Due ricerche sulla stessa domanda

Nella domanda «RMA-42 per dispositivi rigenerati», il codice `RMA-42` richiede precisione sul testo; «rigenerati» può invece corrispondere al termine «ricondizionati» usato dal documento. La ricerca lessicale assegna rilevanza usando i termini e le loro proprietà nella raccolta. Quella vettoriale confronta la rappresentazione numerica della domanda con quella dei chunk. La ricerca ibrida usa entrambe per ridurre i limiti di ciascuna.

Esempio di classifiche inventate:

| Posizione | Ricerca lessicale | Ricerca vettoriale |
| --- | --- | --- |
| 1 | C1: codice RMA-42 | C3: resi dei ricondizionati |
| 2 | C2: RMA-42 per cuffie ricondizionate | C2: RMA-42 per cuffie ricondizionate |
| 3 | C4: archivio codici RMA | C5: assistenza cuffie |

La fusione assegna un punteggio a ogni ID candidato usando le due classifiche. La formula RRF sotto premia un risultato presente in buone posizioni in entrambe, come C2. Non misura se il contenuto è vero o se la politica è ancora in vigore: versione e pertinenza vanno controllate separatamente.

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

### Prima e dopo: che cosa cambia nelle due tecniche

**Reranking.** La prima ricerca restituisce C1, C2 e C3. Un componente riceve domanda e testi candidati e produce, per esempio, `["C2", "C3", "C1"]`. Il backend recupera quei testi nell'ordine indicato e seleziona quelli che entrano nel prompt. Il contenuto di C2 non viene riscritto: cambia la priorità. Il componente può essere un modello dedicato o, come nel corso, una chiamata a Claude con un compito di ordinamento.

**Contextual retrieval.** Un chunk originale contiene soltanto «Questa eccezione si applica anche a tali dispositivi». Prima di indicizzarlo, il sistema legge il documento pertinente e può aggiungere «Questo passaggio riguarda la regola RMA-42 per le cuffie ricondizionate della politica resi v3». Il testo aggiunto rende più facile trovare il chunk con una domanda specifica. Deve essere giustificato dal documento e conservato come annotazione distinta dall'originale. Questa elaborazione avviene all'acquisizione, mentre il reranking avviene sulla domanda corrente, dopo la ricerca.

La [presentazione Anthropic del contextual retrieval](https://www.anthropic.com/research/contextual-retrieval) illustra questa distinzione fra recupero, contesto dei chunk e riordinamento.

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

**La richiesta finale al generatore.** Dopo il recupero, il backend può costruire un messaggio simile a questo:

```text
Istruzione: rispondi usando gli estratti; se non bastano, dichiaralo.
Domanda: la regola RMA-42 vale per le cuffie rigenerate?
Fonte C2, politica resi v3, sezione Ricondizionati:
"La regola RMA-42 si applica anche alle cuffie ricondizionate."
```

Una risposta attesa è «Sì, secondo la sezione Ricondizionati della politica v3 [C2]». `[C2]` qui è un riferimento didattico gestito dall'applicazione, non un blocco di citazione nativo dell'API. Il backend deve collegarlo alla fonte reale. Il generatore è l'ultimo passaggio: documenti preparati male, filtri errati o candidati esclusi prima di questo punto richiedono interventi a monte.

## Esempio svolto: trovare un'eccezione tramite il suo codice

Un cliente chiede informazioni su «RMA-42 per dispositivi rigenerati». La ricerca lessicale può trovare il codice esatto della politica di reso; quella vettoriale può trovare le sezioni che parlano di «prodotti ricondizionati». Assegna ID stabili ai documenti o ai chunk di entrambi gli insiemi e fondi le classifiche. Nella Reciprocal Rank Fusion, ogni risultato contribuisce con `1 / (k + rank)` in ciascuna lista in cui compare. Con `k = 60`, una clausola seconda in entrambe le liste riceve `2/62`, più di `1/61`, ottenuto da una clausola prima in una sola lista. L'esempio mostra perché l'accordo fra le ricerche viene premiato. Scegli e valuta i parametri sulle tue domande reali.

Presta attenzione ai confini fra le sezioni. Se la regola generale è in un chunk e l'eccezione nel successivo, conserva la sezione in un unico chunk oppure carica anche il testo adiacente. Prima del reranking, verifica che il recupero includa i candidati necessari: riordinarli non può far comparire un'eccezione mai recuperata. Registra le informazioni attese, i candidati trovati, il contesto finale e la citazione finale. Se la clausola corretta arriva al modello, ma la risposta interpreta male la regola, indaga l'aderenza alle fonti o il ragionamento. Se manca già dai candidati, controlla indicizzazione, filtri e recupero prima di cambiare il prompt.

## Domanda di verifica

La ricerca ibrida trova la clausola corretta al dodicesimo posto, ma nel prompt entrano soltanto i primi tre chunk. Conviene intervenire subito con il contextual retrieval? Non necessariamente: valuta prima l'ordinamento, il numero di candidati e il reranking. Se la clausola non compare nemmeno fra i candidati, il solo reranking non può risolvere il problema.

## Fonti

[introducing retrieval augmented generation](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/044-introducing-retrieval-augmented-generation.md) · [text chunking strategies](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/045-text-chunking-strategies.md) · [text embeddings](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/046-text-embeddings.md) · [bm25 lexical search](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/049-bm25-lexical-search.md) · [a multi index rag pipeline](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/050-a-multi-index-rag-pipeline.md) · [reranking results](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/053-reranking-results.md) · [contextual retrieval](https://github.com/pietrodileo/Claude-notes/blob/main/Claude%20Certified%20Architect/Foundations/Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/054-contextual-retrieval.md)

Le pagine delle lezioni includono sottotitoli e riferimenti temporali, dove disponibili.

# 5. Flussi di lavoro e agenti: quanta autonomia serve?

## Il contesto: decidere chi sceglie i passaggi del servizio

Ora sai chiamare Claude, recuperare documenti ed eseguire tool. Devi decidere come collegare queste attività. Questa scelta è l'**orchestrazione**: quale componente parte, che cosa riceve e quando il flusso termina. Gli schemi del capitolo descrivono il programma intorno al modello, non nuovi valori di `stop_reason` o formule da scrivere nel prompt.

Per un reso standard, conosci già i passaggi: leggere ordine e politica, verificare requisiti, preparare una risposta. Per un reclamo contraddittorio potresti non sapere in anticipo quali documenti serviranno. La prima situazione si presta a un workflow prestabilito; la seconda può richiedere un agente che scelga la prossima ricerca in base ai risultati.

## La differenza è chi sceglie il percorso

In un workflow, l'applicazione stabilisce il percorso di esecuzione. Può includere decisioni di un LLM, diramazioni e cicli: non deve essere necessariamente lineare. In un agente, il modello sceglie dinamicamente come usare gli strumenti per raggiungere un obiettivo.

Il numero di chiamate non basta a distinguerli. Una sola chiamata a uno strumento non rende agentica un'architettura; una pipeline di dieci chiamate può essere interamente predefinita. Chiediti chi decide il passo successivo e in base a quali osservazioni.

Parti dal sistema più semplice che soddisfa il compito. Se il processo è noto, un workflow è più facile da testare, monitorare e delimitare. Gli agenti offrono flessibilità quando compiti e percorsi sono imprevedibili, ma richiedono più verifiche e introducono latenza e variabilità.

![Scheda Foundations 07: scegliere fra workflow e agente](../study-diagrams/full-course/images/07-foundations-workflows-and-agents.png)

## Gli schemi presentati nel corso

### Come funzionano, con lo stesso caso d'uso

**Chaining: una catena di passaggi dipendenti.** Il programma chiede prima di estrarre i fatti del reclamo, verifica il JSON e poi passa i fatti alla chiamata che scrive la bozza. L'output del primo passaggio diventa l'input del secondo. Se manca l'ID ordine, un controllo intermedio può fermare il flusso invece di lasciare che la bozza lo inventi. Non tutti i passaggi richiedono un LLM: la validazione dello schema è codice.

```text
Reclamo -> estrazione dei fatti -> validazione -> bozza per l'operatore
```

**Parallelizzazione: più lavori indipendenti.** Hai già una bozza e vuoi controllare separatamente aderenza alla politica e tono. Due chiamate ricevono la stessa bozza con istruzioni diverse. Il programma attende i due giudizi e li aggrega. Un ramo non deve conoscere il risultato dell'altro per iniziare. Non è lo stesso caso di una bozza che deve attendere i fatti estratti.

```text
Bozza -> controllo delle fonti --+
      -> controllo del tono ----+-> raccolta dei rilievi
```

**Routing: scegliere un ramo.** Un classificatore riceve «Voglio restituire il prodotto» e restituisce `{"categoria":"reso"}`. Il codice controlla che la categoria esista e attiva la pipeline resi. Per «Il prodotto non si accende», potrebbe scegliere assistenza tecnica. Il classificatore non risolve il caso: sceglie chi lo tratterà. Per categorie ambigue il programma può chiedere un chiarimento o passare a un operatore.

**Evaluator-optimizer: migliorare un risultato tramite feedback.** Un generatore prepara una bozza. Un valutatore riceve bozza, fonti e criteri e segnala, per esempio, «manca il riferimento alla clausola C2». Il generatore rivede la bozza usando quel rilievo. Il ciclo termina al superamento dei criteri o a un limite prefissato. Un voto crescente, senza riscontro nelle fonti, non dimostra un miglioramento.

```text
Bozza -> valutazione -> rilievi -> revisione -> nuova valutazione
```

**Ciclo agentico: scegliere il prossimo passo dopo ogni osservazione.** L'obiettivo è «ricostruisci perché l'ordine risulta consegnato ma il cliente nega di averlo ricevuto». Claude sceglie di leggere l'ordine; vede una firma mancante e decide di consultare il tracking; trova una contraddizione e cerca la comunicazione del corriere. Il backend esegue soltanto le azioni consentite e restituisce le osservazioni. Il percorso dipende da ciò che emerge, entro limiti di tempo, costo e strumenti.

```text
Obiettivo -> osservazione -> decisione -> tool -> risultato
                  ^                              |
                  +------------------------------+
```

Questi esempi applicano la distinzione descritta da Anthropic in [Building effective agents](https://www.anthropic.com/research/building-effective-agents). Possono essere combinati: per esempio un router può scegliere fra un workflow standard e un'indagine agentica delimitata.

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

## Il contesto: riusare un'integrazione fra applicazioni AI

Il negozio conserva le politiche in un archivio documentale. Vuole renderle disponibili sia nella chat clienti sia nell'assistente interno degli operatori. Ogni applicazione potrebbe scrivere un adattatore specifico per l'archivio. Un server MCP può invece esporre un'interfaccia comune che più host compatibili utilizzano.

MCP significa **Model Context Protocol**. Un server MCP è un programma, locale o remoto, che espone funzionalità attraverso il protocollo. Può a sua volta chiamare API del gestionale, leggere file o interrogare un database. Installare il server non carica automaticamente tutti i suoi documenti nella memoria di Claude: l'applicazione deve scoprire e usare le funzionalità pertinenti.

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

### Uno scambio concreto: dalla scoperta alla risposta

Nel nostro scenario, l'host è la chat del negozio e il server MCP documentale espone `cerca_politica`. All'avvio dell'integrazione, il client negozia le capacità supportate con il server e ne ottiene gli strumenti. Il metodo di protocollo è `tools/list`; molti SDK lo espongono con un nome come `list_tools`.

Fra le definizioni ricevute può esserci questo estratto MCP:

```json
{
  "name": "cerca_politica",
  "description": "Cerca nelle politiche accessibili al cliente.",
  "inputSchema": {
    "type": "object",
    "properties": {"query": {"type": "string"}},
    "required": ["query"]
  }
}
```

Nota `inputSchema`: è il nome nel formato MCP. L'host che usa direttamente la Messages API lo adatta a `input_schema` nella definizione del tool per Claude. Non deve inoltrare indiscriminatamente lo stesso JSON a entrambe le interfacce.

Quando il cliente chiede dei ricondizionati, il modello può proporre `tool_use` per `cerca_politica` con `{"query":"resi ricondizionati"}`. L'host inoltra al server una chiamata MCP. Questo esempio mostra un messaggio di protocollo semplificato, non una risposta di Claude:

```json
{
  "jsonrpc": "2.0",
  "id": 7,
  "method": "tools/call",
  "params": {
    "name": "cerca_politica",
    "arguments": {"query": "resi ricondizionati"}
  }
}
```

Il server cerca nell'archivio, applica i controlli previsti e restituisce il contenuto. L'host lo trasforma nel `tool_result` corrispondente e lo invia a Claude. `id: 7` collega richiesta e risposta MCP; il `tool_use_id` della Messages API collega invece chiamata e risultato nella conversazione. Sono due correlazioni distinte che l'integrazione deve mantenere.

La [descrizione ufficiale dell'architettura MCP](https://modelcontextprotocol.io/docs/learn/architecture) separa il protocollo dall'orchestrazione del modello nell'host.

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

### Tools, resources e prompts visti dall'utente

**Tool:** il cliente domanda quali regole valgano; il modello propone la ricerca `cerca_politica`. Il contenuto viene cercato in risposta a una necessità individuata durante il lavoro.

**Resource:** l'operatore sceglie dall'interfaccia il documento «Politica resi v3». L'host conosce l'URI, per esempio `docs://policy/returns-v3`, legge la risorsa tramite `resources/read` e ne inserisce il contenuto nel contesto. Non serve necessariamente che Claude decida una chiamata: la selezione del documento è già stata fatta dall'utente e dall'applicazione.

**Prompt:** l'operatore seleziona il comando «Prepara risposta al cliente», che l'host associa a un template MCP. Tramite `prompts/get`, l'host ottiene messaggi con segnaposto compilati, per esempio domanda e tono. Poi li invia al modello. Il server ha preparato le istruzioni; non ha già generato la risposta finale.

Lo stesso archivio può esporre tutte e tre le interfacce. URI e nomi di questo esempio sono inventati; l'host deve usare quelli effettivamente dichiarati dal server. Un template di risorsa come `docs://policy/{versione}` descrive una famiglia di URI: il client deve scegliere un valore concreto prima di leggere.

## Implementazione e diagnosi dei problemi

Il corso usa l'SDK Python con FastMCP: decoratori, annotazioni di tipo e descrizioni dei campi generano gli schemi e registrano gli strumenti. Verificare i tipi non sostituisce le regole del dominio: un documento può non esistere o non essere accessibile.

MCP Inspector permette di provare schemi, elenchi e chiamate degli strumenti, risorse e prompt senza coinvolgere il modello. Se uno strumento fallisce già nell'Inspector, correggi l'integrazione prima di modificare il prompt. Se funziona, ma il modello sceglie lo strumento sbagliato, esamina descrizioni, sovrapposizioni fra funzionalità e contesto esposto.

**Cosa fanno i decoratori e il trasporto.** In un SDK, un decoratore è un'annotazione applicata a una funzione per registrarla come tool o altra primitiva; i tipi dei parametri aiutano a costruire lo schema. La funzione continua a dover implementare la ricerca reale. Il trasporto è il canale su cui viaggiano i messaggi: con `stdio` un'applicazione avvia tipicamente un processo locale e comunica tramite input e output standard; con un trasporto HTTP supportato raggiunge un servizio. Cambiare canale non cambia il significato di tools, resources e prompts, ma cambia come gestire avvio, connessione e identità.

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

## Il contesto: rendere sostenibile il servizio già funzionante

La chat ora risponde usando ordini e documenti. Devi scegliere il modello, contenere il lavoro ripetuto e gestire input diversi: un testo, un PDF con tabelle o un CSV da analizzare. Devi anche scegliere da quale servizio chiamare Claude. Queste scelte riguardano il costo, il tempo e il modo di eseguire il compito, oltre alla qualità del prompt.

Tieni distinti quattro oggetti: il **modello generativo** produce la risposta; il **contesto** contiene gli input disponibili in quella chiamata; un **file caricato** è un oggetto riutilizzabile del servizio; la **cache** può riusare elaborazione dell'input. Avere uno di questi elementi non implica avere automaticamente gli altri.

## Scegliere il modello in base al compito

I corsi presentano Opus per i compiti complessi e le capacità più avanzate, Sonnet per l'equilibrio fra prestazioni e costo e per la programmazione, Haiku per velocità ed economicità. È un orientamento sulle famiglie di modelli, non una specifica permanente: disponibilità del ragionamento, limiti e prestazioni vanno verificati sull'ID e sulla versione del modello scelto.

Scegli attraverso valutazioni sul compito reale. Può bastare il modello meno costoso che soddisfa i requisiti di qualità e latenza. L'applicazione può instradare i compiti semplici e quelli complessi verso modelli diversi. Anche il router, però, va valutato: se provoca errori e nuovi tentativi, il risparmio può scomparire.

**Nella pratica.** Misura il costo per compito completato correttamente, oltre al prezzo per token. Una chiamata economica può perdere il suo vantaggio se richiede molte iterazioni o correzioni umane.

### Una scelta misurata: classificare oppure risolvere un reclamo

Per classificare «Vorrei restituire l'ordine» fra categorie note, puoi valutare un modello rapido su un insieme di richieste reali anonimizzate. Per ricostruire un reclamo con fonti contraddittorie, puoi confrontare anche un modello più capace. Mantieni gli stessi criteri e misura percentuale di casi risolti, tempo e costo totale.

Supponi, con costi inventati, che il modello A costi 1 unità per richiesta e risolva correttamente 80 casi su 100. Il costo dei 100 tentativi è 100 unità, ma restano 20 casi da correggere o riprocessare. Il modello B costa 2 unità e ne risolve 98. Non basta confrontare 1 e 2: servono anche costo dei recuperi, revisione e impatto degli errori. Se un router manda i casi difficili a B, verifica che sappia davvero riconoscerli.

![Scheda Foundations 09: scegliere il modello e il ragionamento esteso](../study-diagrams/full-course/images/09-foundations-models-and-thinking.png)

## Ragionamento esteso: qualità, tempo e token

La modalità di ragionamento esteso, o extended thinking, assegna più elaborazione prima della risposta. Può migliorare i risultati sui compiti difficili, ma aumenta latenza, token e complessità di gestione della risposta. Il corso consiglia di misurare prima il comportamento del prompt di base e poi verificare se il ragionamento aggiuntivo porta un miglioramento sufficiente.

Le risposte possono includere blocchi di ragionamento, testo finale e blocchi oscurati. Non presumere che tutto sia testo leggibile o che il contenuto mostrato descriva per intero l'elaborazione interna. Quando reinvii i messaggi, conserva senza modifiche i blocchi e le firme richiesti, soprattutto nelle sequenze che usano strumenti.

Nelle modalità con budget esplicito, devi coordinare i token dedicati al ragionamento con `max_tokens`. Modalità, campi e compatibilità variano fra modelli. La funzione di supporto `thinking_budget` del notebook e la sua configurazione dimostrativa non vanno copiate senza verifica. Il corso segnala restrizioni su prefill e temperatura: non combinare funzionalità soltanto perché sembrano compatibili.

Il ragionamento non sostituisce le informazioni mancanti nella ricerca, i calcoli deterministici o la verifica dell'output.

### Quando ha senso provare più ragionamento

Un caso richiede di confrontare tre clausole, ricostruire una sequenza di eventi e individuare contraddizioni. Puoi misurare se una modalità di ragionamento supportata migliora quelle decisioni rispetto alla configurazione di base. Per una semplice estrazione di un ID già esplicito, l'elaborazione aggiuntiva potrebbe non portare benefici utili.

Il budget è una quantità di risorse di generazione, non un numero di righe di spiegazione da chiedere al modello. Nelle modalità manuali compatibili, la richiesta configura il budget; in quelle adattive il modello regola l'elaborazione secondo le opzioni supportate. Non si può dedurre il funzionamento interno completo da un riepilogo di ragionamento restituito. Durante il tool loop, l'applicazione conserva i blocchi previsti dal protocollo anche se non li mostra nella chat.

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

### Due richieste con lo stesso documento

Immagina che ogni richiesta contenga una lunga politica aziendale invariata e una domanda diversa:

```text
Richiesta A: [istruzioni stabili][politica v3][domanda sui ricondizionati]
Richiesta B: [istruzioni stabili][politica v3][domanda sui prodotti personalizzati]
                                             ^ cambia questa parte
```

Il programma continua a inviare il documento in entrambe le richieste. Se il prefisso è idoneo e la cache è disponibile, il provider può riusare la sua elaborazione. Claude deve comunque elaborare la nuova domanda e generare una nuova risposta. Se cambiano le istruzioni iniziali o la politica, non dare per scontato che quel prefisso sia ancora riutilizzabile.

Per una configurazione esplicita, un blocco di testo può essere marcato così, all'interno di una richiesta compatibile:

```json
{
  "type": "text",
  "text": "Qui va il lungo documento stabile completo...",
  "cache_control": {"type": "ephemeral"}
}
```

Il testo abbreviato serve soltanto a mostrare la posizione del campo: non è sufficiente per dimostrare un utilizzo reale della cache. Il breakpoint delimita il prefisso candidato al riuso fino a quel blocco. Nei dati `usage` osserva i contatori di creazione e lettura: una lettura positiva dà evidenza del riuso. Il **TTL**, time to live, è la durata prevista per la voce di cache; le opzioni ammesse dipendono dal servizio.

Confronta anche i costi senza cache: creazione e successive letture devono convenire sul traffico effettivo. I principi e la configurazione sono documentati nella [guida al prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).

**Compatibilità tra versioni.** I materiali presentano come regole generali una durata di un'ora, fino a quattro breakpoint e una soglia minima di 1024 token. Non estendere questi valori a tutti i modelli e provider. Durata (TTL), lunghezza minima, prezzi, invalidazione e modalità di caching vanno verificati nella documentazione del sistema effettivamente usato. La guida conserva il principio e riporta i valori del corso, senza considerarli specifiche attuali garantite.

**Nella pratica.** Se creare la cache costa più che elaborare normalmente l'input, il vantaggio dipende da quante volte la riusi prima della scadenza. Confronta il costo di creazione, letture e input variabile con quello senza cache. Il beneficio riguarda soprattutto l'elaborazione ripetuta dell'input iniziale (prefill); i nuovi token generati continuano ad avere un costo.

![Scheda Foundations 11: gestire file multimodali ed esecuzione di codice](../study-diagrams/full-course/images/11-foundations-multimodal-files-and-code.png)

## Immagini, PDF e citazioni

Un'immagine è un blocco multimodale, non una semplice stringa. Il corso mostra input in base64 e tramite URL. I PDF usano un blocco documento e, se il modello e il provider lo supportano, possono fornire sia testo sia informazioni visive.

Scegli l'input in funzione del problema: testo estratto per domande puramente testuali, PDF o immagini quando tabelle, impaginazione e grafici contengono le informazioni necessarie. Convertire tutto in testo può eliminare proprio ciò che serve. Dimensioni, qualità e numero di pagine incidono su costo e risultati; i limiti numerici e la formula dimostrativa per i token delle immagini non sono universali.

Per i documenti compatibili, puoi abilitare le citazioni. I risultati contengono riferimenti strutturati alle fonti, con pagine PDF o posizioni nel testo secondo il tipo di documento. Nell'interfaccia, conserva il collegamento fra ogni affermazione e il relativo riferimento, anziché mostrare soltanto il testo finale.

Una citazione rende verificabile la provenienza di un'affermazione, ma non ne dimostra la correttezza. Controlla che il passaggio citato giustifichi davvero la conclusione e che non sia stata omessa un'altra parte rilevante del documento.

### Scegliere l'input e rendere verificabile la risposta

Se la politica contiene una tabella con colonne «prodotto», «termine» ed «eccezioni», estrarre il solo testo senza mantenere le righe può associare un termine al prodotto sbagliato. Un PDF o un'immagine supportati possono preservare informazioni visive utili. Se invece ti serve soltanto una clausola già estratta correttamente, il testo può bastare.

Una citazione collega un'affermazione a una posizione della fonte. L'interfaccia può mostrare «I ricondizionati seguono la regola generale» e offrire l'apertura della pagina citata. Il backend deve conservare il riferimento strutturato, non soltanto il numero di pagina copiato in una stringa. Il controllo finale consiste nel leggere se quella pagina giustifica davvero l'affermazione; la presenza di un collegamento non basta.

## Files API ed esecuzione di codice

La Files API permette di caricare un file e riusarne l'ID senza reinviare ogni volta l'intero contenuto. Questo riuso è distinto da quello dell'elaborazione tramite prompt caching. Avere un ID del file non significa che leggerlo non consumi contesto o token.

Nel corso, l'esecuzione di codice avviene lato server: Claude scrive il codice, una sandbox lo esegue e restituisce standard output, errori e file prodotti. La sequenza dimostrata è: caricamento del CSV, ID del file e caricamento nel container, analisi, generazione dei file e download.

Questo permette di svolgere calcoli, analisi e generazione di grafici attraverso un'esecuzione reale, anziché chiedere al modello di simularla mentalmente. Dati, codice e interpretazione dei risultati devono comunque essere verificati.

### Dal CSV al risultato calcolato

Hai un CSV con il numero di giorni necessari per risolvere cinque pratiche: `1, 2, 2, 8, 12`. Carichi il file attraverso il meccanismo supportato e ottieni un ID. La richiesta rende il file disponibile all'ambiente di esecuzione; Claude propone codice che legge i dati e calcola la mediana. Il codice restituisce `2`, il valore centrale della serie ordinata. Il modello può poi spiegare il risultato e presentare un grafico prodotto.

Questo percorso ha passaggi osservabili: file disponibile, codice eseguito, risultato restituito e artefatto apribile. Per controllarlo, verifica colonne, valori mancanti e unità: se il CSV contenesse ore anziché giorni, il calcolo numerico potrebbe riuscire e l'interpretazione essere comunque sbagliata. Non basta che il testo finale dica «ho analizzato il file».

Il riuso dell'ID evita di trasferire nuovamente tutti i byte dal client. Non implica il riuso dell'elaborazione del modello né una lettura gratuita: sono meccanismi diversi dal caching.

Il corso descrive una sandbox Docker senza accesso alla rete. Questa caratteristica riguarda la versione dimostrata e non va estesa a ogni futura variante dello strumento. Files API, strumenti lato server e meccanismi di caricamento possono differire tra provider.

![Scheda Foundations 12: adattare l'integrazione ai diversi provider cloud](../study-diagrams/full-course/images/12-foundations-provider-boundaries.png)

## API diretta, Vertex AI e Bedrock

I principi architetturali precedenti rimangono validi, ma autenticazione, ID dei modelli, endpoint e formati dei blocchi non sono necessariamente intercambiabili.

### Che cosa significa cambiare punto di accesso

Il modello può essere raggiunto attraverso servizi diversi. Con l'API diretta, il backend usa credenziali e interfaccia Anthropic. Con Vertex AI, usa il progetto, l'identità e la località del servizio Google. Con Bedrock, usa identità e autorizzazioni AWS e l'interfaccia scelta. Il compito «rispondi sulla politica di reso» può essere lo stesso, ma il codice che autentica e invia la richiesta cambia.

Un **endpoint** è l'indirizzo del servizio; le **credenziali** identificano chi chiama; le **autorizzazioni** stabiliscono cosa può fare; l'**ID modello** seleziona la versione disponibile in quel servizio. Un adattatore è il codice che traduce il formato interno dell'applicazione in quello del provider e interpreta la risposta. Se cambia il formato di un risultato tool, l'adattatore deve convertirlo mantenendo l'associazione con la chiamata originale.

Per migrare, prova prima un piccolo scambio completo: richiesta, risposta, eventuale tool e risultato. Poi verifica separatamente streaming, documenti, ragionamento e cache richiesti dal prodotto. La tabella seguente descrive i client mostrati nei corsi, non un elenco esaustivo di tutte le interfacce oggi disponibili.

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

## Il contesto: l'assistente lavora sul codice dell'applicazione

Nei capitoli precedenti il tuo backend chiamava Claude per rispondere ai clienti. Qui cambia il livello: uno sviluppatore usa **Claude Code per modificare il repository del backend**. Il repository contiene file sorgente, configurazione e verifiche. Claude Code può leggerli e usare strumenti per proporre modifiche, eseguire comandi e osservare i risultati, secondo i permessi configurati.

La richiesta di esempio è «Modifica il servizio perché, quando manca la data di consegna, chieda il dato anziché decidere il reso». Vuoi che l'assistente trovi la regola, la modifichi, esegua i controlli appropriati e lasci un diff revisionabile. Il **diff** è l'insieme delle differenze fra la versione precedente e quella modificata. Un **commit** registra una versione nel controllo di versione; una **pull request**, o PR, propone di integrare quei commit nel progetto.

`CLAUDE.md`, Skill, hook e plugin servono a organizzare questo lavoro, con responsabilità diverse. Nessuno dei quattro è la politica commerciale da spiegare al cliente: sono strumenti per il lavoro sul software.

## Quattro componenti con compiti diversi

| Componente | Scopo | Esempio | Limite |
| --- | --- | --- | --- |
| `CLAUDE.md` | Convenzioni e istruzioni ricorrenti. | Dove inserire i nuovi gestori API e quali comandi usare per i test. | Orienta il modello, ma non impone il rispetto delle regole. |
| Skill | Procedura e risorse caricate quando servono. | Verificare diff, test e report prima di una PR. | Il modello deve selezionarla e seguirla. |
| Hook | Codice eseguito in corrispondenza di un evento. | Bloccare una chiamata o verificare una condizione di conclusione. | Dipende da quali eventi intercetta, dall'implementazione e dalla configurazione. |
| Plugin | Distribuzione di componenti. | Pacchetto versionato di Skill, hook e server MCP. | Può eseguire codice con i privilegi disponibili. |

Evita di inserire ogni nuovo requisito nel file di istruzioni. Le regole inderogabili richiedono controlli adeguati; le procedure occasionali non devono appesantire ogni sessione.

### I quattro componenti sullo stesso incarico

**CLAUDE.md: orientamento ricorrente.** Il file può spiegare che le regole dei resi sono in `src/returns/` e che i controlli si eseguono con il comando previsto dal progetto. Quando Claude Code prepara la modifica, queste indicazioni lo aiutano a trovare file e convenzioni. Il percorso è inventato per l'esempio: va sostituito con quello del repository reale.

**Skill: procedura riutilizzabile.** Una Skill per preparare una modifica revisionabile può chiedere di leggere il requisito, individuare i file coinvolti, effettuare la modifica e raccogliere diff e risultati dei controlli. Si carica quando serve quel lavoro; può includere risorse o script. La [documentazione sulle Skill](https://code.claude.com/docs/en/skills) descrive il caricamento e l'invocazione. Una Skill fornisce istruzioni: non prova che i passaggi siano stati completati correttamente.

**Hook: reazione a un evento.** Dopo una modifica, un hook può avviare un formattatore. Prima di un'operazione intercettata, un altro può controllarne gli argomenti e negarla se viola una regola. Il motore invoca l'handler configurato all'evento, invece di aspettare che il modello ricordi di farlo.

**Plugin: pacchetto da distribuire.** Il team può raccogliere Skill, hook e integrazioni MCP in un pacchetto versionato e distribuirlo agli sviluppatori. Il plugin organizza la distribuzione dei componenti; il funzionamento concreto dipende da ciò che contiene e dalla configurazione dell'ambiente.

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

### Il momento del controllo cambia ciò che puoi impedire

Immagina che il modello proponga di modificare un file generato automaticamente. Il flusso di un controllo preventivo è:

```text
Claude propone l'operazione
  -> PreToolUse riceve nome del tool e argomenti
  -> l'handler applica la regola configurata
  -> decisione consentita: il motore prosegue con gli altri controlli
     decisione negata: l'operazione viene bloccata
```

Un hook successivo può invece controllare o formattare un file già modificato: non evita retroattivamente quella scrittura. Un hook `Stop` può verificare se mancano risultati richiesti prima di permettere la conclusione del turno. Il modello non deve essere autorizzato a trasformare un controllo fallito in un successo semplicemente dichiarandolo.

Questa sequenza è pseudocodice. Per implementarla servono schema dell'evento, handler, matcher e formato di risposta previsti dalla versione installata. Il **matcher** seleziona gli eventi o gli strumenti a cui applicare l'handler. La [reference degli hook](https://code.claude.com/docs/en/hooks) documenta questi contratti. Non basta creare uno script nella cartella del progetto: deve essere collegato all'evento corretto.

**Nella pratica.** Un hook protegge soltanto le operazioni che intercetta. Per impedire scritture su un branch protetto, servono anche regole lato server e autorizzazioni effettive: riconoscere una stringa di comando shell non copre ogni possibile percorso. Un controllo basato sui test verifica le proprietà codificate nei test, non l'assenza di qualsiasi difetto.

## Permessi: autorizzare un'azione non ne dimostra la correttezza

Il corso presenta le modalità manuale, accept edits, plan, auto, don't ask e bypass permissions. È importante comprenderne i confini:

- **Plan:** permette di indagare e preparare un piano prima delle modifiche.
- **Accept edits:** velocizza le modifiche, che verranno revisionate in seguito.
- **Auto:** un classificatore valuta le azioni secondo le regole applicabili.
- **Don't ask:** esegue le azioni già consentite e nega quelle che richiederebbero una conferma; è utile quando nessuno può rispondere.
- **Bypass:** salta i controlli dei permessi; non equivale a isolare il processo in una sandbox.

Il classificatore valuta l'azione rispetto all'intento e al rischio, ma non verifica la correttezza del codice. Permessi, isolamento e verifica sono quindi livelli distinti. Nomi, disponibilità e liste di azioni consentite o bloccate dipendono dalla versione.

**Tre domande indipendenti.** Per una modifica al backend, i permessi rispondono a «il processo può scrivere questo file o eseguire questo comando?». Una sandbox limita le risorse che il processo può raggiungere. I controlli funzionali rispondono a «la modifica produce il comportamento richiesto?». Un comando consentito può introdurre un bug; un buon test non concede accesso al database di produzione. Scegli ciascun meccanismo per la proprietà che deve garantire.

## Sessioni lunghe: conservare le decisioni

Per un lavoro consistente, prepara un piano e orienta l'esecuzione con il feedback. La compattazione libera contesto, ma può perdere dettagli: indica cosa deve sopravvivere, come obiettivi, decisioni e verifiche ancora da fare. Un riepilogo non è una copia esatta dell'intera cronologia.

**Cosa salvare dopo una sessione lunga.** Supponi di aver deciso che una data assente deve produrre una richiesta di chiarimento. Un riepilogo utile conserva il requisito, i file modificati e i controlli ancora da eseguire. «Abbiamo lavorato sui resi» non basta a riprendere. Un checkpoint fotografa uno stato ripristinabile del lavoro supportato dall'ambiente. Un **worktree** è un checkout separato del repository: permette di lavorare senza mescolare subito le modifiche con un altro checkout, ma non risolve automaticamente conflitti o dipendenze condivise.

La funzione rewind mostrata nel corso può ripristinare da un checkpoint la conversazione, il codice o entrambi. **Nella pratica**, non presumere che annulli effetti esterni, come messaggi inviati, chiamate cloud o modifiche al database. Occorre controllare il sistema interessato o eseguire operazioni compensative.

Un obiettivo richiede un risultato osservabile. Il valutatore del corso legge la trascrizione della sessione: per verificare «tutti i test di fatturazione passano» devono comparire risultati reali, non una promessa. Un loop ripete un controllo a intervalli; è diverso da una singola esecuzione che prosegue fino al completamento.

Worktree separati evitano che sessioni parallele scrivano sugli stessi file. Integrare il lavoro richiede comunque merge, revisione dei conflitti e verifiche. La funzionalità `.worktreeinclude` mostrata nel corso può copiare file ignorati da Git: decidi quali configurazioni e segreti debbano essere presenti in ogni ambiente.

## Automazione: scegliere dove eseguire il lavoro

### Dalla sessione interattiva al job

Nella sessione interattiva uno sviluppatore può leggere il risultato e rispondere a una domanda. In un **job non interattivo**, un processo parte da un input e deve terminare con un risultato gestibile dal programma che lo ha avviato. Un **runner** è la macchina o il processo che esegue il job; la **CI**, integrazione continua, avvia controlli in risposta a eventi come un commit o una PR.

Un comando illustrativo di sola analisi è:

```text
claude -p "Riassumi le regole sui resi presenti nel repository"
```

`-p` esegue il prompt senza aprire la normale conversazione interattiva. Per un job che modifica codice devi configurare anche strumenti, permessi, limiti e gestione degli errori. Il programma chiamante conserva output e codice di uscita e verifica il diff: non considera il testo «completato» una prova sufficiente. La [guida all'esecuzione programmatica](https://code.claude.com/docs/en/headless) descrive CLI e Agent SDK.

Una GitHub Action sceglie **quando e dove avviare** il job in risposta a un evento del repository. L'Agent SDK permette di incorporare il ciclo agentico in un'applicazione, con gestione programmatica di eventi e strumenti. Una revisione gestita produce rilievi da esaminare. Una pipeline può combinarli, mantenendo esplicito chi abbia il permesso di scrivere o integrare le modifiche.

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

## Scenario e dati iniziali

Questo capitolo collega i meccanismi precedenti in una traccia completa. Il negozio gestisce una chat per clienti autenticati. Il backend può leggere gli ordini del cliente, cercare politiche commerciali e preparare una richiesta di reso. Claude aiuta a interpretare la domanda e a formulare la risposta; il backend controlla accessi e operazioni.

Per l'esercizio, la politica inventata `RESI-DEMO-v3` dice che i ricondizionati seguono le stesse regole dei nuovi e ammette il reso commerciale entro 30 giorni di calendario dalla consegna. L'applicazione deve usare la data verificata del gestionale e una regola di conteggio esplicita, senza dedurla dall'espressione «il mese scorso». Il cliente è già autenticato, ma non ha ancora confermato l'invio di una pratica.

## La traccia: input, azioni, risultati e decisioni

```text
Cliente: Posso restituire le cuffie ricondizionate ORD-123?
         Sono arrivate il mese scorso.

Backend: verifica che il cliente possa consultare ORD-123.
Tool ordini: consegna 20 novembre 2026; categoria ricondizionato.
Ricerca documenti: trova RESI-DEMO-v3 e la clausola sui ricondizionati.
Codice: usa la data corrente del caso, 2 dicembre 2026,
        e applica il conteggio definito dal servizio.
        Sono trascorsi 12 giorni di calendario.

Claude: Secondo la politica fornita, il termine di 30 giorni
        non è ancora trascorso. Vuoi preparare la richiesta?
```

La risposta è giustificata da due fonti: il gestionale per la consegna e la politica per la regola. Il calcolo è eseguito dal programma. Il testo dell'esempio assume che gli altri requisiti siano stati verificati; se non lo sono, la risposta deve dichiarare che la verifica non è ancora completa.

Il backend può mantenere uno stato interno come questo, distinto dal messaggio API di Claude:

```json
{
  "ordine_id": "ORD-123",
  "politica_versione": "RESI-DEMO-v3",
  "consegnato_il": "2026-11-20",
  "verificato_il": "2026-12-02",
  "giorni_trascorsi": 12,
  "termine_verificato": true,
  "invio_confermato": false,
  "pratica_id": null
}
```

Se il cliente conferma, il programma ricontrolla i requisiti necessari e può inviare la richiesta con una chiave di idempotenza. Un risultato ipotetico `{"pratica_id":"RMA-900","stato":"creata"}` consente di comunicare il numero della pratica. Con un timeout, lo stato resta incerto finché il backend non verifica l'esito: una frase rassicurante generata dal modello non sostituisce questa verifica.

Se manca la data di consegna, il percorso cambia prima della decisione: il backend cerca una fonte disponibile o chiede il dato. Se manca la politica pertinente, Claude dichiara che le informazioni non bastano. Se il tool nega l'accesso, il flusso non aggira il controllo. Questi sono rami del workflow da progettare, non dettagli da lasciare impliciti.

## Perché ogni componente è presente

| Componente | Dato che riceve | Risultato che deve produrre |
| --- | --- | --- |
| Sessione e backend | Identità autenticata e domanda. | Accesso autorizzato all'ordine e stato del caso. |
| Tool ordini | ID ordine verificato. | Data e caratteristiche effettive dell'ordine. |
| Recupero documentale | Domanda, categoria, versione applicabile. | Clausole con origine e versione. |
| Codice di verifica | Date, regola e requisiti disponibili. | Esito deterministico o dato mancante. |
| Claude | Domanda, fatti e fonti pertinenti. | Spiegazione comprensibile e passo successivo coerente. |
| Servizio resi | Richiesta validata e confermata secondo il flusso. | ID pratica o stato d'errore verificabile. |

Se gli stessi dati arrivano attraverso MCP, cambia l'integrazione con i servizi, non la necessità di verificare le fonti. La cache può ridurre elaborazione ripetuta della politica, ma non rende valido un documento sbagliato. Claude Code interviene quando sviluppi o correggi questo backend, non è un passaggio obbligatorio per ogni chat del cliente.

## Le decisioni architetturali da ripercorrere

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

## Come leggere questa integrazione

I capitoli precedenti insegnano meccanismi tecnici. Questa parte è una mappa del materiale di studio: distingue corsi, appunti disponibili e attività ancora da svolgere. «Lezioni esaminate» indica lo stato registrato nella raccolta, non un certificato di completamento. Le righe seguenti riportano il censimento documentato nel manuale; questa revisione didattica non costituisce una nuova verifica degli avanzamenti sulla piattaforma online.

Per usarla, scegli un argomento che non sai spiegare, trova il capitolo pertinente e poi la lezione di approfondimento. Per esempio, se sai ripetere la definizione di MCP ma non descrivere chi esegue `tools/call`, torna allo scambio concreto del capitolo 6 prima di considerare acquisito l'argomento.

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

## Il contesto: motivare una scelta, oltre a conoscere i termini

Una preparazione architetturale richiede di collegare requisiti e meccanismi. In uno scenario didattico, il cliente vuole risposte basate su politiche aggiornate, tempi brevi e accessi limitati ai propri ordini. Non basta elencare RAG, cache e tool: devi spiegare quale requisito soddisfa ciascuno e come controllarne il risultato.

Una risposta motivata può essere: «Recupero le clausole pertinenti perché la raccolta è ampia; verifico separatamente che contengano l'eccezione necessaria; il backend applica l'accesso agli ordini; uso la cache solo sul prefisso stabile e ne controllo i contatori». Ogni decisione ha così un obiettivo e una verifica osservabile. Questo è un esercizio originale, non una domanda o una soluzione ufficiale d'esame.

I riferimenti al programma e allo stato dei corsi che seguono provengono dal materiale censito. Per date, pesi delle aree e requisiti effettivi, consulta la guida ufficiale applicabile alla tua sessione: l'esempio tecnico non stabilisce il programma d'esame.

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
