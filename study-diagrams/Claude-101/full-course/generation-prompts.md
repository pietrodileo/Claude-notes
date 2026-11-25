# Claude 101 — generation prompts

**Production material only. No images have been generated.**

[Read the shared generation handoff first](../../GENERATION-HANDOFF.md). Each linked prompt is independently usable and repeats the complete art direction.

## Visual reference inputs

- [study-diagrams/AI-Fluency-Framework-and-Foundations/full-course/01-ai-fluency-framework.png](../../AI-Fluency-Framework-and-Foundations/full-course/01-ai-fluency-framework.png)
- [study-diagrams/AI-Fluency-Framework-and-Foundations/full-course/06-six-effective-prompting-techniques.png](../../AI-Fluency-Framework-and-Foundations/full-course/06-six-effective-prompting-techniques.png)
- [study-diagrams/AI-Fluency-Framework-and-Foundations/full-course/07-discernment-and-feedback-loop.png](../../AI-Fluency-Framework-and-Foundations/full-course/07-discernment-and-feedback-loop.png)

Use reference 01 and 06 for most pages. For evaluation loops use 06 and 07. Two references per generation are sufficient. Reference filenames refer to the existing AI Fluency collection, not this new collection.

## 01/10 — Choose the shape of work

- Output: `01-choose-the-shape-of-work.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 175 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

Three equal comparison columns with a person-and-speech-bubble, folder-to-deliverable, and codebase-with-terminal illustration. Add a shared capabilities band and a bottom distinction strip. Do not draw a progression from Chat to Cowork to Code.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 01/10 — CHOOSE THE SHAPE OF WORK

CORE IDEA
Claude is a thinking partner for writing, research, analysis, coding, and learning.
You bring the context, expertise, and judgment.
Access Claude through web, desktop, and mobile apps.

1 · CHAT
Work turn by turn: ask, review, steer, and refine.
Use it for questions, brainstorming, and drafts you shape together.

2 · COWORK
Describe an outcome; Claude plans, executes, and delivers multi-step work.
Use it for work across files and tools, with a finished deliverable.

3 · CLAUDE CODE
Work inside a codebase: read and edit source files, run commands, and test changes.
Use it for software development.

COURSE EXAMPLES
CHAT — Discuss an unfamiliar dashboard and ask follow-up questions.
COWORK — Read a folder of project documents and produce a summary memo.
CODE — Build and test software in a repository.

KEY DISTINCTION
A deck or document alone does not require Cowork: artifacts can be created in a conversation.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

Use only the relationships and examples explicitly stated in the copy. No extra teaching claims or invented outcomes.

### Source mapping — outside the image

- [Claude 101/01-meet-claude/01-what-is-claude.md](../../../Claude%20101/01-meet-claude/01-what-is-claude.md): Key takeaways; Understanding Claude’s capabilities → core idea.
- [Claude 101/01-meet-claude/04-how-youll-work-with-claude-on-your-desktop.md](../../../Claude%20101/01-meet-claude/04-how-youll-work-with-claude-on-your-desktop.md): Working with Claude on your desktop; Working with Claude, turn by turn; Handing work off to Claude; Building software with Claude Code → all mode cards and examples.

## 02/10 — Prompt with context, task, and rules

- Output: `02-prompt-with-context-task-and-rules.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 169 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

Three numbered prompt ingredients above an annotated course-example report brief. Illustrate a role card, task checklist, and output specification feeding the same report. Place uploads and iteration as two small bottom panels.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 02/10 — PROMPT WITH CONTEXT, TASK, AND RULES

1 · SET THE STAGE
State your role, objective, and relevant background.

2 · DEFINE THE TASK
Name the action: write, analyze, build, or research.

3 · SPECIFY RULES
Give the format, style, tone, constraints, and useful examples.

COURSE EXAMPLE · INVESTOR PITCH
CONTEXT — Marketing lead at an indie streaming startup preparing a Series A pitch.
TASK — Research the independent film streaming market: trends, competitors, and growth opportunities.
RULES — Current web research with citations; a professional report of up to 5 pages.
SECTIONS — Executive summary · market analysis · competitive landscape · growth opportunities.

ADD CONTEXT
Upload relevant documents, spreadsheets, code, or images.
Memory can retain your role and preferences across conversations; review, edit, or delete it in Settings.

