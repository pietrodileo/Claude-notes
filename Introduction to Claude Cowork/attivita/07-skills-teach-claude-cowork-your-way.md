# Attività — Dentro una skill: tre esempi

[Torna alla lezione](../02-make-claude-cowork-yours/07-skills-teach-claude-cowork-your-way.md)

Esempi originali del simulatore, organizzati per skill e risorsa. Le spiegazioni inglesi e i frammenti di codice sono conservati dalla fonte; titoli e note italiane sono editoriali. I file elencati sono esempi, non allegati scaricabili.

> A skill is a folder. What goes inside depends on the process. Switch between three examples:

## meeting-recap

```text
meeting-recap/
└── SKILL.md
```

### SKILL.md

THE BRIEF

The simplest skill is just this one file — the instructions, with nothing else attached.

```markdown
---
name: meeting-recap
description: Write a recap after any meeting with action items
---
# Meeting recap
## When to use
After any meeting with action items.
## Format
- Decisions
- Action items (owner + date)
- Open questions
## Length
Under 150 words.
```

**Applicazione suggerita dal corso:**

Lock in the recap format once. No template, no script, no examples needed — just the rules.

## board-memo

```text
board-memo/
├── SKILL.md
├── assets/
│   └── brand-template.pptx
└── references/
    ├── 2025-Q4-board-memo.docx
    └── 2026-Q1-board-memo.docx
```

### SKILL.md

THE BRIEF

Tells Cowork what this skill does and how to do it — written like a runbook for a new colleague.

```markdown
---
name: board-memo
description: Draft the monthly board memo in our house format
---
# Board memo
## When to use
Monthly close. Quarterly board prep.
## Process
1. Pull variance from the close folder
2. Section order: Variance → Forecast → Risks → Asks
3. Lead with churn-adjusted ARR
```

**Applicazione suggerita dal corso:**

Codify the unwritten rules — the section order, the question that always comes up — so Cowork doesn’t have to be told them every month.

### assets/

TEMPLATES & BRAND

The actual files Cowork reaches for — templates, brand kits, anything the deliverable needs to look like.

brand-template.pptx

**Applicazione suggerita dal corso:**

Put your team’s slide template here and decks Cowork builds with this skill can match it.

### references/

PRIOR WORK

Your two best past memos — finished work Cowork reads to match the tone, length, and structure.

2025-Q4-board-memo.docx

2026-Q1-board-memo.docx

**Applicazione suggerita dal corso:**

When the easiest way to describe the bar is to show it, not write it down.

## variance-analysis

```text
variance-analysis/
├── SKILL.md
└── scripts/
    └── variance.py
```

### SKILL.md

THE BRIEF

Tells Cowork where the inputs live, what counts as material, and which script to run before writing it up.

```markdown
---
name: variance-analysis
description: Compare actuals vs plan and write up material variances
---
# Variance analysis
## Sources
Actuals: Finance/close/{YYYY-MM}/
Plan: Finance/plan/{YYYY}-plan.xlsx
## What counts as material
>5% AND >$50K. Both, not either.
## Run
1. Call scripts/variance.py
2. One paragraph per material line
```

**Applicazione suggerita dal corso:**

Put the team’s definition of “material” and the write-up format here once. Every month, Cowork applies them without being re-told.

### scripts/

REPEATABLE CALCULATION

A small Python script that does the same calculation, the same way, every time. Say “run variance for May” — Cowork pulls the right files, runs the script, produces the write-up.

```python
# scripts/variance.py
# Same calculation every month, no rounding drift.
def variance(month):
    actuals  = read_close(month)
    plan     = read_plan(month)
    rows = []
    for line in actuals.lines:
        delta_pct = (line.actual - plan[line.id]) / plan[line.id]
        delta_abs = line.actual - plan[line.id]
        if abs(delta_pct) > 0.05 and abs(delta_abs) > 50_000:
            rows.append((line.name, delta_pct, delta_abs))
    return rows
```

**Applicazione suggerita dal corso:**

Pin the calculation you don’t want re-derived — same numbers, same shape, every run. The write-up is the part Cowork drafts; the math is the part the script owns.

> **Nota editoriale:** il frammento di `variance.py` è illustrativo. Richiama funzioni non definite nell’esempio e non gestisce tutti i casi, come un valore di piano pari a zero. La soglia del caso è congiunta: oltre il 5% **e** oltre 50.000 dollari.
