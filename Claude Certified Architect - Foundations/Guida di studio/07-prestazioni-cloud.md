# 7. Modelli, cache, thinking, documenti e cloud

[← Guida](README.md) · [Successivo: Claude Code →](08-claude-code.md)

## Selezionare il modello sul task

I corsi presentano Opus per capacità e compiti complessi, Sonnet per equilibrio e coding, Haiku per rapidità e costo. È un orientamento tra famiglie, non una specifica immutabile: disponibilità del thinking, limiti e prestazioni richiedono un model ID e una versione precisi.

La decisione si prende sulle eval del task: il modello meno costoso che soddisfa qualità e latenza può essere sufficiente. Un'applicazione può instradare compiti semplici e complessi a modelli diversi. Il routing aggiunge un altro punto da valutare; non è un risparmio garantito se produce errori e retry.

**Applicazione progettuale.** Misura il costo per compito completato, non solo il prezzo per token. Una soluzione economica per chiamata può perdere il vantaggio se richiede molte iterazioni o correzioni umane.

## Extended thinking: qualità contro budget

Il thinking concede ulteriore elaborazione prima della risposta. Può migliorare task difficili, con più latenza, token e complessità di gestione. Il corso suggerisce di misurare prima la baseline e il prompting, poi valutare se il thinking offre un vantaggio sufficiente.

La risposta può contenere blocchi thinking, testo finale e blocchi redatti. Non assumere che tutto sia testo leggibile o che il contenuto mostrato sia un audit completo del processo interno. Conserva senza alterare i blocchi e le firme richiesti dal protocollo quando ripassi il messaggio, soprattutto nel ciclo con tool.

Le modalità con budget esplicito richiedono di coordinare budget di thinking e `max_tokens`; modalità, campi e compatibilità variano per modello. L'helper `thinking_budget` del notebook e il dizionario illustrativo del corso non sono una firma da copiare senza verifica. Il corso segnala restrizioni su prefill e temperature: non combinarli per analogia.

Il thinking non sostituisce informazioni assenti dal retrieval, calcoli deterministici o validazione dell'output.

## Prompt caching: riusare il prefisso

La cache riusa lavoro sul contesto di input già elaborato. **Non è una cache di risposte, una memoria conversazionale o un modo per allargare la context window.** Devi comunque inviare il contesto richiesto.

Il modello mentale dei corsi è un prefisso nell'ordine:

```text
tools → system → messages
     contenuto stabile → contenuto variabile
```

Un breakpoint rende candidabile alla cache il prefisso fino a quel blocco incluso. Se il contenuto iniziale cambia, il riuso successivo può essere perso; se cambiano solo contenuti dopo un prefisso ancora valido, quel prefisso può restare riutilizzabile.

Esempi utili sono schemi di tool stabili, istruzioni lunghe e un documento su cui vengono fatte molte domande. Mettere un timestamp variabile all'inizio del system prompt può vanificare il riuso del contenuto successivo. Non introdurre testo inutile solo per raggiungere una soglia di cache.

Nei corsi, `cache_control` viene applicato a blocchi espliciti. Si osservano `cache_creation_input_tokens` e `cache_read_input_tokens` per distinguere scrittura e lettura; un flag impostato non dimostra un hit.

**Limite di versione importante:** i materiali descrivono una durata di un'ora, fino a quattro breakpoint e una soglia di 1024 token come se fossero generali. Non assumerli per ogni modello/provider. TTL, soglia minima, prezzi, regole di invalidazione e modalità di cache richiedono la documentazione della combinazione effettiva. Questa guida conserva il principio e segnala i valori del corso, senza certificarli come specifiche correnti.

**Applicazione progettuale.** Se il costo di creazione supera quello dell'input normale, il vantaggio dipende dal numero di riusi entro la durata disponibile. Confronta costo di scrittura + letture + input variabile con il costo senza cache. La cache aiuta soprattutto il prefill ripetuto; non elimina il costo dei nuovi token generati.

## Immagini, PDF e citazioni

Un'immagine è un blocco multimodale, non una semplice stringa. Il corso mostra base64 e URL; un PDF usa un blocco `document` e può fornire testo e informazione visiva, a seconda del modello/provider.

Scegli l'ingresso in base al problema: testo estratto per domande puramente testuali, PDF o immagini quando tabelle, layout e grafici sono parte dell'evidenza. Trasformare tutto in testo può perdere proprio il dato necessario. Dimensioni, qualità e numero di pagine influenzano costo e qualità; i limiti numerici e la formula illustrativa dei token immagine del corso non vanno generalizzati.