ITERATE
Ask follow-up questions, give specific feedback, or redirect the conversation.
Talk naturally and clearly, as you would to a coworker.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

The investor brief is a faithful summary of the source prompt, not a verbatim quotation. Do not invent market findings, charts, investor names, or a successful business result. Do not reproduce the deprecated Use style menu.

### Source mapping — outside the image

- [Claude 101/01-meet-claude/02-your-first-conversation-with-claude.md](../../../Claude%20101/01-meet-claude/02-your-first-conversation-with-claude.md): Writing effective prompts; Putting it together → ingredients and example; Adding context; Iterating on Claude’s responses → bottom panels; Personalizing Claude → memory.

## 03/10 — Iterate and evaluate your results

- Output: `03-iterate-and-evaluate.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 194 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

Use a compact five-row diagnosis table on the left and an actual four-step evaluation loop on the right. Add four equal 4D chips and a bottom known-data example. A magnifier must inspect a result against a reference, not certify it automatically.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 03/10 — ITERATE AND EVALUATE YOUR RESULTS

1 · DIAGNOSE THE RESPONSE
Too generic → add audience, role, and constraints.
Wrong length → specify the length.
Wrong format → show an example or explicit structure.
Wrong tone → describe the tone and provide a sample.
Confident but wrong → verify facts independently; use sources and web search.

2 · RUN A SIMPLE EVAL
Gather 5–10 examples of a recurring task.
Create prompts with the context you normally have.
Compare outputs for key information, tone, and omissions.
Refine the prompt, examples, or human-review step; test again.

3 · KEEP THE 4Ds TOGETHER
DELEGATION — Decide how humans and AI share the work.
DESCRIPTION — Communicate the desired output and approach.
DISCERNMENT — Evaluate outputs and behavior.
DILIGENCE — Take responsibility for AI-assisted work.

COURSE EXAMPLE · DATA ANALYSIS
Use a dataset you have already analyzed. Compare Claude’s results with your originals.
Correct numbers can still miss the overall patterns.

REMEMBER
Treat the first draft as a starting point. A successful test does not remove the need for review.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

Connect the evaluation steps in order, with refinement looping to another comparison. The 4Ds are interconnected competencies, not four mandatory pipeline stages. Do not imply citations or confidence guarantee correctness.

### Source mapping — outside the image

- [Claude 101/01-meet-claude/03-getting-better-results.md](../../../Claude%20101/01-meet-claude/03-getting-better-results.md): Common challenges and how to fix them → diagnosis; The iteration mindset; What is AI Fluency?; A simple eval approach; Example: Using Claude for data analysis → remaining panels.

## 04/10 — Projects: give recurring work a home

- Output: `04-projects-persistent-context.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 176 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

Central cutaway project folder containing instructions and knowledge, connected to several conversation windows. A small setup strip and permission table flank it. Put the client-account example below; use no numeric capacity diagram.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 04/10 — PROJECTS: GIVE RECURRING WORK A HOME

1 · WHEN TO USE A PROJECT
Use a dedicated workspace for recurring reference materials, consistent requirements, or team collaboration.

2 · KNOWLEDGE AND INSTRUCTIONS
KNOWLEDGE — Documents Claude can reference across chats in the project.
INSTRUCTIONS — Context, process, tone, and requirements for every conversation in the project.
When knowledge grows, relevant passages can be retrieved instead of loading everything at once.

3 · SET IT UP
Name the project and choose visibility. Add instructions. Upload focused reference materials.
Keep documents current and name them descriptively.

4 · TEAM PERMISSIONS
CAN VIEW — Access knowledge and chat; cannot change the project.
CAN EDIT — Update instructions and knowledge; manage members.
OWNER — Control access and sharing.
Project collaboration is described for Team and Enterprise plans.

COURSE EXAMPLE · CLIENT ACCOUNT HUB
Keep brand guidelines, past deliverables, and communication history together.
Use project instructions to match the client’s tone and context.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

Do not claim every conversation is automatically shared knowledge. Do not turn the project description into an instruction Claude reads: the source distinguishes it as a human-facing description. Avoid importing Cowork memory claims into this page.

### Source mapping — outside the image

