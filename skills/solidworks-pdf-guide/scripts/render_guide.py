#!/usr/bin/env python3
"""Lay out an illustrated SolidWorks tutorial from a JSON manifest and local images."""

import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont as OpenTypeFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph


WIDTH, HEIGHT = A4
MARGIN = 40
CONTENT = WIDTH - 2 * MARGIN
BLUE = HexColor("#195E95")
INK = HexColor("#1B3041")
MUTED = HexColor("#4B6170")
LINE = HexColor("#D1DEE8")
PANEL = HexColor("#F2F7FA")
CHECK = HexColor("#E9F5F3")
WHITE = HexColor("#FFFFFF")
FONT = "GuideCJK"
CHECK_TITLE = "完成后检查"
DEFAULT_FOOTER = "SOLIDWORKS 操作指南"


def select_font(path, index):
    """Use the provided face or resolve an installed Simplified Chinese font."""
    if path:
        return path, 0 if index is None else index
    if not shutil.which("fc-match"):
        raise ValueError("Provide a Chinese font with --font.")
    result = subprocess.run(
        ["fc-match", "-f", "%{file}\n%{index}", "Noto Sans CJK SC:lang=zh-cn"],
        check=True,
        capture_output=True,
        text=True,
    )
    file, face_index = result.stdout.splitlines()
    return Path(file), int(face_index)


def convert_cff(source, cmap, output):
    """Convert the required CFF glyphs to TrueType outlines for ReportLab."""
    names = [".notdef"] + sorted(set(cmap.values()) - {".notdef"})
    glyph_set = source.getGlyphSet()
    glyphs = {}
    for name in names:
        pen = TTGlyphPen(glyph_set)
        glyph_set[name].draw(Cu2QuPen(pen, max_err=1.0, reverse_direction=True))
        glyphs[name] = pen.glyph()

    hhea = source["hhea"]
    builder = FontBuilder(source["head"].unitsPerEm, isTTF=True)
    builder.setupGlyphOrder(names)
    builder.setupCharacterMap(cmap)
    builder.setupGlyf(glyphs)
    builder.setupHorizontalMetrics({
        name: (source["hmtx"][name][0], getattr(glyph, "xMin", 0))
        for name, glyph in glyphs.items()
    })
    builder.setupHorizontalHeader(ascent=hhea.ascent, descent=hhea.descent)
    builder.setupNameTable({"familyName": FONT, "styleName": "Regular", "psName": FONT})
    builder.setupOS2(
        sTypoAscender=hhea.ascent, sTypoDescender=hhea.descent,
        usWinAscent=max(0, hhea.ascent), usWinDescent=max(0, -hhea.descent),
    )
    builder.setupPost()
    builder.save(output)


def register_font(document, work, path, index):
    path, index = select_font(path, index)
    labels = json.dumps(document, ensure_ascii=False) + CHECK_TITLE + DEFAULT_FOOTER + "·"
    required = {ord(char) for char in labels if char.isprintable()} | set(range(32, 127))
    with OpenTypeFont(path, fontNumber=index) as source:
        available = source.getBestCmap()
        missing = sorted(required - available.keys())
        if missing:
            symbols = ", ".join(f"U+{code:04X}" for code in missing[:12])
            raise ValueError(f"Font lacks {symbols}. Choose another font with --font.")
        if "glyf" not in source:
            converted = work / "guide-font.ttf"
            convert_cff(source, {code: available[code] for code in required}, converted)
            path, index = converted, 0
    pdfmetrics.registerFont(TTFont(FONT, str(path), subfontIndex=index))


def paragraph(text, width, size=11.2, leading=17, color=INK):
    style = ParagraphStyle(
        "GuideText", fontName=FONT, fontSize=size, leading=leading,
        textColor=color, wordWrap="CJK",
    )
    block = Paragraph(escape(text).replace("\n", "<br/>"), style)
    _, height = block.wrap(width, HEIGHT)
    return block, height


def put_paragraph(canvas, text, left, top, width, **style):
    block, height = paragraph(text, width, **style)
    guard_space(top, height)
    block.drawOn(canvas, left, top - height)
    return top - height


def guard_space(top, height):
    if top - height < 59:
        raise ValueError("Page overflows. Divide the operations into two pages.")


def tag(canvas, x, y, value):
    radius = 8.7
    canvas.setFillColor(BLUE)
    canvas.circle(x, y, radius, stroke=0, fill=1)
    canvas.setFillColor(WHITE)
    canvas.setFont(FONT, 8.2)
    canvas.drawCentredString(x, y - 2.6, str(value))


def image_point(rect, pair):
    u, v = pair
    if not 0 <= u <= 1 or not 0 <= v <= 1:
        raise ValueError("Marker coordinates must be between zero and one.")
    x, y, width, height = rect
    return x + u * width, y + (1 - v) * height


def add_mark(canvas, rect, mark, step_count):
    step = mark["step"]
    if type(step) is not int or not 1 <= step <= step_count:
        raise ValueError(f"Marker {step!r} has no matching instruction.")
    u, v = mark["target"]
    target = image_point(rect, (u, v))
    suggested = (u + (0.10 if u < 0.75 else -0.10), v)
    badge_x, badge_y = image_point(rect, mark.get("badge", suggested))
    x, y, width, height = rect
    bx = max(x + 10, min(badge_x, x + width - 10))
    by = max(y + 10, min(badge_y, y + height - 10))
    canvas.setStrokeColor(WHITE)
    canvas.setLineWidth(2.2)
    canvas.line(bx, by, *target)
    canvas.setStrokeColor(BLUE)
    canvas.setLineWidth(0.9)
    canvas.line(bx, by, *target)
    canvas.setFillColor(BLUE)
    canvas.circle(*target, 2.2, stroke=0, fill=1)
    tag(canvas, bx, by, step)


