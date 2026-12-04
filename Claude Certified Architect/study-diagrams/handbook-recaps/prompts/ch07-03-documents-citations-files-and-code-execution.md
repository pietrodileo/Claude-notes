# 30/40 · Chapter 07 · DOCUMENTS, CITATIONS, FILES AND CODE EXECUTION

Target image filename: images/ch07-03-documents-citations-files-and-code-execution.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four panels with image/PDF, citation tags, file handle and execution sandbox. Lower CSV-to-artifact flow. Use separate provenance and correctness checkmarks.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 07 RECAP | 03/04
DOCUMENTS, CITATIONS, FILES AND CODE EXECUTION

1 · MULTIMODAL INPUT
Images and PDFs can contribute visual and textual evidence. Input limits, supported formats and handling differ by model and provider. Preserve useful source context.
2 · CITATIONS
Citations link claims to source material. Provenance helps verification but does not itself prove a claim is correct, complete or current. Inspect the cited evidence.
3 · FILES API
Upload supported content and reuse a file ID instead of retransmitting file bytes. File storage is distinct from conversational memory, retrieval and Prompt Caching. Context processing still has costs.
4 · CODE EXECUTION
Use actual execution for calculations and data transformation. Inspect outputs, errors and generated artifacts. A model-written result is not proof that code ran.
HANDBOOK EXAMPLE
IRIS message-duration CSV → Execute analysis → Inspect computed results → Return a report or chart artifact.
DIAGRAM LABELS
Input file | Execution | Results | Artifact | Verification
REMEMBER
Keep source provenance, data permissions and deterministic validation throughout the pipeline. Provider-specific tool availability must be checked before implementation.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 5821–5983.
Place this image in the Chapter 7 recap group, in position 3/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
## 4 · Multimodal Input: images and PDFs

Claude accepts multimodal blocks. Choose the format based on the evidence required: text extraction may suffice for a textual question; for a diagram, a complex table layout or a chart, an image or PDF can preserve essential information.

```
{"role":"user","content":[
  {"type":"image","source":{
    "type":"base64","media_type":"image/png","data":"..."}},
  {"type":"text","text":"Describe this architecture."}
]}
```

```
{"role":"user","content":[
  {"type":"document","source":{
    "type":"base64","media_type":"application/pdf","data":"..."}},
  {"type":"text","text":"Analyze the diagram on page 3."}
]}
```

![](assets/en/chapter-07/figure-18.png)

| Input | Candidate approach |
| --- | --- |
| Text-only contract | Text extraction |
| Architecture diagram | Image or PDF |
| Report with charts | Multimodal PDF |
| Complex table | PDF or structured extraction |
| CSV with thousands of rows | Code Execution / deterministic processing |

The course also demonstrates URL sources. Support, page limits, quality, cost and media types depend on model/provider. Conversion must not remove the information the task actually needs. [S5]

CHAPTER 7 / FOUNDATIONS

## 5 · Citations: provenance and correctness

Citations return structured references to document sources rather than page numbers freely generated by the model. They enable the frontend to link each claim to the relevant document portion.

```
{"type":"document","source":{
  "type":"base64","media_type":"application/pdf","data":"..."},
 "title":"Company policy",
 "citations":{"enabled":true}}
```

Assume page 4 allows standard returns within 30 days and page 7 refurbished returns within 14 days. The answer about refurbished items can include a structured reference (partial example; end_page_number is exclusive).

```
{"type":"text","text":"The return period is 14 days.",
 "citations":[{"type":"page_location","document_index":0,
  "start_page_number":7,"end_page_number":8,
  "cited_text":"Refurbished products..."}]}
```

![](assets/en/chapter-07/figure-19.png)

Now add on page 12: “During the Christmas period, the deadline is extended to 30 days.” An answer correctly citing page 7 but ignoring page 12 may be wrong. Check that the citation supports the conclusion and that relevant exceptions have not been omitted.

