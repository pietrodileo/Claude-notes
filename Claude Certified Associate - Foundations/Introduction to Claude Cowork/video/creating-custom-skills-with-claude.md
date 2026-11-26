# Creating custom Skills with Claude

[Lezione collegata](../02-make-claude-cowork-yours/07-skills-teach-claude-cowork-your-way.md) · [Indice video](README.md) · [Video originale](https://www.youtube.com/watch?v=kS1MJFZWMq4)

## Contenuto del video

Creare e provare una skill di image editing

La demo costruisce una skill di image editing: chiarisce i casi d’uso, limita la prima versione a rotazioni e ritaglio centrale, prepara istruzioni e script, valida e impacchetta la skill, poi la prova su una fotografia. Il test richiede un ritaglio al 50% e una rotazione di 180°. La scheda distingue le scritte a schermo da una trascrizione del parlato, non disponibile.

## Passaggi verificati a schermo

Sintesi editoriale in italiano delle schermate esaminate. I timestamp sono approssimativi; non è una trascrizione integrale di ogni scritta né un’analisi di ogni fotogramma.

- [0:04](https://www.youtube.com/watch?v=kS1MJFZWMq4&t=4) — L’utente chiede una skill di image editing. Claude consulta la documentazione di skill-creator prima di costruirla.

- [0:09](https://www.youtube.com/watch?v=kS1MJFZWMq4&t=9) — Claude chiede esempi d’uso per definire il perimetro: rotazione, scala di grigi, ridimensionamento e watermark sono possibilità da discutere, non tutte funzionalità poi incluse.

- [0:14](https://www.youtube.com/watch?v=kS1MJFZWMq4&t=14) — L’utente sceglie di iniziare con rotazioni e ritaglio centrale. Claude imposta la struttura della skill attorno a questi requisiti.

- [0:18](https://www.youtube.com/watch?v=kS1MJFZWMq4&t=18) — Claude elimina file d’esempio e directory vuote non necessarie e aggiorna SKILL.md: la struttura dipende dal lavoro, non da una lista di cartelle obbligatorie.

- [0:23](https://www.youtube.com/watch?v=kS1MJFZWMq4&t=23) — La skill viene validata e impacchettata in uno ZIP distribuibile. La scheda finale mostra SKILL.md e scripts/edit_image.py e cita più formati immagine supportati.

- [0:33](https://www.youtube.com/watch?v=kS1MJFZWMq4&t=33) — L’utente prova la nuova skill su una foto: ritaglio al 50% e rotazione di 180 gradi.

- [0:42](https://www.youtube.com/watch?v=kS1MJFZWMq4&t=42) — La demo mostra il risultato ritagliato e ruotato. Nel caso esemplificato il ritaglio passa da 1334×2000 a 667×1000 pixel prima della rotazione; è metà di ciascuna dimensione, non metà dell’area.

## Disponibilità della trascrizione

Non è stata ottenuta una traccia di sottotitoli dalla pagina YouTube, anche dopo l’avvio del contenuto originale e il superamento degli annunci. Non viene inventato un parlato. La copertura locale consiste nella scheda visiva con timestamp.
