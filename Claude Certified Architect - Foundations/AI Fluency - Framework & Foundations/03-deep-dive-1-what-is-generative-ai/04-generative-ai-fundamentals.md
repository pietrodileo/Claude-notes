# Generative AI fundamentals

[Lezione originale](https://anthropic-partners.skilljar.com/ai-fluency-framework-foundations/291879) · Estratto il 14 novembre 2026

---

What you'll learn

By the end of this lesson, you'll be able to:

- Define generative AI and how it differs from other AI types
- Recognize the key characteristics and technological foundations of generative AI

## Generative AI fundamentals

*(6 minutes)*

[▶ Guarda il video](https://www.youtube.com/watch?v=RyvXxApfHkk)

This video introduces the concept of generative AI, focusing on its ability to create new content rather than just analyzing what already exists. We walk through how large language models (LLMs) like Claude actually work and the technological journey that made them possible, from algorithmic breakthroughs like the transformer architecture to vast training datasets and powerful computing. We also explain how these systems learn through pre-training and fine-tuning and discuss concepts like context windows and emergent capabilities.

## Approfondimenti da video e schede

> Integrazione didattica aggiunta il 14 novembre 2026, basata sul parlato del video e sulla scheda PDF collegata. Le spiegazioni sono in italiano; citazioni, prompt e didascalie restano nella lingua originale. Sintesi e collegamenti didattici sono distinti dalle fonti.

### Classificare un’email e scriverne una sono operazioni diverse

Il video contrappone un sistema che riconosce se un’email è spam a uno che scrive un’email nuova: il primo analizza e classifica dati esistenti, il secondo genera contenuto. È l’esempio introduttivo usato per spiegare il significato di **generative**. [Rivedi 0:37–1:04](https://www.youtube.com/watch?v=RyvXxApfHkk&t=37s).

### Tre sviluppi che si sono rafforzati a vicenda

| Sviluppo | Spiegazione del video |
| --- | --- |
| **Algoritmi e architetture** | I transformer hanno migliorato la capacità di elaborare sequenze e relazioni tra parole lontane nel testo. |
| **Disponibilità di dati** | Siti, codice e altri testi forniscono numerosi esempi di linguaggio e conoscenza. |
| **Potenza di calcolo** | GPU, TPU e cluster permettono l’addestramento su grandi quantità di dati. |

Il video collega questi fattori alle **scaling laws**, osservazioni empiriche sull’andamento delle prestazioni al crescere di scala e risorse, e alle capacità emergenti descritte nel corso. [Rivedi 1:31–3:20](https://www.youtube.com/watch?v=RyvXxApfHkk&t=91s).

### Pre-training, Fine-tuning e Deployment: la sequenza della scheda

La [scheda Understanding Generative AI](../risorse/DD1_Handout__Overview_of_Generative_AI.pdf) organizza il funzionamento in tre passaggi. La tabella li integra con la spiegazione del video:

| Fase | Cosa accade | Dove collocarla |
| --- | --- | --- |
| **Pre-training** | Il modello impara regolarità del linguaggio prevedendo la continuazione di moltissimi esempi di testo. Il video usa l’immagine di una complessa mappa di linguaggio e conoscenza. | Addestramento iniziale. |
| **Fine-tuning**, nella terminologia del corso | Ulteriore addestramento per seguire istruzioni e produrre risposte utili e appropriate, anche tramite feedback umano e reinforcement learning. | Adattamento del comportamento dopo il pre-training. |
| **Deployment** | Il modello viene reso disponibile all’uso: riceve prompt e genera risposte usando il contesto e i modelli appresi durante l’addestramento. | Utilizzo del modello addestrato. |

**Da distinguere:** fornire un esempio nella conversazione permette al modello di adattare la risposta nel contesto corrente; questo passaggio non equivale a effettuare un nuovo fine-tuning. La risposta viene generata, senza limitarsi a recuperare una risposta già pronta da un archivio.

[Rivedi 3:22–4:49](https://www.youtube.com/watch?v=RyvXxApfHkk&t=202s) e [5:41–5:49](https://www.youtube.com/watch?v=RyvXxApfHkk&t=341s).

### Context window come memoria di lavoro

L’analogia della **memoria di lavoro** aiuta a capire cosa comprende il contesto: richieste, risposte e informazioni fornite nella conversazione, entro un limite. Il video distingue inoltre l’**in-context learning**, cioè l’adattamento a un compito tramite istruzioni o esempi nel prompt, da un nuovo addestramento del modello. [Rivedi 4:51–5:49](https://www.youtube.com/watch?v=RyvXxApfHkk&t=291s).

#### Feedback

As you progress through the course, we'd love to hear from you about how you are using concepts from the course in your life, work, or classes and any feedback you may have. [Share your feedback here.](https://forms.gle/zURqLbVgdDqGhHZk9)

#### Acknowledgments and license

*Copyright 2025 Rick Dakan, Joseph Feller, and Anthropic. Released under the CC BY-NC-SA 4.0 license.* *This course is based on The AI Fluency Framework by Dakan and Feller.* *Supported in part by the Higher Education Authority, Ireland, through the National Forum for the Enhancement of Teaching and Learning.*

## Materiale di supporto

- **Understanding Generative AI**: [scheda in Markdown](../risorse/understanding-generative-ai.md) · [PDF originale](../risorse/DD1_Handout__Overview_of_Generative_AI.pdf).

---

[↑ Indice](../README.md) · [📖 Vocabolario](../VOCABULARY.md) · [← Precedente](../02-the-ai-fluency-framework/03-the-4d-framework.md) · [Successiva →](05-capabilities-limitations.md)