Le citazioni si abilitano sui documenti compatibili. Il risultato include riferimenti strutturati alla fonte, con pagine per PDF o posizioni nel testo secondo il tipo di documento. La UI deve preservare il collegamento tra affermazione e riferimento, anziché mostrare solo il testo finale.

Una citazione rende verificabile la provenienza; non dimostra da sola che la conclusione sia corretta. Conta anche se il passaggio citato sostiene davvero l'affermazione e se manca un'altra parte rilevante del documento.

## Files API e code execution

La Files API permette di caricare un file e riusarne l'ID senza reinviare sempre il payload. Questo è riuso del file, distinto dal riuso computazionale della prompt cache. Un file ID non implica che leggere il documento non consumi contesto o token.

Nel corso, code execution è un tool server-side: Claude scrive codice, la sandbox lo esegue e restituisce stdout, errori e artefatti. La combinazione mostrata è `upload CSV → file ID / container upload → analisi → file generati → download`.

È adatta a calcoli, analisi e generazione di grafici rispetto a chiedere al modello di simulare mentalmente l'esecuzione. Devi comunque verificare dati, codice e interpretazione dei risultati.

Il corso descrive una sandbox Docker senza accesso di rete; trattala come proprietà della versione mostrata, non di ogni futura variante del tool. Disponibilità di Files API, tool server-side e modalità di upload può differire tra piattaforme.

## API diretta, Vertex AI e Bedrock

I principi dei capitoli precedenti si trasferiscono; autenticazione, model ID, endpoint e forma dei blocchi non sono necessariamente intercambiabili.

| Aspetto | Anthropic API nel corso | Google Vertex AI nel corso | Amazon Bedrock nel corso |
| --- | --- | --- | --- |
| Client illustrato | `Anthropic` | `AnthropicVertex` | `boto3` Bedrock Runtime |
| Identità | API key backend. | Credenziali Google / ADC, progetto e location. | Credenziali AWS con autorizzazioni IAM. |
| Richiesta mostrata | `messages.create` | `messages.create` del client Vertex. | `converse`, non il payload Messages copiato alla lettera. |
| Modello | ID Anthropic. | ID Vertex e disponibilità del modello/location. | ID o inference profile supportato. |
| Tool result | Blocchi Anthropic `tool_use` / `tool_result`. | Adattamento del client supportato. | Strutture Converse, come `toolUse` / `toolResult`. |

Vertex richiede l'abilitazione del modello nel progetto. Il tutorial distingue login gcloud e Application Default Credentials: configurare la CLI non implica automaticamente che l'SDK abbia le credenziali corrette. Il setup interattivo di un notebook non è il modello di identità da copiare automaticamente in produzione.

Bedrock richiede coerenza tra regione, modello, accesso e modalità d'inferenza. I cross-region inference profile possono instradare verso destinazioni supportate: non significano «qualsiasi modello da qualsiasi regione». Se la località dei dati è un vincolo, verifica destinazioni e policy effettive prima di sceglierli.

**Applicazione progettuale.** Mantieni un adapter per provider e capacità esplicite: streaming, tools, documenti, thinking e cache. Prima di promettere parità, verifica funzionalità e versioni. Non dedurre residenza o compliance dal solo nome del cloud o dall'endpoint scelto.

## Scenario di controllo

Hai un grande documento identico e domande frequenti che cambiano. Quale ottimizzazione provi? Cache sul prefisso stabile e verifica dei contatori; se il documento è troppo ampio o il retrieval può ridurre significativamente il contesto, confronta anche RAG. Caricare il file una volta riduce il trasferimento, ma non è di per sé un cache hit.

## Fonti

- API: [modelli](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/02-anthropic-overview/002-overview-of-claude-models.md), [thinking](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/051-extended-thinking.md), [immagini](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/052-image-support.md), [PDF](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/053-pdf-support.md), [citazioni](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/054-citations.md), [regole cache](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/056-rules-of-prompt-caching.md), [contatori cache](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/057-prompt-caching-in-action.md), [Files e code execution](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/08-features-of-claude/058-code-execution-and-the-files-api.md).
- Cloud: [setup Vertex](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/03-accessing-claude-with-the-api/004-vertex-ai-setup.md), [richiesta Vertex](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/03-accessing-claude-with-the-api/005-making-a-request.md), [richiesta Bedrock e inference profile](../Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/02-working-with-the-api/004-making-a-request.md).
