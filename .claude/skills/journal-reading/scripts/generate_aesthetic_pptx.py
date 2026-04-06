"""
generate_aesthetic_pptx.py — Helper library for journal-reading PPTX generation.

Professional, clean medical presentation style inspired by modern web design:
- High-contrast color palette with light slide backgrounds
- Card-like content blocks with left accent borders
- Gradient-style title/ending slides
- Key-point boxes with deep-blue gradient fill
- Highlight boxes with warm-yellow fill
- 16:9 widescreen layout (13.333 × 7.5 inches)
"""

import collections
import collections.abc
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree as _etree

_DML_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"

# ── Color Palette (high contrast, web-inspired) ──────────────
DEEP_BLUE = RGBColor(0x0A, 0x40, 0x75)       # primary — title bars, headers
MEDIUM_BLUE = RGBColor(0x1A, 0x5E, 0x9A)      # primary-light — accents
DARK_TEXT = RGBColor(0x1E, 0x29, 0x3B)         # near-black for body text (higher contrast than #333)
ACCENT_RED = RGBColor(0xC0, 0x39, 0x2B)        # significant p-values
SUCCESS_GREEN = RGBColor(0x1E, 0x84, 0x49)     # strengths, positive findings
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
MUTED_GRAY = RGBColor(0x7F, 0x8C, 0x8D)       # captions, secondary text
LIGHT_BG = RGBColor(0xF8, 0xF9, 0xFA)         # slide background — light gray
CARD_BORDER = RGBColor(0x29, 0x80, 0xB9)       # card left accent
HIGHLIGHT_BG = RGBColor(0xFF, 0xF3, 0xCD)      # warm yellow for highlight boxes
KEY_POINT_BG = DEEP_BLUE                       # key-point boxes use deep blue
TABLE_ALT_ROW = RGBColor(0xF4, 0xF6, 0xF9)    # alternating table rows
SECTION_NUM_COLOR = RGBColor(0x29, 0x80, 0xB9) # section number label

# ── Font Sizes ─────────────────────────────────────────────────
TITLE_SIZE = Pt(32)
BODY_SIZE = Pt(22)
SUB_HEADER_SIZE = Pt(24)
TABLE_HEADER_SIZE = Pt(18)
TABLE_CELL_SIZE = Pt(16)
CAPTION_SIZE = Pt(14)
SLIDE_NUM_SIZE = Pt(10)
SECTION_NUM_SIZE = Pt(13)

# ── Slide Dimensions (16:9) ───────────────────────────────────
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# ── Title Bar ────────────────────────────────────────────────
TITLE_BAR_H = Inches(1.0)
ACCENT_LINE_H = Inches(0.05)


def set_run(p, text, font_size=BODY_SIZE, color=DARK_TEXT, bold=False, name="Helvetica"):
    """Low-level helper: add a run to paragraph p with full formatting."""
    run = p.add_run()
    run.text = text
    run.font.size = font_size
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = name
    return run


def create_presentation():
    """Create a 16:9 Presentation object."""
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def _set_slide_bg(slide, color):
    """Set solid background color on a slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_shape_with_fill(slide, left, top, width, height, fill_color):
    """Add a filled rectangle shape with no border."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    return shape


def _add_card_bg(slide, left, top, width, height, accent_color=CARD_BORDER):
    """Add a card-like background: white rounded rect with left accent border.

    Creates a visual card by layering:
    1. A thin colored rectangle on the left (accent border)
    2. A white rounded rectangle for the card body
    """
    accent_w = Inches(0.06)
    # Accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, accent_w, height)
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent_color
    bar.line.fill.background()
    # Card body
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + accent_w, top, width - accent_w, height)
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = RGBColor(0xDE, 0xE2, 0xE6)
    card.line.width = Pt(0.75)
    card.shadow.inherit = False
    return card


