# Fonti, copertura e limiti della guida

[← Guida](README.md)

## Base documentale

Guida redatta il **1 dicembre 2026** sulla revisione `797c563abed5509adf34546b43c5ab8dbc482df2` del repository `pietrodileo/Claude-notes`. Le estrazioni tecniche riportano acquisizione al 29 novembre 2026; i corsi comuni conservano date precedenti.

L'analisi usa indici, schede testuali, appunti ufficiali e trascrizioni pertinenti archiviate. La sintesi è per argomento, non una traduzione integrale o una riscrittura di ogni esercizio. La mappa del curriculum non certifica l'analisi dell'audio né una copertura visiva dei video.

Il [registro del curriculum](COPERTURA.csv) associa tutte le **285 voci tecniche** a un capitolo o all'esclusione motivata di introduzioni, sondaggi, quiz e chiusure. È una mappa delle fonti, non un elenco di 285 concetti diversi. Il campo `mappatura` distingue argomenti consolidati, setup condensato, esercizi e valutazioni non disponibili.

| Materiale | Trattamento |
| --- | --- |
| [Building with the Claude API](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/README.md) | Base comune per API, prompt, eval, tool, retrieval, funzionalità e workflow. |
| [Claude on Google Cloud](../Corso%20preparatorio/Claude%20on%20Google%20Cloud/README.md) | Parte comune accorpata; mantenuti setup Vertex, batch tool, estrazione via tool, reranking e contextual retrieval. |
| [Claude with Amazon Bedrock](../Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/README.md) | Parte comune accorpata; evidenziati Converse, regioni/inference profile, computer use e osservazione degli agenti. |
| [Introduction to MCP](../Corso%20preparatorio/Introduction%20to%20Model%20Context%20Protocol/README.md) | Fonte principale del capitolo MCP; le versioni ripetute nei corsi cloud sono consolidate. |
| [Claude Code in Action](../Corso%20preparatorio/Claude%20Code%20in%20Action/README.md) | Nove lezioni testuali sintetizzate per contesto, procedure, permessi, hook e automazione. |
| [AI Fluency](../AI%20Fluency%20-%20Framework%20%26%20Foundations/README.md) | Richiamo 4D e feedback nel capitolo 2; fondamenti generici lasciati come prerequisito. |
| [Claude 101](../Claude%20101/README.md) | Orientamento e terminologia; non ripetuti i tutorial di interfaccia e le panoramiche di prodotto. |
| [Appunti aggiuntivi API](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/APPUNTI-AGGIUNTIVI.md) | Supporto supplementare, distinto dal programma osservato. |

Ogni capitolo collega le lezioni che sostengono i concetti spiegati. Le pagine sorgenti conservano link originali, SRT e timestamp disponibili: la guida non attribuisce tempi a passaggi riformulati o accorpati.

## Lacune ereditate

Vedi [EXTRACTION.md](../Corso%20preparatorio/EXTRACTION.md) per i dettagli e [video-audit.json](../Corso%20preparatorio/video-audit.json) per la copertura originaria. Dei 244 video tecnici elencati, 241 hanno sottotitoli integrati. Mancano:

- Google Cloud, *Exercise on prompting*: disponibile scheda testuale.
- Bedrock, *Handling tool use responses*: disponibile scheda testuale.
- Bedrock, *Introducing Retrieval Augmented Generation*: disponibile scheda testuale.

Gli argomenti comuni sono spiegati anche attraverso le altre versioni del corso; ciò non ricostruisce il parlato mancante. I sottotitoli possono contenere errori e non descrivono tutto ciò che appare sullo schermo. Gli allegati indicati come non scaricati nell'estrazione non diventano disponibili grazie a questa sintesi.

Nel curriculum i quiz sono voci di accesso alla valutazione: domande successive a Start, risposte e feedback non sono stati estratti. Gli [scenari della guida](SCENARI.md) sono nuovi esercizi didattici. Le lacune dei video di Claude 101 restano documentate nel suo [indice video](../Claude%20101/video/README.md).

## Correzioni editoriali da ricordare

| Formulazione o esempio della fonte | Trattamento nella guida |
| --- | --- |
| Temperature 0 come determinismo totale. | Riduce variabilità; non garantisce determinismo assoluto né correttezza. |
| `content[0].text` / indici fissi di blocchi. | Scorciatoia del tutorial; nel caso generale ispezionare i tipi e preservare i blocchi. |
| Tool choice come garanzia totale di affidabilità. | Distingue scelta del tool, schema e verità semantica. |
| Batch tool descritto come esecuzione simultanea. | Il codice mostrato usa un ciclo sincrono: raggruppamento e concorrenza sono distinti. |
| Schema `arguments` oggetto, poi `json.loads(arguments)` nel batch. | Incoerenza di tipo segnalata; non copiata come codice funzionante. |
| TTL cache di un'ora e soglia 1024 come regole generali. | Valori della fonte, da verificare per modello/provider. |
| Wrapper del notebook scambiati per API pubbliche. | Parametri thinking/fine-grained descritti come specifici dell'esempio. |
| Haiku senza reasoning come attributo della famiglia. | Capacità riferite a una versione, non assenza universale. |
| Embedding sempre in un dato intervallo e normalizzato. | Dipende dal modello; conservata la nozione di spazio e similarità. |
| Codice/UI come attività con errori sempre poco costosi. | Rischio dipendente da accesso, privilegi e ambiente. |
| Hook o test come garanzia totale. | Controlli limitati alle proprietà e ai percorsi effettivamente coperti. |

Queste precisazioni evitano di memorizzare semplificazioni come invarianti. **Non è stata svolta una verifica indipendente dell'intera documentazione prodotto corrente**: prezzi, quote, versioni, trasporti MCP, funzionalità dei piani e flag CLI devono essere controllati prima di implementare una soluzione reale.

Le sezioni «Applicazione progettuale» aggiungono ragionamenti ingegneristici, come idempotenza, dataset di verifica separato, controlli di accesso e gestione dei budget. Non sono citazioni della fonte e non implicano che l'esame le richieda con quella formulazione.

## Perimetro dell'esame e integrazione Professional

Il repository contiene corsi preparatori; questa guida non introduce un blueprint ufficiale indipendentemente verificato e non assegna percentuali d'esame. Le priorità sono editoriali e tarate su un lettore esperto.

Il materiale Professional sarà un livello successivo. Per integrarlo, collegare ciascun nuovo argomento a un prerequisito Foundations, indicare cosa aggiunge/corregge, conservare video e timestamp e distinguere copertura della fonte da requisiti ufficiali. In questa revisione nessun video Professional è incluso.

## Attribuzione

Le fonti dei corsi appartengono ai rispettivi titolari; la riformulazione non assegna loro una nuova licenza. Il richiamo adattato da AI Fluency nel capitolo 2 attribuisce Rick Dakan, Joseph Feller e Anthropic, copyright 2025, ed è soggetto a [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), come i materiali originali indicati. Gli esempi e gli scenari nuovi sono esplicitamente didattici.
