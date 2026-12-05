# Build the Professional PDFs

The editable sources are [Italian](Architect-Professional-Study-Handbook-IT.md) and [English](Architect-Professional-Study-Handbook-EN.md). Both supplement Foundations and map to the Professional blueprint effective November 2026.

Use Python 3.10+ with `reportlab` and `Pillow` installed:

```sh
python build_professional_handbook.py --language IT
python build_professional_handbook.py --language EN
```

Run from this directory, or pass the script's full path. Outputs are written to `../output/pdf/Architect-Professional-Study-Handbook-IT.pdf` and `../output/pdf/Architect-Professional-Study-Handbook-EN.pdf`.

The builder preserves the Foundations renderer's A4 page geometry, colours, typography sizes, tables, code styling, chapter bookmarks and linked contents. It generates a cover, a separate introduction and a table of contents. Relative study-source links become repository URLs so they remain usable in a standalone PDF. The Markdown comment `<!-- pagebreak -->` starts a new page and is used between final recap cards. Fenced code blocks are parsed before Markdown headings so example headings remain code.

The current Foundations PDFs embed Arial and Courier New. On macOS, the Professional builder reads these fonts from `/System/Library/Fonts/Supplemental`. On another system, set `HANDBOOK_FONT_DIR` to a directory containing one complete set:

- `Arial.ttf`, `Arial Bold.ttf`, `Arial Italic.ttf`, `Arial Bold Italic.ttf`, `Courier New.ttf`;
- or `calibri.ttf`, `calibrib.ttf`, `calibrii.ttf`, `calibriz.ttf`, `consola.ttf`.

No font files are bundled. On Windows, `C:/Windows/Fonts` may supply the second set. Font changes affect line wrapping and require another layout review.

Five original diagrams have Italian and English variants under `assets/professional/`. Regenerate them on macOS with `python assets/professional/create_diagrams.py`; that script uses Pillow and the system Arial fonts. The other ten figures reference the existing English Professional study cards under `../study-diagrams/full-course/images/`.

After regeneration, check text and image counts, bookmarks and links, then render the PDF pages for visual inspection of covers, tables, code, figures and page transitions. The stylesheet is a parallel HTML presentation profile; the ReportLab builder applies its own matching style definitions.