def add_title_slide(prs, title, authors, journal_line, loe_line,
                    presenter="", supervisor="", date=""):
    """Gradient-style title slide with high contrast text."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _set_slide_bg(slide, DEEP_BLUE)

    # Subtle gradient overlay (lighter blue strip at top)
    _add_shape_with_fill(slide, 0, 0, SLIDE_W, Inches(0.08), MEDIUM_BLUE)

    # Title
    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.9), Inches(11.7), Inches(2.2))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    set_run(p, title, Pt(36), WHITE, bold=True)

    # Authors
    txBox2 = slide.shapes.add_textbox(Inches(0.8), Inches(3.2), Inches(11.7), Inches(1.2))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    set_run(p2, authors, Pt(20), RGBColor(0xCC, 0xDD, 0xEE), bold=False)
    p3 = tf2.add_paragraph()
    set_run(p3, journal_line, Pt(18), RGBColor(0x90, 0xBB, 0xDD), bold=False)

    # LOE badge
    if loe_line:
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                        Inches(0.8), Inches(4.6), Inches(7.0), Inches(0.5))
        badge.fill.solid()
        badge.fill.fore_color.rgb = RGBColor(0x33, 0x55, 0x22)
        badge.fill.fore_color.rgb = RGBColor(0xFF, 0xD7, 0x00)
        badge.fill.solid()
        badge.fill.fore_color.theme_color = None
        badge.fill.fore_color.rgb = RGBColor(0x2C, 0x3E, 0x10)
        badge.line.fill.background()
        # Simpler approach: just use text with gold color
        txBox3 = slide.shapes.add_textbox(Inches(0.8), Inches(4.55), Inches(7.0), Inches(0.5))
        tf3 = txBox3.text_frame
        p4 = tf3.paragraphs[0]
        set_run(p4, loe_line, Pt(18), RGBColor(0xFF, 0xD7, 0x00), bold=True)
        # Remove the badge shape (just keep text)
        sp = badge._element
        sp.getparent().remove(sp)

    # Presenter info with divider line
    if presenter or supervisor:
        # Divider line
        _add_shape_with_fill(slide, Inches(0.8), Inches(5.5), Inches(11.7), Inches(0.02),
                             RGBColor(0x40, 0x60, 0x90))
        info_parts = []
        if presenter:
            info_parts.append(f"Presenter: {presenter}")
        if supervisor:
            info_parts.append(f"Supervisor: {supervisor}")
        if date:
            info_parts.append(date)
        txBox4 = slide.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(11.7), Inches(1.0))
        tf4 = txBox4.text_frame
        tf4.word_wrap = True
        for i, part in enumerate(info_parts):
            p5 = tf4.paragraphs[0] if i == 0 else tf4.add_paragraph()
            set_run(p5, part, Pt(16), RGBColor(0xCC, 0xCC, 0xCC), bold=False)

    return slide


def add_content_slide(prs, title):
    """Content slide with unified light background and blue title text + accent underline."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _set_slide_bg(slide, LIGHT_BG)

    # Title text (blue, bold, on light background)
    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.7), Inches(0.7))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    set_run(p, title, TITLE_SIZE, DEEP_BLUE, bold=True)

    # Accent underline below title
    _add_shape_with_fill(slide, Inches(0.8), Inches(1.05), Inches(3.5), Inches(0.04), MEDIUM_BLUE)

    return slide


def add_section_num(slide, text, left=Inches(0.8), top=Inches(1.15)):
    """Add a small section number label (e.g., '01 — Methods') below the title underline."""
    txBox = slide.shapes.add_textbox(left, top, Inches(6.0), Inches(0.3))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    set_run(p, text.upper(), SECTION_NUM_SIZE, SECTION_NUM_COLOR, bold=True)
    return txBox


def add_outline_slide(prs, sections):
    """Two-column numbered TOC with circled numbers."""
    slide = add_content_slide(prs, "Outline")

    mid = (len(sections) + 1) // 2
    col1 = sections[:mid]
    col2 = sections[mid:]

    BADGE = Inches(0.5)
    TEXT_H = Inches(0.45)
    ROW_STEP = Inches(0.6)
    TOP0 = Inches(1.4)

    for col_idx, col_sections in enumerate([col1, col2]):
        if not col_sections:
            continue
        x_base = Inches(0.9) if col_idx == 0 else Inches(6.9)
        for i, sec in enumerate(col_sections):
            num = i + 1 if col_idx == 0 else mid + i + 1
            row_top = TOP0 + ROW_STEP * i
            badge_top = row_top + (TEXT_H - BADGE) // 2

            # Rounded-square numbered badge (uniform 0.5" — fits 2-digit numbers)
            badge = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE, x_base, badge_top, BADGE, BADGE
            )
            badge.fill.solid()
            badge.fill.fore_color.rgb = DEEP_BLUE
            badge.line.fill.background()
            # Set rounded-corner adjustment to 30000 for consistent radius
            prst = badge._element.find('.//{%s}prstGeom' % _DML_NS)
            if prst is not None:
                avLst = prst.find('{%s}avLst' % _DML_NS)
                if avLst is None:
                    avLst = _etree.SubElement(prst, '{%s}avLst' % _DML_NS)
                for c in list(avLst):
                    avLst.remove(c)
                gd = _etree.SubElement(avLst, '{%s}gd' % _DML_NS)
                gd.set('name', 'adj')
                gd.set('fmla', 'val 30000')

            ctf = badge.text_frame
            ctf.word_wrap = False
            ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = 0
            ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
            cp = ctf.paragraphs[0]
            cp.alignment = PP_ALIGN.CENTER
            # Smaller font for double-digit numbers so they stay inside the badge
            badge_font = Pt(16) if num < 10 else Pt(13)
            set_run(cp, str(num), badge_font, WHITE, bold=True)

            # Section text — vertically aligned with badge center
            txBox = slide.shapes.add_textbox(
                x_base + Inches(0.65), row_top, Inches(5.2), TEXT_H
            )
            tf = txBox.text_frame
            tf.word_wrap = True
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = tf.paragraphs[0]
            set_run(p, sec, Pt(18), DARK_TEXT, bold=False)

    return slide