def draw_figures(canvas, base_dir, top, figures, step_count):
    gap, inset = 12, 10
    for start in range(0, len(figures), 2):
        row = figures[start:start + 2]
        width = (CONTENT - (len(row) - 1) * gap) / len(row)
        cards = []
        for figure in row:
            picture = ImageReader(str(base_dir / figure["file"]))
            iw, ih = picture.getSize()
            ratio = min((width - 2 * inset) / iw, 245 / ih)
            caption, cap_height = paragraph(
                figure.get("caption", ""), width - 2 * inset,
                size=10.3, leading=13.6, color=MUTED,
            )
            cards.append((figure, picture, iw * ratio, ih * ratio, caption, cap_height))
        card_height = max(ih + cap + 3 * inset for _, _, _, ih, _, cap in cards)
        guard_space(top, card_height)
        for idx, (figure, picture, iw, ih, caption, cap_height) in enumerate(cards):
            x = MARGIN + idx * (width + gap)
            canvas.setFillColor(PANEL)
            canvas.roundRect(x, top - card_height, width, card_height, 7, stroke=0, fill=1)
            caption.drawOn(canvas, x + inset, top - inset - cap_height)
            rect = (x + (width - iw) / 2, top - 2 * inset - cap_height - ih, iw, ih)
            canvas.drawImage(picture, *rect, mask="auto")
            for mark in figure.get("marks", []):
                add_mark(canvas, rect, mark, step_count)
        top -= card_height + 14
    return top


def draw_page(canvas, document, page, number, base_dir):
    steps = page["steps"]
    if not steps:
        raise ValueError("An operation page needs at least one step.")
    canvas.bookmarkPage(f"page-{number}")
    canvas.addOutlineEntry(page["title"], f"page-{number}")
    canvas.setFillColor(MUTED)
    canvas.setFont(FONT, 9.2)
    canvas.drawRightString(WIDTH - MARGIN, HEIGHT - MARGIN, f"{number} / {len(document['pages'])}")
    top = put_paragraph(
        canvas, page.get("section", "SOLIDWORKS"), MARGIN, HEIGHT - MARGIN + 9,
        CONTENT - 46, size=9.8, leading=13, color=BLUE,
    ) - 11
    top = put_paragraph(canvas, page["title"], MARGIN, top, CONTENT, size=24, leading=30) - 9
    if page.get("lead"):
        top = put_paragraph(canvas, page["lead"], MARGIN, top, CONTENT, color=MUTED) - 6
    top = draw_figures(canvas, base_dir, top - 6, page.get("figures", []), len(steps))

    for index, step in enumerate(steps, 1):
        tag(canvas, MARGIN + 9, top - 8.6, index)
        top = put_paragraph(canvas, step["action"], MARGIN + 27, top, CONTENT - 27,
                            size=12.1, color=INK) - 2
        if step.get("detail"):
            top = put_paragraph(canvas, step["detail"], MARGIN + 27, top, CONTENT - 27)
        top -= 10

    if page.get("check"):
        content, height = paragraph(page["check"], CONTENT - 24, size=10.6, leading=16)
        card_height = height + 32
        guard_space(top, card_height)
        canvas.setFillColor(CHECK)
        canvas.roundRect(MARGIN, top - card_height, CONTENT, card_height, 7, stroke=0, fill=1)
        canvas.setFillColor(BLUE)
        canvas.setFont(FONT, 10.2)
        canvas.drawString(MARGIN + 12, top - 16, CHECK_TITLE)
        content.drawOn(canvas, MARGIN + 12, top - card_height + 8)

    canvas.setStrokeColor(LINE)
    canvas.line(MARGIN, 39, WIDTH - MARGIN, 39)
    footer = document.get("footer", DEFAULT_FOOTER)
    link = page.get("source")
    foot_size = 8.4
    footer_width = pdfmetrics.stringWidth(footer, FONT, foot_size)
    link_width = pdfmetrics.stringWidth(link["label"], FONT, foot_size) if link else 0
    if footer_width + link_width + 16 > CONTENT:
        raise ValueError("Shorten the footer or the source label.")
    canvas.setFillColor(MUTED)
    canvas.setFont(FONT, foot_size)
    canvas.drawString(MARGIN, 25, footer)
    if link:
        canvas.setFillColor(BLUE)
        right = WIDTH - MARGIN
        canvas.drawRightString(right, 25, link["label"])
        canvas.linkURL(link["url"], (right - link_width, 22, right, 35), relative=0)
    canvas.showPage()


def render(manifest, output, font, index):
    document = json.loads(manifest.read_text(encoding="utf-8"))
    if not document["pages"]:
        raise ValueError("The manifest does not contain any pages.")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".guide-", dir=output.parent) as work:
        work = Path(work)
        register_font(document, work, font, index)
        draft = work / "guide.pdf"
        canvas = Canvas(str(draft), pagesize=A4, pageCompression=1)
        canvas.setTitle(document["title"])
        for number, page in enumerate(document["pages"], start=1):
            try:
                draw_page(canvas, document, page, number, manifest.parent)
            except (KeyError, TypeError, ValueError, OSError) as error:
                raise ValueError(f"Page {number}: {error}") from error
        canvas.save()
        draft.replace(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="UTF-8 JSON content manifest")
    parser.add_argument("output", type=Path, help="Destination PDF")
    parser.add_argument("--font", type=Path, help="Local CJK font file")
    parser.add_argument("--font-index", type=int, help="Face index in the provided font collection")
    args = parser.parse_args()
    try:
        render(args.manifest, args.output, args.font, args.font_index)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
