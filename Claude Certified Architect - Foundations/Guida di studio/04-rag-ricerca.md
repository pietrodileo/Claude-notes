# 4. RAG, hybrid search e qualità del contesto

[← Guida](README.md) · [Successivo: workflow e agenti →](05-workflow-agenti.md)

## La scelta iniziale: tutto il documento o retrieval?

Se pochi documenti entrano nel contesto e il costo è accettabile, passarli interamente è una baseline semplice: non introduce errori di selezione. RAG diventa utile con raccolte ampie, documenti troppo lunghi o necessità di ridurre il contesto per richiesta. Introduce però ingestione, indicizzazione e un nuovo failure mode: la risposta può fallire perché la prova necessaria non è stata recuperata.

Il criterio non è «RAG è sempre meglio», ma **quale sistema raggiunge la qualità richiesta con complessità, latenza e costo sostenibili**. Retrieval e generazione vanno diagnosticati separatamente.

## Pipeline offline e online

```mermaid
flowchart LR
    D[Documenti] --> C[Parsing e chunking]
    C --> V[Embedding e vector index]
    C --> B[BM25 index]
    Q[Query] --> E[Query embedding]
    E --> V
    Q --> B
    V --> F[Fusione dei ranking]
    B --> F
    F --> R[Reranking opzionale]
    R --> P[Contesto selezionato + domanda]
    P --> A[Risposta e riferimenti]
```

L'ingestione prepara chunk e indici; la query recupera candidati e costruisce il prompt. Conserva testo originale o riferimento recuperabile insieme al vettore: i numeri da soli non sono la fonte da dare al generatore.

Embedding di query e documenti devono usare spazi compatibili; alcuni modelli distinguono esplicitamente input `query` e `document`. L'embedding provider è un componente separato dal modello generativo: i corsi usano VoyageAI, non un'operazione implicita di Claude.

**Applicazione progettuale.** Conserva ID, documento, posizione, versione e autorizzazioni dei chunk. Filtra l'accesso prima di esporre contenuto all'utente o al modello. Un indice che contiene un documento non prova che l'utente possa leggerlo. Aggiornamento e cancellazione devono mantenere coerenti testo e indici.

## Chunking: il contesto utile è l'unità vera

| Strategia | Vantaggio | Costo / rischio |
| --- | --- | --- |
| Dimensione fissa | Semplice, controlla il volume, applicabile a molti input. | Può spezzare frasi, tabelle o sezioni. |
| Frasi con overlap | Preserva frasi e parte del contesto vicino. | Segmentazione imperfetta e duplicazione. |
| Struttura | Segue sezioni, titoli e paragrafi significativi. | Richiede parsing affidabile e sezioni di dimensioni gestibili. |
| Semantica | Cerca cambi di argomento. | Più calcolo e complessità; va valutata sul corpus. |

Chunk troppo piccoli perdono riferimenti e condizioni; troppo grandi mescolano argomenti e consumano contesto. L'overlap mitiga i confini ma aumenta token, spazio e duplicati. I numeri degli esempi di chunking non sono valori ottimali universali.

## Semantica, lessico e fusione

La ricerca vettoriale trova similarità di significato e può collegare parafrasi. È meno affidabile quando la query ruota intorno a un codice esatto, come `INC-2023-Q4-011`. BM25 sfrutta corrispondenze lessicali, rarità dei termini, frequenza e normalizzazione della lunghezza: può recuperare quel codice anche se il suo significato non è rappresentato bene nell'embedding.

Cosine similarity misura l'angolo tra vettori: per vettori non nulli è il prodotto scalare diviso per le norme. Valori più alti significano maggiore similarità; la cosine distance `1 - similarity` ha invece valori minori per risultati più vicini. Una similarità alta non è una probabilità di risposta corretta. Normalizzazione e intervalli dei valori dell'embedding dipendono dal modello: non memorizzare l'intervallo illustrativo del corso come proprietà universale.

Hybrid search interroga i due indici e fonde i risultati. Non sommare direttamente cosine similarity e score BM25, perché le scale non coincidono.

