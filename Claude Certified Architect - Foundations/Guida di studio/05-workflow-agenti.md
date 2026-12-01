# 5. Workflow e agenti: quanta autonomia serve?

[← Guida](README.md) · [Successivo: MCP →](06-mcp.md)

## La distinzione è il controllo del percorso

In un **workflow**, l'applicazione determina il percorso delle operazioni. Può includere decisioni LLM, rami e cicli: non deve essere una sequenza lineare. In un **agente**, il modello sceglie dinamicamente come usare gli strumenti per raggiungere un obiettivo.

Non contare le chiamate per distinguerli. Una singola chiamata a tool non dimostra un'architettura agentica; una pipeline di dieci chiamate può essere interamente predefinita. Il criterio è chi decide il prossimo passo e su quali osservazioni.

Parti dal sistema più semplice che soddisfa il compito. Se conosci il processo, un workflow è più facile da testare, strumentare e vincolare. L'agente aggiunge flessibilità quando compiti e percorsi non sono prevedibili, con costo di verifica, latenza e variabilità maggiori.

## I pattern del corso

| Pattern | Forma | Sceglilo quando | Trade-off |
| --- | --- | --- | --- |
| Chaining | A → B → C, con eventuali controlli intermedi. | Le attività dipendono dai risultati precedenti. | Latenza cumulativa e propagazione degli errori. |
| Parallelization | Più sottocompiti indipendenti → aggregatore. | Servono valutazioni separate o sezioni indipendenti. | Più richieste, costo e gestione dei risultati parziali. |
| Routing | Classificazione → pipeline specializzata. | Esistono categorie riconoscibili con trattamenti diversi. | Il router può selezionare il ramo sbagliato. |
| Evaluator-optimizer | Produzione → valutazione → revisione. | La qualità si può giudicare con criteri utilizzabili per correggere. | Più iterazioni e possibile convergenza apparente. |
| Agent loop | Osserva → decide → agisce → osserva. | Il percorso emerge dall'ambiente e dai risultati. | Esecuzione e successo meno prevedibili. |

**Chaining.** La revisione può essere uno step separato quando generazione e rispetto dei vincoli competono nello stesso prompt. Fra due step puoi eseguire codice deterministico: parsing, controlli o trasformazioni. Non aggiungere un LLM quando basta una funzione.

**Parallelization.** Il corso valuta lo stesso oggetto rispetto a materiali diversi con prompt specializzati, poi aggrega. La latenza dei rami concorrenti è circa quella del ramo più lento, più aggregazione e overhead; il costo include tutti i rami. Non è automaticamente più economico. Rami che modificano lo stesso stato richiedono coordinamento.

**Routing.** Solo il ramo selezionato riceve il lavoro; è diverso dal fan-out a tutti gli specialisti. Il router può anche scegliere un modello meno costoso per task semplici. Verifica categorie, gestione degli input ambigui e comportamento fuori dominio.

**Evaluator-optimizer.** Nell'esempio image-to-CAD, un produttore costruisce il modello, un rendering lo rende osservabile e un valutatore lo confronta con l'immagine originale. Il feedback deve indicare come correggere, non soltanto un voto. Servono un criterio di accettazione e un limite di iterazioni.

## Progettare strumenti e osservazioni insieme

Strumenti semplici e componibili permettono al modello di adattarsi a compiti non previsti. Claude Code combina lettura, ricerca, shell ed editing per implementare funzionalità senza un tool per ogni possibile refactoring.

Il vantaggio di uno strumento generico è la flessibilità; il rischio è l'ampiezza delle azioni possibili. **Applicazione progettuale:** scegli l'astrazione minima utile al dominio. Un assistente di billing può avere un tool specifico per creare una richiesta di rimborso, invece di una shell con accesso illimitato al database.

Ogni azione deve produrre un'osservazione verificabile. Leggere il codice prima di modificarlo, controllare il risultato di una API o acquisire uno screenshot dopo un'interazione sono forme dello stesso principio: l'agente deve sapere in che stato si trova.

Il computer use segue il tool loop: il modello propone input del mouse o della tastiera, un ambiente li esegue e restituisce osservazioni. La UI è dinamica; senza feedback, il modello può continuare ad agire su uno stato ormai falso.

## Successo, arresto e recupero

«L'agente dice di avere finito» è una dichiarazione, non una condizione di successo. Definisci cosa osservare: test passati, file prodotto, stato verificato del sistema o criteri espliciti di qualità.

**Applicazione progettuale.** Imposta budget di turni, tempo e costo; conserva checkpoint; distingui letture, scritture reversibili e azioni difficili da annullare. Se manca un'informazione decisiva, chiedila anziché indovinarla. Dopo un errore ripetuto senza nuove informazioni, l'escalation può essere migliore di un altro retry.

Non è necessario scegliere un solo stile per l'intero prodotto. Un workflow può includere una fase agentica delimitata e riportarne il risultato a validatori deterministici. È spesso una soluzione utile quando solo una parte del compito richiede esplorazione.

## Scenario di controllo

Devi estrarre dati da contratti e scrivere un report con sezioni fisse. Serve un agente autonomo? Se gli step sono noti, preferisci parsing/estrazione, validazione e generazione in un workflow. Un agente può essere utile in una fase limitata di ricerca di clausole collegate, se i documenti richiedono navigazione non prevedibile. La maggiore autonomia va motivata da un bisogno concreto.

## Fonti

- API: [workflow e evaluator-optimizer](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/076-agents-and-workflows.md), [parallelization](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/077-parallelization-workflows.md), [chaining](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/078-chaining-workflows.md), [routing](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/079-routing-workflows.md), [strumenti componibili](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/080-agents-and-tools.md), [environment inspection](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/081-environment-inspection.md), [confronto](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/11-agents-and-workflows/082-workflows-vs-agents.md).
- Bedrock: [computer use](../Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/09-agents/080-how-computer-use-works.md), [qualità degli agenti](../Corso%20preparatorio/Claude%20with%20Amazon%20Bedrock/09-agents/081-qualities-of-agents.md). Le valutazioni del corso sul basso costo degli errori dipendono dall'ambiente: accesso a produzione o a una sessione autenticata può cambiare molto il rischio.