- [Claude 101/02-organizing-your-work-and-knowledge/05-introduction-to-projects.md](../../../Claude%20101/02-organizing-your-work-and-knowledge/05-introduction-to-projects.md): When to use Projects; Step 2: Add project instructions; Step 3: Build your knowledge base; How projects handle large knowledge bases; Permission levels; Example projects to inspire you; Best practices for projects → matching panels.

## 05/10 — Artifacts and downloadable files

- Output: `05-artifacts-and-downloadable-files.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 190 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

Two top-level branches: an editable artifact beside a conversation, and a downloadable file opening in another app. Under artifacts group Design, Slides, and Docs as three equal subtypes. Finish with an example and sharing/refresh strip.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 05/10 — ARTIFACTS AND DOWNLOADABLE FILES

1 · ARTIFACT
A standalone output you can open and refine inside Claude: a design, deck, document, dashboard, or interactive tool.

2 · FILE CREATION
A downloadable Word document, Excel spreadsheet, PowerPoint presentation, or PDF for use in other apps.

3 · DESIGN · SLIDES · DOCS
DESIGN — Visual layouts and interface prototypes.
SLIDES — Presentations you can edit and export.
DOCS — Living documents with collaborative editing.
These three experiences are paid-plan betas in the course snapshot; organization settings can affect access.

4 · KEEP WORKING
Edit directly, comment for Claude, or ask for another revision.
Direct editing and comments belong to the design, deck, and doc experiences.

COURSE EXAMPLE
Turn meeting notes into a five-slide deck for a team meeting.

SHARE AND REFRESH DELIBERATELY
Sharing controls depend on plan and organization settings.
Charts in a doc are snapshots, not live feeds: request a refresh when needed.
On paid plans, return to saved work in the Artifacts tab; on Free, artifacts stay with their conversation.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

Do not imply all artifacts require paid plans. Do not depict embedded charts as live connections or an automatically updated deck. Do not equate publishing an artifact with publishing the conversation.

### Source mapping — outside the image

- [Claude 101/02-organizing-your-work-and-knowledge/06-creating-with-artifacts.md](../../../Claude%20101/02-organizing-your-work-and-knowledge/06-creating-with-artifacts.md): What are artifacts?; Designs, decks, and living documents; Artifacts on every plan; Creating your first artifact; Working on an artifact; Sharing your work; Tips for getting the most from artifacts → matching panels.

## 06/10 — Skills: reusable procedures

- Output: `06-skills-reusable-procedures.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 183 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

Compare a knowledge folder with a reusable process playbook, then show them contributing different things to one task. Add built-in/custom columns, a creation flow, and a safety strip. Include a small workbook with a formula icon but no invented data.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 06/10 — SKILLS: REUSABLE PROCEDURES

1 · WHAT A SKILL DOES
A folder of instructions, scripts, and resources that Claude loads when a matching task needs it.
Encode the steps, methodology, and standards for repeatable work.

2 · TWO TYPES
ANTHROPIC SKILLS — Built-in support for Excel, Word, PowerPoint, and PDF creation.
CUSTOM SKILLS — Your organization’s workflows, formats, and specialist processes.

3 · PROJECTS AND SKILLS
PROJECT — Supplies the knowledge: what Claude should reference.
SKILL — Supplies the process: how Claude should do the work.
COURSE EXAMPLE — A customer-call-prep skill uses customer profiles in a project.

4 · CREATE ONE
Describe the recurring workflow. Answer Claude’s questions. Supply templates and good examples. Save the generated skill.

COURSE SETUP AND SAFETY
Skills require Code execution and file creation; organization settings can affect access.
Skills can contain executable code. Install from trusted sources and review unfamiliar contents.
A file uploaded in Chat is revised as a new version; your original is not edited in place.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

An illustrative playbook is not a guarantee of identical outputs. Do not claim a skill grants a connector or file permission. Do not import the Cowork skill-creator eval workflow into this Claude 101 page.

### Source mapping — outside the image

- [Claude 101/02-organizing-your-work-and-knowledge/07-working-with-skills.md](../../../Claude%20101/02-organizing-your-work-and-knowledge/07-working-with-skills.md): What are Skills?; Types of Skills; Enabling Skills; Creating custom skills; Skills vs. Projects; File execution; Security considerations → matching panels.

