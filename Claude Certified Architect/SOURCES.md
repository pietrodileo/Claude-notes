# Sources, transcripts, and integration status

[← Architect guide](README.md) · [Decision matrix](DECISIONS.md)

## Processed material

| Layer | Evidence available | Guide and coverage |
| --- | --- | --- |
| Foundations technical courses | Original lessons, summaries, images, code, extraction metadata, and 241 archived caption files for 244 listed videos | [Eight thematic chapters](Foundations/Study%20guide/README.md), [285-entry curriculum map](Foundations/Study%20guide/COVERAGE.csv), and [source limitations](Foundations/Study%20guide/SOURCES.md) |
| Foundations shared courses | Archived AI Fluency and Claude 101 material with their original attribution and separate extraction limits | [Foundations course index](Foundations/README.md) |
| Professional transcripts | V1 full-course transcript plus T2 user-supplied 18-lesson transcript and five practice sessions; T2 ends before the announced 50-question mock | [16 concepts](Professional/01-guide.md), [coverage, metadata limits, corrections, and gaps](Professional/05-sources-and-gaps.md) |
| Official Professional Skilljar course | Five modules and 733 minutes; all module lesson content reviewed and summarized in original notes. Checkpoint exercises and the quiz were skipped. | [Course index](Professional/06-skilljar-course-index.md) · [lesson notes](Professional/07-official-course-notes.md) |
| Official Claude Architect learning path | Lesson notes for five fully reviewed role courses; AI Capabilities reviewed through Next Steps; AI Fluency for Builders' nine instructional lessons reviewed; Claude Code 101's first seven of twelve instructional lessons reviewed before the Edge browser connection disappeared. Two similarly named path courses have existing archives whose equivalence is unverified. | [Course map and coverage status](LEARNING-PATH-CATALOG.md) · [lesson notes](LEARNING-PATH-COURSE-NOTES.md); quizzes and interactive scenarios were left unanswered |
| Separate playlist | Link only; list and transcripts not verified | Pending; excluded from processed coverage |

Foundations source material and transcripts are linked from the [technical course index](Foundations/Corso%20preparatorio/README.md) and individual lessons. Original SRT files remain under the technical courses’ shared `_assets/caption/` directory. Integrated speech in a lesson is caption-derived text, not proof that the audio, slides, or demonstrations have been reviewed.

## Professional transcripts

### V1 — full course by Vivek Amilkanthawar

[Read the original supplied text](Professional/transcripts/V1-full-course.txt).

- Video: [YjjeATv2Edc](https://www.youtube.com/watch?v=YjjeATv2Edc).
- Original attachment filename: `CCAR-P Full Course All 16 Episodes in One Video _Free_.txt`.
- SHA-256: `e5278edcb4dafd4ea3dd69282dfdfa93cbda1d3b6ba1bae0ee4e735d8227d64e`.
- Coverage: apparently complete spoken course, opening through conclusion; not checked against audio. First timestamp 00:01, last 168:33.
- Origin: ASR suspected from errors, not independently established. The archived bytes are unchanged, including malformed timestamps and recognition errors.
- Publication date remains secondary-source evidence; only the author’s primary repository confirms the video attribution.

### T2 — user-supplied video transcript

[Read the archived supplied text](Professional/transcripts/T2-supplied-transcript.txt) · [YouTube source](https://www.youtube.com/watch?v=VIE3_TeG5dY&t=2097s).

- Original filename: `transcript_1796115297554.txt`; 18,821 words; SHA-256: `e0157889bf0b6899af959dc97d231938b3efe1433c33d82aba119ae25e21c440`.
- Coverage: 18 teaching segments and five practice sessions appear in the text; the 50-question mock announced at the end is absent. Audio was not checked.
- Title, author, publication date, ASR origin, and timestamp alignment remain unverified. See the [detailed source register](Professional/05-sources-and-gaps.md).

## Known gaps

The Foundations archive documents three unavailable technical transcripts: Google Cloud *Exercise on prompting*; Bedrock *Handling tool use responses*; Bedrock *Introducing Retrieval Augmented Generation*. Textual summaries do not reconstruct the missing speech. See [EXTRACTION.md](Foundations/Corso%20preparatorio/EXTRACTION.md) and the [Claude 101 video index](Foundations/Claude%20101/video/README.md) for inherited limitations.

The separate [playlist PLPsBalbS2-zs](https://www.youtube.com/playlist?list=PLPsBalbS2-zs) remains **unprocessed**. It is not treated as the playlist belonging to the processed full-course video. Later work must verify its video list, title, author, publication date, caption origin, completeness, and timestamps before adding concepts.

Other technical gaps remain in the [Professional register](Professional/05-sources-and-gaps.md#remaining-gaps): implementation of integration authentication, complete retrieval evaluation, tool recovery, statistical evaluation, deployment-specific compliance, and tested Claude Code policies. Consolidation does not fill these gaps.

## Exam reference and technical currency

For the exam on 6 December 2026, the verified Professional blueprint is [Exam Guide v1.1 effective November 2026](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946331/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf). Its domain mapping and weights are in the [revision priorities](Professional/03-revision-priorities.md). The revision effective 7 December is excluded.

Foundations curriculum coverage does not establish Professional blueprint completeness. Version-sensitive official Anthropic references and qualifications are retained in the [Professional source register](Professional/05-sources-and-gaps.md); the Foundations source register explicitly limits its current-documentation verification. Do not treat historical model limits, provider features, or illustrative configurations as universal rules.

## Integration provenance

Consolidated on **1 December 2026** from:

- Main commit `292bea45cf0613748e544a9f421d0b832904570f`, containing the source archive and English Professional guide.
- Branch `study/architect-foundations-guide`, commit `8a71ae4f15ca4214ddb9d87128a93b7063081872`, containing the Foundations guide and its source/coverage records.

The branch’s eight chapters, 16 scenarios, and coverage register are included. Shared matrix rows are consolidated in [DECISIONS.md](DECISIONS.md); the original matrix paths point to that canonical table. Chapter links connect prerequisites to architectural extensions without copying the explanations into a second guide.

| Previous location | Canonical location |
| --- | --- |
| `Claude Certified Architect - Foundations/` | `Claude Certified Architect/Foundations/` |
| `Claude Certified Architect - Professional/` | `Claude Certified Architect/Professional/` |

The previous top-level folders retain only forwarding indexes. Historical source revision IDs, source hashes, and dates remain historical evidence. Original course content and captions retain their authors’ rights and attribution; this reorganisation does not assign a new licence.