La **Reciprocal Rank Fusion** usa le posizioni:

```text
RRF(d) = somma sugli indici in cui compare d di 1 / (k_rrf + rank(d))
```

Le posizioni partono da 1. `k_rrf` attenua il vantaggio delle prime posizioni; non è il numero di risultati da restituire. I corsi citano 60 come valore comune e usano 1 nell'esempio per facilitare i calcoli. Per fondere e deduplicare serve un'identità coerente del chunk fra gli indici.

## Reranking e contextual retrieval risolvono problemi diversi

**Reranking:** dopo il retrieval, giudica la relazione fra domanda e candidati e li riordina. Nell'esempio, «cosa ha fatto il team ENG per l'incidente?» deve privilegiare il contributo engineering, non semplicemente la sezione che parla di cybersecurity. Il corso usa Claude come reranker e restituisce ID ordinati, evitando di rigenerare il testo dei chunk.

Costo: chiamata aggiuntiva, latenza e token sui candidati. Limite: non può recuperare un documento che non è presente fra quei candidati. Restituire solo ID riduce l'output, non elimina il costo del loro contenuto in input. Valida che gli ID restituiti esistano e non siano duplicati.

**Contextual retrieval:** prima dell'indicizzazione, genera una breve spiegazione che situa ogni chunk nel documento; aggiunge quella spiegazione al chunk per indicizzarlo sia nel vettoriale sia in BM25. Serve quando un paragrafo isolato perde soggetto, data o legame con la sezione.

Costo: lavoro per chunk in ingestione e rischio di contesto generato inesatto. Se il documento non entra nel prompt, il corso propone intestazione/inizio e chunk vicini come contesto parziale. È un'approssimazione, non l'equivalente di leggere tutto. Mantieni distinguibili testo originale e arricchimento generato.

## Diagnosi prima dell'ottimizzazione

| Sintomo | Controllo iniziale | Intervento candidato |
| --- | --- | --- |
| Codici esatti assenti nei risultati | Tokenizzazione, indice lessicale, filtri. | BM25 / hybrid search. |
| Candidato corretto presente ma troppo in basso | Ranking rispetto all'intento. | Reranking. |
| Chunk incomprensibile senza documento | Titoli, riferimenti, confini. | Chunking diverso o contextual retrieval. |
| Contesto giusto, risposta sbagliata | Prompt, ragionamento, aggregazione, fedeltà. | Migliorare generazione e relative eval. |
| Troppi frammenti ripetitivi | Overlap, duplicati, numero di candidati. | Deduplica e selezione del contesto. |

**Applicazione progettuale.** Misura separatamente presenza della prova nei candidati, qualità del ranking e correttezza finale. Se la fonte manca, consentire una risposta «informazione insufficiente» evita di premiare congetture. Le citazioni aiutano la verifica ma non dimostrano che la fonte sostenga ogni conclusione.

## RAG e agentic search

RAG è il pattern che fornisce contesto recuperato alla generazione. Un agente può scegliere dinamicamente query, strumenti e passaggi di ricerca in base ai risultati. Una pipeline RAG può quindi essere un tool di un agente; i due concetti non si escludono. Più iterazioni possono trovare evidenze migliori, con costo e latenza meno prevedibili.

## Scenario di controllo

Una hybrid search trova la clausola corretta in posizione 12, ma il prompt riceve solo i primi 3 chunk. Il contextual retrieval è la prima scelta? Non necessariamente: prima valuta ranking, quantità dei candidati e reranking. Se invece la clausola non compare mai, il reranker da solo non basta.

## Fonti

- API: [introduzione RAG](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/044-introducing-retrieval-augmented-generation.md), [chunking](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/045-text-chunking-strategies.md), [embedding](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/046-text-embeddings.md), [BM25](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/049-bm25-lexical-search.md), [RRF](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/07-rag-and-agentic-search/050-a-multi-index-rag-pipeline.md).
- Google Cloud: [reranking](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/053-reranking-results.md), [contextual retrieval](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/07-retrieval-augmented-generation/054-contextual-retrieval.md).
