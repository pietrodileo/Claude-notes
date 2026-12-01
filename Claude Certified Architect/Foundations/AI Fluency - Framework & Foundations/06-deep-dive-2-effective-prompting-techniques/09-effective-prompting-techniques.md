# Effective prompting techniques

[Lezione originale](https://anthropic-partners.skilljar.com/ai-fluency-framework-foundations/291895) · Estratto il 14 novembre 2026

---

What you'll learn

By the end of this lesson, you'll be able to:

- Understand what prompt engineering is and why it matters for productive AI collaboration
- Apply six foundational prompting techniques to improve your AI interactions
- Identify common patterns that lead to successful AI interactions
- Troubleshoot and refine prompts when AI responses don't meet your needs

## Effective Prompting Techniques

[▶ Guarda il video](https://www.youtube.com/watch?v=2YCaBqP8muw)

This video explores practical skills for crafting effective prompts when working with AI assistants like Claude. We explain that prompt engineering is simply the practice of designing effective instructions for AI systems, combining familiar human communication principles with AI-specific considerations. We introduce six foundational techniques: giving context, showing examples of desired outputs, specifying constraints, breaking complex tasks into steps, asking the AI to think first, and defining the AI's role or tone. We also share troubleshooting strategies for when responses aren't quite right and highlight common patterns that lead to successful interactions.

#### Key takeaways

- Effective prompting combines clear communication principles with AI-specific techniques
- Six foundational prompting techniques: 

  - Give context: Be specific about what you want, why you want it, and relevant background
  - Show examples: Demonstrate the output style or format you're looking for
  - Specify constraints: Clearly define format, length, and other output requirements
  - Break complex tasks into steps: Guide the AI through multi-step reasoning
  - Ask the AI to think first: Give space for the AI to work through its process
  - Define the AI's role or tone: Specify how you want the AI to communicate
- The "secret weapon": Ask the AI itself to help improve your prompt
- Successful prompting is iterative (and perhaps also collaborative with the AI!). Expect to refine your approach based on results
- Common successful patterns include providing clear task overviews, format specifications, explicit constraints, and relevant background information

## Approfondimenti da video e schede

> Integrazione didattica aggiunta il 14 novembre 2026, basata sul parlato del video e sulla scheda PDF collegata. Le spiegazioni sono in italiano; citazioni, prompt e didascalie restano nella lingua originale. Sintesi e collegamenti didattici sono distinti dalle fonti.

### Le sei tecniche con prompt da confrontare e riutilizzare

Gli esempi seguenti integrano nel corpo della lezione la [scheda 6 Techniques for Effective Prompt Engineering](../risorse/DD2_Handout__6_Effective_Prompting_Techniques.pdf). I prompt restano in inglese; le spiegazioni sono in italiano. L’esempio della seconda tecnica è adattato selezionando una sola coppia corretta dalla scheda.

#### 1. Provide context

**Prima:**

> Tell me about climate change.

**Dopo:**

> Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade.

Il secondo prompt precisa quantità, argomento, area geografica e periodo. Nel video l’esempio viene ampliato con lo scopo del colloquio in Indonesia e il livello di preparazione della persona. [Video, 2:15–3:31](https://www.youtube.com/watch?v=2YCaBqP8muw&t=135s).

#### 2. Show examples of what “good” looks like

**Prima:**

> Please convert this technical statement to plain language: “The platform implements end-to-end encryption protocols to safeguard data integrity.”

**Dopo, adattamento con un esempio:**

> Here is an example of how to convert technical jargon into plain language:
>
> Original: “The interface leverages intuitive design paradigms.”
>
> Plain: “The design is easy to understand and use.”
>
> Now, please convert this technical statement to plain language: “The platform implements end-to-end encryption protocols to safeguard data integrity.”

L’esempio rende osservabile lo stile desiderato: la richiesta ora contiene sia il compito sia un modello di trasformazione. [Video, 3:33–4:51](https://www.youtube.com/watch?v=2YCaBqP8muw&t=213s).

**Nota editoriale:** la scheda contiene anche una coppia che semplifica “quadratic speedup” in “roughly twice as fast”. È imprecisa e non è stata usata nel prompt qui sopra: un miglioramento quadratico non equivale in generale a un fattore costante di due. La [trascrizione della scheda](../risorse/six-effective-prompting-techniques.md#2-show-examples-of-what-good-looks-like) conserva l’esempio originale con la nota.

#### 3. Specify output constraints

**Prima:**

> Design me a personal art portfolio website.

**Dopo:**

> Create a clean, modern single-page portfolio website with these sections: Hero, About Me, Skills, Portfolio/Projects, Experience, and Contact. Make the navigation menu sticky and responsive, with hamburger menu on mobile. Use a sunset color palette and add a dark/light mode toggle.

Il prompt definisce struttura, navigazione, comportamento su mobile e scelte visive. Puoi quindi valutare il risultato rispetto a requisiti espliciti. [Video, 4:53–5:34](https://www.youtube.com/watch?v=2YCaBqP8muw&t=293s).

#### 4. Break complex tasks into steps

**Prima:**

> Analyze this quarterly sales data.

**Dopo:**

> I’d like to analyze this quarterly sales data. Please approach this by:
>
> 1. Identifying top-performing products.
> 2. Comparing current quarter to previous quarter.
> 3. Highlighting unusual patterns or trends.
> 4. Suggesting possible reasons for these trends.

Qui specifichi il **Process**: quali operazioni svolgere e in quale ordine, separando il confronto dei dati dalla proposta di spiegazioni. [Video, 5:36–6:49](https://www.youtube.com/watch?v=2YCaBqP8muw&t=336s).

#### 5. Ask it to think first

> Before answering, please think through this problem carefully. Consider the different factors involved, potential constraints, and various approaches before recommending the best solution.

La scheda propone di dare spazio alla valutazione di fattori, vincoli e alternative prima della raccomandazione. Il video chiarisce quando questa indicazione può essere utile e quando il modello già prevede una fase di elaborazione. [Video, 6:51–7:53](https://www.youtube.com/watch?v=2YCaBqP8muw&t=411s).

#### 6. Define the AI’s role

> Please explain how rainbows form from the perspective of an experienced science teacher speaking to a bright 10-year-old who’s interested in science.

Il prompt combina ruolo, pubblico e livello della spiegazione. Il video aggiunge anche il caso di un esperto UX che esamina un wireframe concentrandosi su navigazione e accessibilità. [Video, 7:56–8:43](https://www.youtube.com/watch?v=2YCaBqP8muw&t=476s).

### Gli esempi e i passaggi aggiuntivi vanno usati quando servono

Il video consiglia di provare prima una richiesta semplice: gli esempi possono diventare utili quando vuoi uno stile preciso difficile da descrivere. Quando li aggiungi, includi casi diversi che rappresentino la varietà attesa. Anche la scomposizione dettagliata può essere superflua per compiti semplici; acquista valore quando vuoi trasferire un metodo specifico o la tua esperienza nel dominio. [Rivedi 4:00–4:51](https://www.youtube.com/watch?v=2YCaBqP8muw&t=240s) e [6:21–6:49](https://www.youtube.com/watch?v=2YCaBqP8muw&t=381s).

### Pensare prima e spiegare dopo hanno scopi diversi

Il video distingue lo spazio dato alla valutazione **prima** di eseguire il compito dalla richiesta di una spiegazione **dopo** l’esecuzione. Precisa inoltre che i modelli di ragionamento possono già prevedere una fase di elaborazione prima della risposta: il suggerimento va adattato al modello utilizzato. [Rivedi 6:51–7:53](https://www.youtube.com/watch?v=2YCaBqP8muw&t=411s).

### Il prompt può essere costruito insieme all’AI

Se non sai come formulare la richiesta, spiega il tuo obiettivo e la difficoltà che incontri, poi chiedi aiuto per costruire il prompt. La scheda propone questo testo riutilizzabile, chiamandolo **Secret Weapon**:

> I’m trying to get you, Claude, to help me with [goal]. I’m not sure how to phrase my request to get the best results. Can you help me craft an effective prompt for this?

Sostituisci `[goal]` con l’obiettivo concreto. È l’ulteriore tecnica che il video presenta dopo le sei principali. [Rivedi 8:45–9:16](https://www.youtube.com/watch?v=2YCaBqP8muw&t=525s).

### Quando una conversazione si blocca

Tra le possibilità richiamate: aggiungere contesto, mostrare esempi, suddividere il compito, provare varianti, cambiare formato o iniziare una conversazione nuova se quella attuale è fuori strada. Tra gli errori ricorrenti: obiettivi vaghi, compiti non correlati accumulati insieme e assenza di feedback. [Rivedi 9:17–10:59](https://www.youtube.com/watch?v=2YCaBqP8muw&t=557s).

## Exercises

### Reflection

Before moving on, take a moment to consider:

- Which of the six prompting techniques do you think would most enhance your current AI interactions?
- Think of a recent AI interaction that didn't meet your needs. Which techniques might have improved the outcome?
- How does understanding these prompting techniques connect to the Description competency from the AI Fluency Framework?

If you like, revisit Bad Prompt Makeover from the previous lesson to give these prompting principles a workout.

#### What’s next

In the next lesson, we'll explore Discernment, the third core AI Fluency competency. Both this Deep Dive and the lesson preceding it focused on how to communicate effectively with AI and how to practice good Description. Discernment addresses the equally important challenge of thoughtfully evaluating what AI produces in response—the other half of the conversation!

#### Feedback

As you progress through the course, we'd love to hear from you about how you are using concepts from the course in your life, work, or classes and any feedback you may have. [Share your feedback here.](https://forms.gle/zURqLbVgdDqGhHZk9)

#### Acknowledgments and license

*Copyright 2025 Rick Dakan, Joseph Feller, and Anthropic. Released under the CC BY-NC-SA 4.0 license.**This course is based on The AI Fluency Framework by Dakan and Feller.**Supported in part by the Higher Education Authority, Ireland, through the National Forum for the Enhancement of Teaching and Learning.*

## Materiale di supporto

- **6 Techniques for Effective Prompt Engineering**: [scheda in Markdown](../risorse/six-effective-prompting-techniques.md) · [PDF originale](../risorse/DD2_Handout__6_Effective_Prompting_Techniques.pdf).

---

[↑ Indice](../README.md) · [📖 Vocabolario](../VOCABULARY.md) · [← Precedente](../05-description/08-a-closer-look-at-description.md) · [Successiva →](../07-discernment/10-a-closer-look-at-discernment.md)
