"""Build the Professional handbooks with the Foundations page design.

Usage: python build_professional_handbook.py --language IT
Dependencies: reportlab, Pillow. Use HANDBOOK_FONT_DIR for Calibri/Consolas
or the matching Arial/Courier New files. On macOS, the latter match the
fonts actually embedded in the current Foundations PDFs. No fonts bundled.
"""

from __future__ import annotations

import argparse
import html
import os
import re
from pathlib import Path
from urllib.parse import quote, urlsplit

from PIL import Image as PILImage
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, Image, KeepTogether, PageBreak, PageTemplate,
    Paragraph, Preformatted, Spacer, Table, TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

rl_config.useA85 = False

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description="Build the Architect Professional handbook.")
parser.add_argument("--language", choices=["IT", "EN"], default="IT")
LANGUAGE = parser.parse_args().language
SOURCE = HERE / f"Architect-Professional-Study-Handbook-{LANGUAGE}.md"
OUTPUT = HERE.parent / "output/pdf" / f"Architect-Professional-Study-Handbook-{LANGUAGE}.pdf"
FONT_DIR = Path(os.environ.get("HANDBOOK_FONT_DIR", "/System/Library/Fonts/Supplemental"))
font_sets = [
    ("calibri.ttf", "calibrib.ttf", "calibrii.ttf", "calibriz.ttf", "consola.ttf"),
    ("Arial.ttf", "Arial Bold.ttf", "Arial Italic.ttf", "Arial Bold Italic.ttf", "Courier New.ttf"),
]
font_files = next((files for files in font_sets if all((FONT_DIR / f).is_file() for f in files)), None)
if font_files is None:
    raise SystemExit("Set HANDBOOK_FONT_DIR to a directory with Calibri/Consolas or Arial/Courier New.")
for name, filename in zip(("Body", "BodyBold", "BodyItalic", "BodyBoldItalic", "Mono"), font_files):
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="BodyBold",
                              italic="BodyItalic", boldItalic="BodyBoldItalic")

INK = colors.HexColor("#243C35")
ACCENT = colors.HexColor("#A7472F")
MUTED = colors.HexColor("#586D64")
RULE = colors.HexColor("#D8E0DA")
PALE = colors.HexColor("#F1F5F1")
PAGE_W, PAGE_H = A4
MARGIN = 52
WIDTH = PAGE_W - 2 * MARGIN

styles = getSampleStyleSheet()
styles.add(ParagraphStyle("TextIT", fontName="Body", fontSize=11.2,
                         leading=14.5, textColor=INK, spaceAfter=7.8,
                         allowWidows=0, allowOrphans=0))
styles.add(ParagraphStyle("ChapterIT", parent=styles["TextIT"], fontName="BodyBold",
                         fontSize=24, leading=28, spaceAfter=20, keepWithNext=True))
styles.add(ParagraphStyle("SectionIT", parent=styles["TextIT"], fontName="BodyBold",
                         fontSize=15, leading=18, textColor=ACCENT,
                         spaceBefore=13, spaceAfter=7, keepWithNext=True))
styles.add(ParagraphStyle("CellIT", parent=styles["TextIT"], fontSize=9.6,
                         leading=12.4, spaceAfter=0))
styles.add(ParagraphStyle("HeadCellIT", parent=styles["CellIT"], fontName="BodyBold"))
styles.add(ParagraphStyle("SourcesIT", parent=styles["TextIT"], fontSize=9,
                         leading=12, textColor=MUTED))
styles.add(ParagraphStyle("CaptionIT", parent=styles["SourcesIT"],
                         fontSize=9.5, leading=12, spaceBefore=5, spaceAfter=12))
styles.add(ParagraphStyle("CodeIT", fontName="Mono", fontSize=8.1,
                         leading=11, textColor=INK, backColor=PALE,
                         borderPadding=9, spaceBefore=5, spaceAfter=14))
styles.add(ParagraphStyle("ListIT", parent=styles["TextIT"], leftIndent=17,
                         firstLineIndent=-14, spaceAfter=7))
