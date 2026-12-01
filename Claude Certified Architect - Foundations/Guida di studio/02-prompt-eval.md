# 2. Prompt engineering ed evaluation

[← Guida](README.md) · [Successivo: tool use →](03-tool-use.md)

## Il prompt è una specifica misurabile

Un buon prompt esplicita **compito, input, vincoli, output e comportamento nei casi limite**. Per un engineer, il punto non è trovare una formula speciale: è ridurre le interpretazioni compatibili con le istruzioni.

Le quattro tecniche centrali del corso si completano:

| Tecnica | Problema che affronta | Esempio didattico |
| --- | --- | --- |
| Clear and direct | Il compito è implicito o disperso nel contesto. | «Estrai le scadenze dal contratto». |
| Specificità | Più risultati diversi rispettano la richiesta. | «Data ISO 8601, clausola sorgente, `null` se assente». |
| Delimitatori XML | Istruzioni, esempi e dati sono mescolati. | Separare `<contract>` da `<examples>`. |
| One-shot / multi-shot | Formato, stile o casi ambigui sono difficili da descrivere. | Esempi con scadenza esplicita, relativa e assente. |

I tag sono delimitatori semantici, non sintassi magica né una barriera di sicurezza. Un documento fra tag può comunque contenere istruzioni ostili: l'applicazione deve mantenere la distinzione tra dato e autorità.

La specificità può riguardare il prodotto finale oppure i passaggi del compito. Se imponi molti passaggi, chiediti se debbano essere parte di una singola richiesta o di un workflow verificabile. Più istruzioni non significano automaticamente più affidabilità.

Gli esempi devono essere corretti, rappresentativi e coerenti con le regole. Servono soprattutto a mostrare i casi che il prompt sbaglia: sarcasmo nella classificazione, input incompleto, formato insolito. Gli output migliori osservati nelle eval sono candidati utili, dopo revisione.

## Il ciclo di evaluation

`baseline → dataset → esecuzione → grading → analisi degli errori → modifica → confronto`.

Il corso costruisce una pipeline minima: interpolare un test case nel prompt, inviarlo al modello, conservare output e giudizio, aggregare i risultati. Il beneficio è confrontare versioni sulla stessa base, anziché fidarsi dell'ultima risposta convincente.

Un dataset descrive il dominio reale, non soltanto l'happy path. Può essere manuale o generato dal modello; la generazione sintetica accelera il lavoro ma non dimostra che la distribuzione sia rappresentativa.

**Applicazione progettuale.** Conserva casi reali anonimizzati, casi limite e input senza soluzione. Se trasformi un caso in esempio nel prompt, non usarlo anche come prova indipendente della generalizzazione. Tieni un insieme di verifica separato e registra modello, prompt, parametri, tool e versione del dataset: altrimenti il miglioramento può dipendere da un'altra variabile.

## Scegliere il grader

| Grader | Adatto a | Non basta per |
| --- | --- | --- |
| Code | Parsing, schema, campi obbligatori, vincoli numerici, test eseguibili. | Giudizi aperti non formalizzati. |
| Model | Pertinenza, completezza, rispetto di criteri semantici, valutazione di testo aperto. | Garantire correttezza o eliminare il bisogno di calibrazione. |
| Human | Ambiguità, calibrazione, qualità di dominio, revisione di errori ad alto impatto. | Valutare automaticamente grandi volumi a costo ridotto. |

Il model grader riceve richiesta, risposta e rubrica. Chiedere punti di forza, debolezze e una motivazione breve rende il punteggio interpretabile e aiuta a correggere il prompt. Non trasforma però il giudizio in ground truth.

Un `json.loads` dimostra parsabilità, `ast.parse` dimostra sintassi Python e `re.compile` validità formale di una regex. Nessuno dei tre verifica che il programma o l'espressione risolva il problema. Quando il comportamento è verificabile, usa casi con risultati attesi.

## Non nascondere gli errori nella media

Nel tutorial, punteggi sintattici e semantici possono essere mediati. È una dimostrazione semplice, non una regola universale per il rilascio.

**Applicazione progettuale.** Se JSON invalido rende l'output inutilizzabile, trattalo come errore bloccante: un giudizio semantico alto non lo compensa. Guarda anche i risultati per categoria e il tasso di fallimento, non solo il punteggio medio. Un miglioramento sui casi frequenti può peggiorare sistematicamente un gruppo meno rappresentato.

Un LLM judge può preferire verbosità o stile, giudicare male una soluzione sottile o essere influenzato dal contenuto che valuta. Definisci criteri ancorati a evidenze e confrontali con un campione umano. I punteggi dei piccoli dataset dimostrativi del corso non sono percentuali attese in produzione.

## Sequenza pratica di miglioramento

1. Definisci il successo prima di riscrivere il prompt.
2. Misura il comportamento corrente e leggi gli errori.
3. Correggi l'ambiguità concreta: dati mancanti, formato, termini, esempi o passaggi.
4. Riesegui gli stessi casi e controlla regressioni sulle altre categorie.
5. Valuta modello, thinking o architettura diversa solo dopo aver identificato il collo di bottiglia.

Se il retrieval non include l'informazione necessaria, un prompt più eloquente non la recupera. Se un calcolo deve essere esatto, un tool deterministico può essere la scelta migliore. Le eval servono anche a capire **che tipo di intervento** occorre.

## Richiamo AI Fluency

Il framework 4D rende esplicito il ciclo umano: **Delegation** decide cosa affidare all'AI; **Description** specifica prodotto, processo e comportamento; **Discernment** valuta output e collaborazione; **Diligence** assume responsabilità per sistemi scelti, trasparenza e risultati utilizzati. Description e Discernment formano un ciclo di feedback.

Per il tuo profilo, il punto operativo è definire delega e criteri di verifica insieme. Automation esegue un compito delimitato; augmentation supporta il lavoro umano; agency delega attività con maggiore autonomia. Non sono sinonimi dei singoli pattern di orchestrazione del capitolo 5.

## Scenario di controllo

Una nuova versione migliora il voto medio da 8 a 9, ma il 10% degli output non si può parsare. La rilasci? Dipende dai requisiti, ma se il consumer richiede JSON valido il formato è un gate: prima risolvi quel fallimento. Controlla inoltre che i test non siano diventati esempi del prompt.

## Fonti

- API: [workflow di eval](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/04-prompt-evaluation/017-a-typical-eval-workflow.md), [dataset](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/04-prompt-evaluation/018-generating-test-datasets.md), [model grading](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/04-prompt-evaluation/020-model-based-grading.md), [code grading](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/04-prompt-evaluation/021-code-based-grading.md), [prompt engineering](../Corso%20preparatorio/Building%20with%20the%20Claude%20API/05-prompt-engineering-techniques/024-prompt-engineering.md).
- AI Fluency: [framework](../AI%20Fluency%20-%20Framework%20%26%20Foundations/risorse/framework-summary.md), [Description](../AI%20Fluency%20-%20Framework%20%26%20Foundations/risorse/description-summary.md), [Discernment](../AI%20Fluency%20-%20Framework%20%26%20Foundations/risorse/discernment-summary.md), [Diligence](../AI%20Fluency%20-%20Framework%20%26%20Foundations/risorse/diligence-summary.md). Materiale di Rick Dakan, Joseph Feller e Anthropic, copyright 2025, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); il richiamo italiano è un adattamento sintetico soggetto alla stessa licenza.