Key principle. Citations provide traceability, not a guarantee of truth. Native PDF citations rely on extractable text; a scan without text may be visually analyzable without being citable by this mechanism. [S6]

CHAPTER 7 / FOUNDATIONS

## 6 · Files API: reuse files

Imagine a 20 MB PDF used in three requests. If you include it as payload each time, you transfer at least 60 MB of original data before Base64 overhead. With Files API, upload it once, obtain a file_id and reference it in later calls.

![](assets/en/chapter-07/figure-20.png)

```
# Illustrative upload, use the SDK method for your API version
uploaded = client.beta.files.upload(
    file=("documentazione.pdf", pdf_stream, "application/pdf")
)
# Illustrative upload response
{"id":"file_123","filename":"documentazione.pdf",
 "mime_type":"application/pdf"}
```

```
{"role":"user","content":[
  {"type":"document","source":{"type":"file","file_id":"file_123"}},
  {"type":"text","text":"Summarize chapter 3."}
]}
```

The new request for chapter 7 still uses file_123, changing only the text block. It resembles a REST attachment upload service. The ID is not conversation memory, does not automatically grant authorization and is not a cache_id. Manage ownership, access and file lifecycle.

|  | Files API | Prompt Caching |
| --- | --- | --- |
| Reuses | Uploaded file | Prefix processing |
| Reduces transfer | Yes | Not necessarily |
| Reduces prefill | Not automatically | Yes, on hit |
| Enlarges Context Window | No | No |

Check supported media types and API requirements: not every file type can be used directly in a document block. [S7]

CHAPTER 7 / FOUNDATIONS

## 7 · Code Execution: execute, do not simulate

Code Execution is a Server Tool: Claude generates code, the provider executes it in a controlled environment and returns results, errors and artifacts. You do not need to implement a Python interpreter in your backend. Unlike a client tool, the sandbox is provider-managed.

![](assets/en/chapter-07/figure-21.png)

### CSV example: IRIS message durations

```
message_id,duration_ms,status
101,120,OK
102,350,OK
103,1200,ERROR
104,180,OK
105,250,OK
```

The user asks for mean, median, error rate and a chart. Rather than simulate a calculation in words, Claude can produce executable code like this (the environment must contain the file and library):

```
import pandas as pd
```

```
df = pd.read_csv("messages.csv")
mean = df["duration_ms"].mean()
median = df["duration_ms"].median()
error_rate = df["status"].eq("ERROR").mean() * 100
print(mean, median, error_rate)
```

```
# Optional chart
ax = df.plot.bar(x="message_id", y="duration_ms", legend=False)
ax.set_ylabel("Duration (ms)")
ax.figure.savefig("durations.png", bbox_inches="tight")
```

Key principle. Executed calculations are verifiable; the methodology may still be wrong (e.g. rows to exclude or inconsistent units). Define what to calculate and inspect code, input and output.

CHAPTER 7 / FOUNDATIONS

## 7.1 · Data, results and artifacts

| Mean | Median | Error rate |
| --- | --- | --- |
| 420 ms | 250 ms | 20% |

![](assets/en/chapter-07/figure-22.png)

Interpretation: one very slow message raises the mean. This association does not establish causality: logs and additional evidence are needed to determine why the error occurred.

![](assets/en/chapter-07/figure-23.png)

```
# Example content block for a supported code execution tool
{"type":"container_upload","file_id":"file_csv_123"}
```

The server tool result may include text output, errors and IDs of generated files. The latter can be downloaded with Files API on compatible deployments. The course describes a container without networking; the checked documentation still describes an isolated environment without Internet for the tool in question. Verify version, libraries, networking, container lifetime and provider support. [S8]

Key principle. For repetitive operations with a known formula and dataset, a deterministic SQL query or Python function in your runtime may be simpler. Code Execution is particularly useful for ad hoc analysis and artifact generation.

CHAPTER 7 / FOUNDATIONS

</source-material>