## 07/10 — Connectors: context with permission

- Output: `07-connectors-access-and-permissions.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 185 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

Two equal access lanes for cloud services and desktop extensions, with a labeled MCP bridge. Follow with five setup steps, a source-to-request example, and a permission boundary diagram. Permissions should be a gate, not a shield claiming complete safety.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 07/10 — CONNECTORS: CONTEXT WITH PERMISSION

1 · WHAT CONNECTORS ADD
Bring actual work data into a conversation; some connectors can also take actions.
MCP — Model Context Protocol: the common interface behind connectors.

2 · TWO CONNECTION TYPES
WEB CONNECTORS — Cloud services such as Google Drive, Slack, Notion, or Asana.
DESKTOP EXTENSIONS — Local tools and native applications through Claude Desktop.

3 · CONNECT A SERVICE
Find the connector → Connect → Authenticate → Review permissions → Test the connection.

COURSE EXAMPLES
COMMUNICATION — Find the email thread about the vendor contract.
DOCUMENTATION — Search for the brand voice guidelines.
PROJECT MANAGEMENT — Summarize the product launch status.

4 · ACCESS IS SCOPED
Claude can access only data your connected account can access.
Read and write capabilities depend on the connector and granted permissions.
You can revoke access. Install custom connectors only from trusted sources.

KEY DISTINCTION
A connection provides a source you can ask Claude to use; it is not a reason to search unprompted.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

Use the exported exercise description only for the stated principle. Do not reconstruct unrecorded exercise screens. The three examples are lesson examples, not invented answers to the exercise.

### Source mapping — outside the image

- [Claude 101/03-expanding-claudes-reach/08-connecting-your-tools.md](../../../Claude%20101/03-expanding-claudes-reach/08-connecting-your-tools.md): Key takeaways; Connect a source, ask for more — interactive exercise description; Setting up a web connector; Desktop extensions; Using connectors in your work; Security and permissions → matching panels.

## 08/10 — Enterprise Search: your organization’s knowledge

- Output: `08-enterprise-search.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 166 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

An Ask Your Org search hub receives document and team-chat inputs, with optional email. Show admin setup and user authentication as two actual stages. A sourced-answer panel and permission boundary complete the page.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 08/10 — ENTERPRISE SEARCH: YOUR ORGANIZATION’S KNOWLEDGE

1 · PURPOSE
A dedicated workspace for finding and synthesizing knowledge across your organization’s tools.
The course describes availability on Team and Enterprise plans, with organization setup required.

2 · ORGANIZATION SETUP
An Owner connects Documents and Chat sources; Email is recommended but optional.
Choose the organization search name and finish setup.

3 · USER SETUP
Open Ask Your Org. Authenticate your own accounts for the services you want to search.
Organization setup does not replace individual authentication.

4 · ASK ACROSS SOURCES
Policies and processes · past decisions · project blockers · onboarding context.
Claude combines relevant information into a response with source citations.

COURSE EXAMPLES
What are the current blockers on the Platform project?
What is our company’s remote work policy?

PERMISSION BOUNDARY
Results respect your access in the original connected tools.
Open the cited sources for the full context.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

Do not claim the search bypasses permissions or accesses every company document. Preserve that Documents and Chat are required in the described setup while Email is optional. Do not add privacy guarantees beyond the visible copy.

### Source mapping — outside the image

- [Claude 101/03-expanding-claudes-reach/09-enterprise-search.md](../../../Claude%20101/03-expanding-claudes-reach/09-enterprise-search.md): Plan availability; What is Enterprise Search?; What can you ask?; Setting up Enterprise Search: For admins (Owners), For users; That’s a lot of data … is this safe? → matching panels.

## 09/10 — Research: investigate beyond a quick lookup

