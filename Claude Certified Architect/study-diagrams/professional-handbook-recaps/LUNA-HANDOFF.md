# Professional handbook recap image production record

The original 36 English prompts produced a shared set of 36 PNG cards. The same files are used in both Italian and English handbooks.

## Assets and placement

- prompts/ contains the exact visible copy, source mapping, composition instructions and correction notes for regenerated cards.
- images/ contains all 36 accepted original PNGs at 1536 × 1024 pixels (3:2).
- Each image appears after its relevant chapter and once in the final recap collection of both handbooks.
- INDEX.md lists the prompt, image, chapter, position and source coverage for every card.
- COVERAGE.md maps study sections to their recap cards.
- manifest.json records per-image generation and visual-review results.

Six cards were regenerated after review: chapter 2 cards 2, 6 and 7; chapter 3 cards 2 and 5; chapter 4 card 8. The corrected flow, transition, gate, metric and numbering issues are recorded in the corresponding prompt files and manifest.

## PDF build and checks

Both PDFs were rebuilt with the instructions in ../../handbooks/BUILD-Professional.md:

- Italian Professional handbook: ../../output/pdf/Architect-Professional-Study-Handbook-IT.pdf — 189 pages; final recap collection pages 154–189.
- English Professional handbook: ../../output/pdf/Architect-Professional-Study-Handbook-EN.pdf — 183 pages; final recap collection pages 148–183.

Each final collection contains all 36 cards in order, exactly one image per page. Both PDFs have eight chapter bookmarks and eight linked contents destinations, with no blank pages. The embedded card-image data matches across editions. Rendered samples include the covers, contents, chapter transitions, code and figure material, inline recap groups and selected final cards in both languages; the 36 PNG originals were each reviewed.

The Professional exam-guide revision effective 7 December 2026 was not audited as part of this visual-production task.