styles.add(ParagraphStyle("TocIT", fontName="Body", fontSize=12, leading=16,
                         textColor=INK, spaceBefore=8, leftIndent=0,
                         rightIndent=26, firstLineIndent=0))


def link_target(target: str) -> str:
    if urlsplit(target).scheme or target.startswith("#"):
        return target
    rel, _, fragment = target.partition("#")
    path = (HERE / rel).resolve().relative_to(HERE.parent.parent)
    url = "https://github.com/pietrodileo/Claude-notes/blob/main/" + quote(path.as_posix(), safe="/")
    return url + ("#" + fragment if fragment else "")


def inline(text: str) -> str:
    """Convert the small inline Markdown subset used by this handbook."""
    held: list[str] = []

    def hold(value: str) -> str:
        held.append(value)
        return f"ZZTOKEN{len(held) - 1}ZZ"

    text = re.sub(r"`([^`]+)`", lambda m: hold(
        '<font name="Mono" size="9">' + html.escape(m[1]) + "</font>"), text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: hold(
        '<a href="' + html.escape(link_target(m[2]), quote=True) + '" color="#A7472F">'
        + html.escape(m[1]) + "</a>"), text)
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    for i, value in enumerate(held):
        text = text.replace(f"ZZTOKEN{i}ZZ", value)
    return text


def para(text: str, style: str = "TextIT") -> Paragraph:
    return Paragraph(inline(text).replace("&lt;br&gt;", "<br/>") if style in {"CellIT", "HeadCellIT"} else inline(text), styles[style])