- Output: `09-research-and-tool-choice.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 171 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

Four-way comparison table followed by the actual Research process and a short prompt checklist. Add an EV battery-market example with no fabricated findings. The Research lane can branch to web and connected sources and recombine at synthesis.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 09/10 — RESEARCH: INVESTIGATE BEYOND A QUICK LOOKUP

1 · CHOOSE THE APPROACH
WEB SEARCH — A quick fact from one or two sources.
THINKING — Deep reasoning when external information is not needed.
ENTERPRISE SEARCH — Questions about internal company knowledge.
RESEARCH — A systematic investigation across multiple sources and perspectives.

2 · HOW RESEARCH WORKS
Plan the investigation → run searches that build on findings → synthesize → provide citations.
Research can combine web information and connected work sources.
It takes minutes or more, rather than a single quick lookup.

3 · BRIEF IT WELL
State the goal, desired sections, and constraints such as budget, timeline, or geography.
Web search must be enabled for Research in the course’s setup.

COURSE EXAMPLE · EV BATTERY MARKET
Identify key players, technology trends, and supply-chain challenges that could affect investment decisions.

REVIEW
Use citations to inspect the underlying sources. Citations support verification; review still matters.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

Do not present Thinking as gathering external facts or demand private reasoning traces. Do not claim every cited statement has been verified. The EV example summarizes a source prompt and supplies no market conclusions.

### Source mapping — outside the image

- [Claude 101/03-expanding-claudes-reach/10-research-for-deep-dives.md](../../../Claude%20101/03-expanding-claudes-reach/10-research-for-deep-dives.md): When to use Research and four tool alternatives; How Research works; Using Research in practice; Tips for effective Research prompts → matching panels.
- [Claude 101/01-meet-claude/03-getting-better-results.md](../../../Claude%20101/01-meet-claude/03-getting-better-results.md): Common challenges and how to fix them → independent verification qualification.

## 10/10 — Apply the toolkit across roles and surfaces

- Output: `10-apply-across-roles-and-surfaces.png` in this collection directory (preserve the actual format returned by the image generator).
- Approximate visible copy: 173 words, including title, headings, and footer.
- Status: content specification prepared; image not generated; visual QA pending.
- Source mapping: English copy is an editorial condensation of the local source sections listed below; it is not a claim of verbatim course wording. Source examples remain examples.

### Layout and explanatory illustration

Use a six-card role gallery on the left, a clearly labeled surface map on the right, and a bottom recurring-work practice strip. Role examples are independent possibilities, not stages of a mandatory workflow. Distinguish Microsoft 365 as an app family.

### VISIBLE COPY — reproduce verbatim

```text
CLAUDE 101 | STUDY GUIDE 10/10 — APPLY THE TOOLKIT ACROSS ROLES AND SURFACES

1 · COURSE USE CASES
SALES — Research prospects and organize talking points before meetings.
MARKETING — Analyze campaign performance and adapt content.
FINANCE — Understand spreadsheets and draft financial models.
HR — Build new-hire onboarding guides.
LEGAL — Organize discovery timelines and patterns.
RESEARCH — Plan literature reviews and verify statistics.

2 · MEET THE WORK WHERE IT LIVES
CLAUDE.AI — Conversations, analysis, and outputs.
CLAUDE CODE — Software in a codebase.
CLAUDE TAG — Collaboration in Slack.
CLAUDE DESIGN — Interface prototypes.
MICROSOFT 365 — Work inside Excel, PowerPoint, Word, and Outlook.
CLAUDE IN CHROME — Read and act in browser workflows.

3 · START WITH ONE REAL TASK
Pick recurring work such as an email draft, meeting-note summary, or spreadsheet analysis.
Bring context, choose the surface, review the result, and iterate.

REMEMBER
Claude is a collaborator. Your expertise and judgment make the work useful.

Course snapshot: 15 Nov 2026. Study summary; not a current product specification.
```

### Page-specific constraints

Examples indicate tasks described by the course, not measured outcomes or professional advice. No invented assessment questions, certification promise, or model/plan comparison.

### Source mapping — outside the image

- [Claude 101/04-putting-it-all-together/11-claude-in-action-use-cases-by-role.md](../../../Claude%20101/04-putting-it-all-together/11-claude-in-action-use-cases-by-role.md): Sales; Marketing; Finance; HR; Legal; Research → role gallery.
- [Claude 101/04-putting-it-all-together/12-other-ways-to-work-with-claude.md](../../../Claude%20101/04-putting-it-all-together/12-other-ways-to-work-with-claude.md): Named tool sections and Summary → surface map.
- [Claude 101/05-conclusion-certificate/13-whats-next.md](../../../Claude%20101/05-conclusion-certificate/13-whats-next.md): A word of encouragement → practice and reminder.
