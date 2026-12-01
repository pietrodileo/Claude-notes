# Claude Certified Architect — illustrated study-card style guide

This specification adapts the visual language of the Associate Foundations illustrated study cards for the unified Architect Foundations + Professional course. It records a visual target; it does not claim that the design is Anthropic branding.

## Reference

Use the first Associate Foundations card as a style-only reference:

`Claude Certified Associate - Foundations/study-diagrams/Associate-Foundations-Preparatory-Course/full-course/01-m01-choose-entry-points.png`

The reference was visually inspected at 1536 × 1024. It has a landscape 3:2 canvas, warm ivory paper, a broad terracotta course bar, a pale-peach topic ribbon, rounded teaching panels with fine charcoal outlines, colored numbered badges, compact dark text, simple outlined illustrations with restrained color fills, and a bottom example/remember area. The font family cannot be identified confidently from the image: match its bold uppercase sans-serif headings and friendly, highly legible sans-serif body without naming or implying an exact font.

## Reusable visual prompt

Generate one complete raster study card in landscape 3:2, preferably 1536 × 1024. Treat it as an illustrated textbook page for experienced software and AI engineers, not a presentation slide. Match the reference’s palette, title hierarchy, typography, rounded panels, outlined technical drawings, spacing, and information density. Use the supplied Architect card copy exactly. Keep the reference image attached as style-only input; do not copy any of its teaching content, examples, labels, or page numbering.

### Palette

| Role | Color |
| --- | --- |
| Warm ivory background | `#FAF7F2` |
| Charcoal text and panel outlines | `#292723` |
| Terracotta course bar / primary accent | `#C96F50` |
| Pale-peach title ribbon / panel fill | `#F1DDD2` |
| Muted sage secondary panels | `#77836A` |
| Dusty-blue secondary panels | `#68818D` |
| Warm-ochre cautions / decision markers | `#B58A3C` |

Use dark text on light fills. Pair color with a word, shape, or position so meaning never depends on color alone. Avoid neon, glossy effects, gradients, heavy shadows, dense textures, and decorative filler.

### Type and page structure

- Top bar: `CLAUDE CERTIFIED ARCHITECT | FOUNDATIONS` or `CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL Dn`, plus the whole-deck position `NN/29`.
- Main title: short, bold, uppercase text on a pale-peach ribbon.
- Use a bold, clean sans-serif for headings and a readable sans-serif for body copy. Maintain clear size contrast; keep body text comfortably readable at normal display size.
- Use about 3–5 substantial teaching areas, usually rounded rectangles with thin charcoal outlines and small numbered badges. Number panels for reading order only; do not imply a process unless the copy specifies one.
- Reserve roughly one quarter to one third of the body area for diagrams or explanatory drawings. Prefer meaningful line-art—API blocks, data stores, gates, traces, queues, people, and documents—over generic icon rows.
- Add a compact `COURSE EXAMPLE`, `KEY DISTINCTION`, or `REMEMBER` panel only when the exact copy calls for it. Keep the footer short and legible.

### Density, relationships, and text fidelity

Target approximately 150–205 visible words per card, including the title and footer. One card teaches one coherent decision or mechanism. If its approved copy does not fit, report that it needs a split; do not shrink type, delete a qualification, paraphrase on the image, or add unsupported text. Tables compare alternatives; arrows show only relationships stated in the copy; loops mean feedback only when explicitly described. Keep alternatives side by side rather than drawing them as steps.

Render the `VISIBLE COPY` in the matching card prompt verbatim, once, in English. Preserve capitalization, technical identifiers, punctuation, numbers, uncertainty, and conditions. Do not invent text inside a drawing, product UI, metrics, examples, sources, acronyms, or extra framework members. Do not render production notes, Markdown links, source maps, or prompt instructions. No logo or watermark.

### Provenance and version labels

- Foundations cards summarize prerequisite material; their footer must not imply that Foundations course coverage is the Professional exam blueprint.
- Professional cards use the official domain shorthand `D1`–`D7` only where mapped in the index. Do not present domain weights as per-topic question probabilities.
- Keep course claims distinct from labeled `DESIGN NOTE` or `CLARIFICATION` where the study guide adds a qualification. Never turn a dated course setting into a current universal limit.
- Use the exact dated footer specified by the card. The source guide is the study reference; cards are original study aids, not official Anthropic materials or real exam questions.

### Quality check after generation

Inspect the actual image at full size. Compare every visible word, label, icon, arrow, grouping, and number to the card prompt and source map. Check that the selected diagram matches the relationship, the qualification remains readable, nothing is clipped or overlapping, and the page remains legible at normal size. Regenerate or edit through the image-generation tool; never repair image text with programmatic overlays. Mark unresolved defects rather than calling a defective card verified.