class Handbook(BaseDocTemplate):
    def __init__(self) -> None:
        super().__init__(str(OUTPUT), pagesize=A4,
                         leftMargin=MARGIN, rightMargin=MARGIN,
                         topMargin=55, bottomMargin=48,
                         title=f"Claude Certified Architect - Professional ({LANGUAGE})",
                         author="Claude-notes", pageCompression=1)
        frame = Frame(MARGIN, 48, WIDTH, PAGE_H - 103,
                      leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates(PageTemplate(id="handbook", frames=[frame],
                                          onPage=self.decorate))

    def decorate(self, canvas, doc) -> None:
        if doc.page == 1:
            return
        canvas.saveState()
        canvas.setStrokeColor(RULE)
        canvas.line(MARGIN, PAGE_H - 34, PAGE_W - MARGIN, PAGE_H - 34)
        canvas.setFont("Body", 8.5)
        canvas.setFillColor(MUTED)
        canvas.drawString(MARGIN, PAGE_H - 26, "CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL")
        canvas.drawRightString(PAGE_W - MARGIN, 27, str(doc.page))
        canvas.restoreState()

    def afterFlowable(self, flowable) -> None:
        if isinstance(flowable, Paragraph) and hasattr(flowable, "chapter_key"):
            title = flowable.getPlainText()
            key = flowable.chapter_key
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(title, key, level=0)
            self.notify("TOCEntry", (0, title, self.page, key))


def make_table(lines: list[str]) -> Table:
    rows = [[c.strip().replace(r"\|", "|") for c in re.split(r"(?<!\\)\|", line.strip()[1:-1])]
            for line in lines]
    rows.pop(1)
    n = len(rows[0])
    if n == 2:
        proportions = [0.29, 0.71]
    elif n == 3:
        proportions = [0.23, 0.38, 0.39]
        if rows[0][0] == "Area":
            proportions = [0.17, 0.33, 0.50]
        elif rows[0][0] == "Modulo":
            proportions = [0.10, 0.34, 0.56]
    elif n == 4:
        proportions = [0.19, 0.27, 0.27, 0.27]
        if rows[0][0] == "Primitiva":
            proportions = [0.15, 0.23, 0.31, 0.31]
    else:
        proportions = [1 / n] * n
    data = [[para(cell, "HeadCellIT" if i == 0 else "CellIT") for cell in row]
            for i, row in enumerate(rows)]
    table = Table(data, colWidths=[WIDTH * p for p in proportions],
                  repeatRows=1, hAlign="LEFT", spaceBefore=5, spaceAfter=12)
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E3ECE6")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE]),
        ("LINEBELOW", (0, 0), (-1, 0), 0.7, MUTED),
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return table


def build() -> None:
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    story = []
    i = 0
    section = ""
    chapter_count = 0
    while i < len(lines):
        line = lines[i].strip()
        if line == "<!-- pagebreak -->":
            story.append(PageBreak())
            i += 1
            continue
        if line.startswith("<!--"):
            if line == "<!-- contents -->":
                pass
            else:
                while "-->" not in lines[i]:
                    i += 1
                i += 1
                continue
        if line in {"STUDY HANDBOOK | PROFESSIONAL", "MANUALE DI STUDIO | PROFESSIONAL"}:
            i += 1
            continue
        if line.startswith(("**Come usare il manuale.", "**How to use this handbook.")):
            story.extend([PageBreak(), para("Prima di iniziare" if LANGUAGE == "IT" else "Before you start", "ChapterIT")])
        if not line:
            i += 1
            continue
        if line == "<!-- contents -->":
            end = lines.index("<!-- /contents -->", i + 1)
            title = next(row[3:] for row in lines[i + 1:end] if row.startswith("## "))
            story.extend([PageBreak(), para(title, "ChapterIT")])
            toc = TableOfContents()
            toc.levelStyles = [styles["TocIT"]]
            toc.dotsMinLevel = 0
            story.append(toc)
            i = end + 1
        elif line.startswith("```"):
            code = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            story.append(Preformatted("\n".join(code), styles["CodeIT"], maxLineLength=int(WIDTH / pdfmetrics.stringWidth("M", "Mono", 8.1))))
            i += 1
        elif line.startswith("# "):
            title = line[2:]
            if chapter_count == 0:
                story.extend([
                    Spacer(1, 66),
                    Paragraph("MANUALE DI STUDIO | PROFESSIONAL" if LANGUAGE == "IT"
                              else "STUDY HANDBOOK | PROFESSIONAL",
                              styles["SectionIT"]),
                    Spacer(1, 15),
                    Paragraph("Claude Certified<br/>Architect",
                              ParagraphStyle("CoverIT", fontName="BodyBold", fontSize=43,
                                             leading=48, textColor=INK, spaceAfter=17)),
                ])
            else:
                story.append(PageBreak())
                heading = para(title, "ChapterIT")
                heading.chapter_key = f"chapter-{chapter_count}"
                story.append(heading)
            chapter_count += 1
            section = ""
            i += 1
        elif re.match(r"^#{2,6} ", line):
            section = line.lstrip("# ")
            story.append(para(section, "SectionIT"))
            i += 1
        elif line.startswith("!["):
            match = re.fullmatch(r"!\[([^]]*)\]\(([^)]+)\)", line)
            caption, relpath = match.groups()
            imgpath = (HERE / relpath).resolve()
            with PILImage.open(imgpath) as img:
                w, h = img.size
            scale = min(WIDTH / w, (PAGE_H - 160) / h)
            figure = Image(str(imgpath), width=w * scale, height=h * scale)
            story.append(KeepTogether([figure, para(caption, "CaptionIT")]) if caption else figure)
            i += 1
        elif line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            story.append(make_table(table_lines))
        elif re.match(r"^(\d+\. |\- )", line):
            if line.startswith("- "):
                line = "• " + line[2:]
            story.append(para(line, "ListIT"))
            i += 1
        else:
            parts = [line]
            i += 1
            while i < len(lines) and lines[i].strip():
                parts.append(lines[i].strip())
                i += 1
            story.append(para(" ".join(parts), "SourcesIT" if section == "Fonti" else "TextIT"))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    Handbook().multiBuild(story)
    print(OUTPUT)
    print("Fonts:", ", ".join(font_files))


if __name__ == "__main__":
    build()
