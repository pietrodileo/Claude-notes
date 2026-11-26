# 02 — How Generative AI Works

![Generative AI overview contrasting analysis and generation, then showing enabling developments, training stages, deployment, and context-window contents](02-how-generative-ai-works.png)

## What the diagram shows

The first comparison separates analyzing existing information from generating new content: classifying an email as spam is an analysis task, while writing a new email is a generation task. The course groups three developments behind modern large language models: transformer architecture, extensive digital training data, and powerful computing.

The process strip distinguishes **pre-training**, where a model learns language patterns by predicting continuations across many text examples; **fine-tuning**, which further trains it to follow instructions and provide helpful responses; and **deployment**, where a prompt and context guide a response based on learned patterns.

The context window is the bounded information the model can consider at one time. It can include the current prompt, conversation history, and supplied information, subject to its limit. An in-context example can shape the current response; the diagram distinguishes this from fine-tuning and from learning new model weights.

**Key distinction:** the course describes generation from learned patterns, not retrieval of a prewritten answer. The context-window contents shown are examples, not an exhaustive list.

**Course reference:** Generative AI fundamentals; Understanding Generative AI handout.

