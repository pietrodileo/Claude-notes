# Module 1 Quiz · Platform & Model Selection

*Module 1 · Screen 12 of 14*

Five scenario-style questions. Each presents a professional situation, select the response that best applies the module's selection framework. Approximately five minutes.

## Question 1

An operations analyst runs a weekly inventory reconciliation. Each week she uploads a new inventory file, compares it against a reorder threshold document that has not changed in a year, and produces a formatted exception report. Which configuration best fits this workflow?

- **A.** A new Chat conversation each week, with the threshold document and inventory file pasted in
- **B.** A Project with the threshold document in the knowledge base, standing instructions for the exception format, and Code Execution for the comparison calculations
- **C.** Research with the inventory file uploaded each week
- **D.** Artifacts saved from each week's session as the primary continuity mechanism

<details>
<summary>Explanation</summary>

Recurring task (Project), stable reference document (knowledge base), consistent output format (standing instructions or Skill), accurate numeric comparison (Code Execution).

</details>

## Question 2

A financial planner asks Claude to calculate compound interest on a portfolio scenario with five input variables. Which approach produces the most trustworthy result?

- **A.** Asking Claude to calculate it in a Chat conversation and reviewing the answer manually
- **B.** Uploading the variables to a Project and asking Claude to estimate the figure
- **C.** Using Code Execution to run the calculation and return a verified result
- **D.** Using Research to find comparable portfolio scenarios from public sources

<details>
<summary>Explanation</summary>

Code Execution produces a verified computational result. Prose generation produces a plausible estimate that may contain errors.

</details>

## Question 3

A legal team needs to review 500 standard vendor agreements and classify each as low, medium, or high risk based on a clear, well-defined rubric. The classification criteria are unambiguous and the task will run to completion in one session. Which model is most appropriate?

- **A.** Opus, for highest accuracy on legal content
- **B.** Sonnet, for balanced performance across all professional tasks
- **C.** Haiku, for fast and efficient structured classification at volume
- **D.** The default model, since model selection is not adjustable for this task type

<details>
<summary>Explanation</summary>

Structured classification at high volume with an unambiguous rubric is Haiku's use case. Opus would apply if the classification required nuanced judgment.

</details>

## Question 4

A consultant has been working in a single Claude session for two hours on a complex analysis. In the last 30 minutes, responses have stopped reflecting the analytical framework she defined at the start of the session. What is the most appropriate response?

- **A.** Increase the model tier to Opus to restore output quality
- **B.** Repeat the analytical framework in the current conversation to restore the context
- **C.** Start a new conversation, paste a summary of decisions and progress, and continue from there
- **D.** Enable Research to give Claude access to additional external context

<details>
<summary>Explanation</summary>

The session has hit context degradation. Starting a new conversation from a summary is the correct response. Repeating instructions (B) extends a degraded session. Changing model tier (A) does not address context exhaustion.

</details>

## Question 5

A consultant works on two separate client accounts using Claude and wants to ensure that context from Client A sessions does not appear in Client B sessions. What is the correct configuration?

- **A.** Use Incognito mode for all sessions to prevent any Memory persistence
- **B.** Clear Memory manually at the start of each session before switching clients
- **C.** Set up separate Projects for each client account and use Project-scoped Memory
- **D.** Use a different model tier for each client to maintain separate contexts

<details>
<summary>Explanation</summary>

Project-scoped Memory keeps Memory contexts separate per Project. Separate client Projects with Project-scoped Memory is the correct configuration.

</details>

---

[← Previous](../07-exercise/s11-exercise-pick-the-right-feature-for-the-job.md) · [Course index](../README.md) · [Next →](../09-key-takeaways/s13-five-things-that-hold-across-this-module.md)