def add_ending_slide(prs, presenter="", supervisor="", citation=""):
    """Thank you / Q&A ending slide matching title slide style."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _set_slide_bg(slide, DEEP_BLUE)

    txBox = slide.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.3), Inches(2.0))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_run(p, "Thank You", Pt(44), WHITE, bold=True)
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    set_run(p2, "Questions & Discussion", Pt(28), RGBColor(0xCC, 0xDD, 0xEE), bold=False)

    if presenter or supervisor:
        _add_shape_with_fill(slide, Inches(3.0), Inches(4.2), Inches(7.3), Inches(0.02),
                             RGBColor(0x40, 0x60, 0x90))
        txBox2 = slide.shapes.add_textbox(Inches(1.0), Inches(4.5), Inches(11.3), Inches(1.0))
        tf2 = txBox2.text_frame
        tf2.word_wrap = True
        info = ""
        if presenter:
            info += f"Presenter: {presenter}"
        if supervisor:
            info += f"   |   Supervisor: {supervisor}"
        p3 = tf2.paragraphs[0]
        p3.alignment = PP_ALIGN.CENTER
        set_run(p3, info, Pt(18), RGBColor(0xCC, 0xCC, 0xCC), bold=False)

    if citation:
        txBox3 = slide.shapes.add_textbox(Inches(1.0), Inches(5.8), Inches(11.3), Inches(1.0))
        tf3 = txBox3.text_frame
        tf3.word_wrap = True
        p4 = tf3.paragraphs[0]
        p4.alignment = PP_ALIGN.CENTER
        set_run(p4, citation, Pt(14), RGBColor(0x90, 0xAA, 0xCC), bold=False)

    return slide


def add_bullets(slide, items, left=Inches(0.8), top=Inches(1.4),
                width=Inches(11.7), height=Inches(5.5), font_size=BODY_SIZE):
    """
    Add a bullet list to a slide.

    items: list of strings, tuples, or dicts:
      - str: plain bullet text
      - ("Bold prefix:", "rest of text"): bold prefix + normal rest
      - {"red": "text"}: red-colored text (for significant p-values)
      - {"green": "text"}: green-colored text (for positive findings)
    """
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(6)

        if isinstance(item, tuple) and len(item) == 2:
            set_run(p, item[0] + " ", font_size, DEEP_BLUE, bold=True)
            set_run(p, item[1], font_size, DARK_TEXT, bold=False)
        elif isinstance(item, dict) and "red" in item:
            set_run(p, item["red"], font_size, ACCENT_RED, bold=True)
        elif isinstance(item, dict) and "green" in item:
            set_run(p, item["green"], font_size, SUCCESS_GREEN, bold=True)
        elif item == "":
            set_run(p, " ", font_size, DARK_TEXT, bold=False)
        else:
            set_run(p, str(item), font_size, DARK_TEXT, bold=False)

    return txBox


def add_highlight_box(slide, lines, left=Inches(0.6), top=Inches(5.0),
                      width=Inches(12.0), height=None,
                      bg_color=None, font_size=Pt(14),
                      text_color=DARK_TEXT, bold=False):
    """
    Add a highlight box with warm-yellow background and left accent border.

    lines: a LIST of strings — each becomes a separate paragraph with full formatting.
    NEVER pass a single string with \\n — always split into a list.
    """
    if bg_color is None:
        bg_color = HIGHLIGHT_BG
    if height is None:
        height = Inches(0.4 + 0.35 * len(lines))

    # Left accent bar
    bar_w = Inches(0.06)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, bar_w, height)
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(0xF0, 0xC0, 0x40)
    bar.line.fill.background()

    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + bar_w, top, width - bar_w, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.fill.background()

    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.1)
    tf.margin_bottom = Inches(0.1)

    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        if isinstance(line, dict) and "red" in line:
            set_run(p, line["red"], font_size, ACCENT_RED, bold=True)
        elif isinstance(line, tuple) and len(line) == 2:
            set_run(p, line[0] + " ", font_size, DEEP_BLUE, bold=True)
            set_run(p, line[1], font_size, text_color, bold=False)
        else:
            set_run(p, str(line), font_size, text_color, bold=bold)

    return shape


def add_key_point(slide, lines, left=Inches(0.6), top=Inches(5.0),
                  width=Inches(12.0), height=None, font_size=Pt(14)):
    """
    Add a key-point box with deep-blue background and white text.
    Used for KEY FINDING or CLINICAL PEARL — more emphasis than highlight_box.
    """
    if height is None:
        height = Inches(0.4 + 0.35 * len(lines))

    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = DEEP_BLUE
    shape.line.fill.background()

    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.25)
    tf.margin_right = Inches(0.25)
    tf.margin_top = Inches(0.1)
    tf.margin_bottom = Inches(0.1)

    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        if isinstance(line, tuple) and len(line) == 2:
            set_run(p, line[0] + " ", font_size, RGBColor(0xF1, 0xC4, 0x0F), bold=True)
            set_run(p, line[1], font_size, WHITE, bold=False)
        else:
            set_run(p, str(line), font_size, WHITE, bold=False)

    return shape


def add_styled_table(slide, headers, data, left=Inches(0.6), top=Inches(1.4),
                     width=Inches(12.0), height=None):
    """
    Add a styled table with deep-blue header row and clean alternating rows.

    data cells can be:
      - str: plain text
      - {"red": "text"}: red bold text (for significant p-values)
      - {"green": "text"}: green bold text
    """
    rows = len(data) + 1
    cols = len(headers)
    if height is None:
        height = Inches(0.5 + 0.45 * rows)

    shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = shape.table

    # Header row
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = DEEP_BLUE
        tf = cell.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        set_run(p, h, TABLE_HEADER_SIZE, WHITE, bold=True)

    # Data rows
    for r, row_data in enumerate(data):
        for c, cell_val in enumerate(row_data):
            cell = table.cell(r + 1, c)
            tf = cell.text_frame
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if c > 0 else PP_ALIGN.LEFT
            if isinstance(cell_val, dict) and "red" in cell_val:
                set_run(p, cell_val["red"], TABLE_CELL_SIZE, ACCENT_RED, bold=True)
            elif isinstance(cell_val, dict) and "green" in cell_val:
                set_run(p, cell_val["green"], TABLE_CELL_SIZE, SUCCESS_GREEN, bold=True)
            else:
                set_run(p, str(cell_val), TABLE_CELL_SIZE, DARK_TEXT, bold=False)
            # Alternating row background
            if r % 2 == 1:
                cell.fill.solid()
                cell.fill.fore_color.rgb = TABLE_ALT_ROW

    return shape


def add_image(slide, path, left=Inches(0.6), top=Inches(1.4), width=Inches(5.5)):
    """Insert an image with existence check. Returns shape or None."""
    if not os.path.exists(path):
        print(f"  WARNING: Image not found: {path}")
        return None
    return slide.shapes.add_picture(path, left, top, width=width)


def add_caption(slide, text, left=Inches(0.6), top=Inches(6.5), width=Inches(12.0)):
    """Add muted gray caption text."""
    txBox = slide.shapes.add_textbox(left, top, width, Inches(0.4))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    set_run(p, text, CAPTION_SIZE, MUTED_GRAY, bold=False)
    return txBox


def add_slide_numbers(prs):
    """Add 'X / N' slide numbers to bottom-right of every slide."""
    total = len(prs.slides)
    for i, slide in enumerate(prs.slides):
        txBox = slide.shapes.add_textbox(
            SLIDE_W - Inches(1.2), SLIDE_H - Inches(0.45),
            Inches(1.0), Inches(0.3)
        )
        tf = txBox.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT
        set_run(p, f"{i + 1} / {total}", SLIDE_NUM_SIZE, MUTED_GRAY, bold=False)
