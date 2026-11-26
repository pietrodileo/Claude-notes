# Copertura dell’estrazione

[← Indice del corso](README.md)

Data: 26 novembre 2026. Fonte: corso autenticato Skilljar aperto nel browser dell’utente. Estrazione del DOM didattico delle cinque lezioni, incluse le schermate non attive, le schede interne, le flip card, i tooltip e i contenuti di ripasso già presenti nel documento. Non sono stati acquisiti script applicativi, cookie o credenziali.

Le copie `_source/screens.html` conservano il contenuto HTML delle schermate, senza il sistema di esecuzione del corso. Sono fonti statiche per controllare la conversione, non lezioni interattive offline.

## Copertura

- 108 schermate: 9 + 29 + 22 + 23 + 25.
- Il modulo 4 dichiara 21 schermate nella schermata iniziale, ma il documento contiene 23 schermate, comprese S10A, S10B e S19B. Sono state conservate tutte, con gli identificativi originali.
- Durate del catalogo: 57, 209, 142, 211 e 155 minuti (774 minuti). Alcune durate interne differiscono: modulo 1 indica 59 minuti, modulo 5 indica 139 minuti. I dati originali non sono stati uniformati.
- Esempi, tabelle e codice conservati come materiale didattico; il codice non è stato eseguito né aggiornato rispetto alla documentazione API corrente.
- Quiz e checkpoint: domande, opzioni e materiali presenti nel DOM conservati. Nessuna risposta inviata; feedback e spiegazioni generati solo dopo l’invio non acquisiti. Nessuna chiave di risposta ricostruita.
- Campi di risposta libera trasformati in segnaposto; trascinamenti e abbinamenti rappresentati come testo e opzioni. I contenuti di soluzione già presenti nelle sezioni di ripasso sono inclusi anche quando inizialmente nascosti nell’interfaccia.
- Le schermate di completamento e i contatori del corso sono elementi della fonte, non attestazioni personali. L’apertura delle lezioni può aggiornare automaticamente il progresso registrato da Skilljar.

## Verifiche

Controllati numero e identificativi delle schermate, presenza dei titoli e dei blocchi di codice, conversione delle tabelle, collegamenti locali degli indici e della navigazione. Il manifest riporta i conteggi strutturali per modulo. Non effettuata una verifica tecnica delle affermazioni del corso rispetto alla documentazione Anthropic attuale.

## Verifica video

Controllati tutti e cinque i documenti didattici: non sono presenti elementi video/audio, player incorporati o collegamenti a YouTube, Vimeo, Wistia o altri video riconoscibili. Non è stato quindi necessario integrare trascrizioni. Il controllo riguarda questi cinque moduli, non i corsi esterni citati tra le fonti. [Registro del controllo](video-audit.json).

Acquisite tramite interazione anche tutte le sei spiegazioni dei passaggi del tool-use loop e le sette spiegazioni della traccia di contesto nel modulo 2, integrate nelle rispettive schermate.
