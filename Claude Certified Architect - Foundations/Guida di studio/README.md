# Architect Foundations — guida di studio rapida

[← Percorso Architect](../README.md)

Appunti in italiano per chi conosce già software engineering e AI engineering e vuole recuperare i prerequisiti Foundations prima di studiare Professional. L'unità di studio è la **decisione tecnica**, non il video: le spiegazioni comuni dei corsi API, Google Cloud e Bedrock sono accorpate.

## Come usarla

Leggi un capitolo, chiudilo e rispondi alla sua domanda di controllo. Se sai spiegare scelta, alternativa e limite, passa oltre. Apri la trascrizione collegata solo per chiarire un punto o ricostruire una dimostrazione.

| Ordine | Appunti | Risultato atteso |
| --- | --- | --- |
| 1 | [API, stato e output](01-api-contesto-output.md) | Gestire messaggi, budget, streaming e dati strutturati senza corrompere lo stato. |
| 2 | [Prompt ed evaluation](02-prompt-eval.md) | Misurare un miglioramento e scegliere il grader corretto. |
| 3 | [Tool use](03-tool-use.md) | Progettare ed eseguire un ciclo di tool affidabile. |
| 4 | [RAG e ricerca](04-rag-ricerca.md) | Diagnosticare retrieval insufficiente e scegliere l'intervento giusto. |
| 5 | [Workflow e agenti](05-workflow-agenti.md) | Decidere dove serve autonomia e dove conviene un percorso esplicito. |
| 6 | [MCP](06-mcp.md) | Distinguere protocollo, tool calling, tools, resources e prompts. |
| 7 | [Prestazioni, multimodalità e cloud](07-prestazioni-cloud.md) | Scegliere modello, cache, thinking, formato dei documenti e piattaforma. |
| 8 | [Claude Code](08-claude-code.md) | Separare istruzioni, procedure, enforcement e verifica. |
| Ripasso | [Matrice delle decisioni](DECISIONI.md) | Confrontare alternative a partire dai sintomi. |
| Verifica | [Scenari e soluzioni](SCENARI.md) | Motivare scelte senza riconoscere soltanto parole chiave. |
| Provenienza | [Fonti, copertura e limiti](FONTI.md) | Capire da dove arriva una spiegazione e cosa manca. |

## Priorità per uno SWE / AI engineer

**Essenziale:** contratto del tool loop; distinzione validità sintattica/correttezza semantica; evaluation; hybrid retrieval e RRF; workflow contro agente; primitive MCP; cache come prefisso; istruzioni contro enforcement in Claude Code.

**Approfondimento:** reranking e contextual retrieval; gestione dei blocchi thinking e multimodali; differenze tra API native e Bedrock Converse; automazione e verifiche dei run non supervisionati.

**Richiamo:** tokenizzazione, interfaccia della chat, creazione di chiavi, setup dei notebook e panoramiche commerciali. Non occorre rileggere questi tutorial se sai già applicarne i principi. Le caratteristiche numeriche dei prodotti vanno ricontrollate sulla versione usata.

Queste priorità derivano dalle dipendenze tecniche e dal tuo profilo; **non sono pesi ufficiali dell'esame**. I corsi preparatori non equivalgono a un exam blueprint. Questa guida non dichiara di coprire Professional: i video di quel percorso saranno elaborati separatamente.

## Tre percorsi di ripasso

- **Se conosci già le API:** parti dagli [scenari](SCENARI.md), poi recupera i capitoli relativi agli errori.
- **Se implementi agenti ma vuoi consolidare Anthropic:** segui 1 → 3 → 6 → 8, poi evaluation e retrieval.
- **Se vuoi una lettura completa:** segui l'ordine della tabella, poi usa matrice e scenari senza consultare le risposte.

## Convenzioni editoriali

Le spiegazioni riformulano le fonti archiviate nel repository; gli esempi nuovi sono didattici. Le sezioni **Applicazione progettuale** estendono il corso con indicazioni ingegneristiche e non vanno confuse con citazioni della fonte o requisiti dell'esame. I limiti di versione sono espliciti quando una ricetta del corso non è universale.

Le trascrizioni originali restano consultabili. La guida elimina la ripetizione fra corsi, non il percorso necessario per verificare un'affermazione.
