"""Shared python-pptx helpers for Leptomeningeal-metastasis journal readings.

Design goals (per user request):
  - big fonts, few words per slide
  - tables / charts presented on their own slide
  - "spotlight" conclusion pattern: a figure/table shown alone, then on the NEXT
    slide the same image becomes a dimmed full-bleed background with a bright
    bordered box zooming in on / framing the key takeaway.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image

# ---------------- palette ----------------
DEEP_BLUE     = RGBColor(0x1B, 0x36, 0x5D)
MEDIUM_BLUE   = RGBColor(0x2E, 0x5B, 0x9A)
LIGHT_BLUE    = RGBColor(0xE8, 0xF0, 0xFA)
DARK_TEXT     = RGBColor(0x1E, 0x29, 0x3B)
MUTED_GRAY    = RGBColor(0x64, 0x74, 0x8B)
WHITE         = RGBColor(0xFF, 0xFF, 0xFF)
ACCENT_RED    = RGBColor(0xC0, 0x2A, 0x2A)
SUCCESS_GREEN = RGBColor(0x1E, 0x7D, 0x4F)
GOLD          = RGBColor(0xD9, 0xA4, 0x06)
LIGHT_BG      = RGBColor(0xF6, 0xF8, 0xFB)
CARD_BG       = RGBColor(0xFF, 0xFF, 0xFF)
CARD_BORDER   = RGBColor(0xD5, 0xDE, 0xEA)
HIGHLIGHT_BG  = RGBColor(0xFD, 0xF6, 0xE3)
TABLE_ALT     = RGBColor(0xEE, 0xF3, 0xF9)

SW, SH = Inches(13.333), Inches(7.5)
FONT = "Arial"

# ---------------- low-level ----------------

def set_run(p, text, size, color, bold=False, italic=False, font=FONT):
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
    r.font.name = font; r.font.color.rgb = color
    return r

def _set_bg(slide, color):
    el = slide.background.element
    # remove existing
    for tag in ("bgPr", "bgRef"):
        for e in el.findall(qn("p:" + tag)):
            el.remove(e)
    bgPr = el.makeelement(qn("p:bgPr"), {})
    fill = bgPr.makeelement(qn("a:solidFill"), {})
    clr = fill.makeelement(qn("a:srgbClr"), {"val": "%02X%02X%02X" % (color[0], color[1], color[2])})
    fill.append(clr); bgPr.append(fill)
    bgPr.append(bgPr.makeelement(qn("a:effectLst"), {}))
    el.append(bgPr)

def _set_alpha(shape, alpha_pct):
    """Set fill transparency. alpha_pct = opacity 0-100."""
    sp = shape.fill._xPr.find(qn("a:solidFill"))
    if sp is None:
        return
    clr = sp.find(qn("a:srgbClr"))
    if clr is None:
        return
    a = clr.makeelement(qn("a:alpha"), {"val": str(int(alpha_pct * 1000))})
    clr.append(a)

def _no_line(shape):
    shape.line.fill.background()

def _shadow_off(shape):
    shape.shadow.inherit = False

def rect(slide, x, y, w, h, fill=None, line=None, line_w=None, round_=False):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if round_ else MSO_SHAPE.RECTANGLE, x, y, w, h)
    _shadow_off(shp)
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None:
        _no_line(shp)
    else:
        shp.line.color.rgb = line
        shp.line.width = line_w or Pt(1)
    return shp

def textbox(slide, x, y, w, h, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.05); tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02); tf.margin_bottom = Inches(0.02)
    return tb, tf

def para(tf, first=False, align=PP_ALIGN.LEFT, space_after=6, space_before=0, line=1.0):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after); p.space_before = Pt(space_before)
    try: p.line_spacing = line
    except Exception: pass
    return p

def img_size(path):
    with Image.open(path) as im:
        return im.size

def fit_image(slide, path, box_x, box_y, box_w, box_h):
    """Place image contained within a box, centered, preserving aspect."""
    iw, ih = img_size(path)
    ar = iw / ih; bar = box_w / box_h
    if ar > bar:
        w = box_w; h = int(box_w / ar)
    else:
        h = box_h; w = int(box_h * ar)
    x = box_x + (box_w - w) // 2
    y = box_y + (box_h - h) // 2
    return slide.shapes.add_picture(path, x, y, width=w, height=h)

# ---------------- slide scaffolds ----------------

def new_prs():
    prs = Presentation()
    prs.slide_width = SW; prs.slide_height = SH
    return prs

def blank(prs, bg=LIGHT_BG):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    _set_bg(s, bg)
    return s

def content_slide(prs, title, section=None):
    s = blank(prs, LIGHT_BG)
    # top title bar
    rect(s, Inches(0), Inches(0), SW, Inches(1.15), fill=DEEP_BLUE)
    rect(s, Inches(0), Inches(1.15), SW, Inches(0.06), fill=GOLD)
    tb, tf = textbox(s, Inches(0.6), Inches(0.12), Inches(12.1), Inches(0.95),
                     anchor=MSO_ANCHOR.MIDDLE)
    p = para(tf, first=True)
    set_run(p, title, 30, WHITE, bold=True)
    if section:
        tb2, tf2 = textbox(s, Inches(0.62), Inches(1.28), Inches(12), Inches(0.4))
        p2 = para(tf2, first=True)
        set_run(p2, section, 15, MEDIUM_BLUE, bold=True)
    return s

def title_slide(prs, title, authors, journal, tags, presenter, supervisor, occasion):
    s = blank(prs, DEEP_BLUE)
    # gold accent bar
    rect(s, Inches(0), Inches(0), Inches(0.28), SH, fill=GOLD)
    # topic label
    tb, tf = textbox(s, Inches(0.9), Inches(0.75), Inches(11.5), Inches(0.5))
    p = para(tf, first=True); set_run(p, occasion, 17, GOLD, bold=True)
    # title
    tb, tf = textbox(s, Inches(0.9), Inches(1.5), Inches(11.6), Inches(2.6),
                     anchor=MSO_ANCHOR.TOP)
    p = para(tf, first=True, line=1.08)
    set_run(p, title, 38, WHITE, bold=True)
    # authors
    tb, tf = textbox(s, Inches(0.9), Inches(4.15), Inches(11.6), Inches(0.6))
    p = para(tf, first=True); set_run(p, authors, 18, LIGHT_BLUE, italic=True)
    # journal
    tb, tf = textbox(s, Inches(0.9), Inches(4.75), Inches(11.6), Inches(0.5))
    p = para(tf, first=True); set_run(p, journal, 16, RGBColor(0xB8,0xC9,0xE0))
    # tag badges
    x = Inches(0.9)
    for t in tags:
        w = Inches(0.22 + 0.115 * len(t))
        b = rect(s, x, Inches(5.45), w, Inches(0.5), fill=MEDIUM_BLUE, round_=True)
        b.line.color.rgb = GOLD; b.line.width = Pt(1)
        tf = b.text_frame; tf.word_wrap = False
        tf.margin_top = Inches(0.02); tf.margin_bottom = Inches(0.02)
        p = para(tf, first=True, align=PP_ALIGN.CENTER)
        set_run(p, t, 13, WHITE, bold=True)
        x = Emu(x) + Emu(w) + Inches(0.18)
    # presenter block
    rect(s, Inches(0.9), Inches(6.35), Inches(11.55), Inches(0.02), fill=RGBColor(0x4A,0x6A,0x93))
    tb, tf = textbox(s, Inches(0.9), Inches(6.5), Inches(11.6), Inches(0.8))
    p = para(tf, first=True)
    set_run(p, "Presenter: ", 15, RGBColor(0x9F,0xB4,0xD1))
    set_run(p, presenter, 15, WHITE, bold=True)
    set_run(p, "     Supervisor: ", 15, RGBColor(0x9F,0xB4,0xD1))
    set_run(p, supervisor, 15, WHITE, bold=True)
    return s

def outline_slide(prs, items):
    s = content_slide(prs, "Outline", "簡報大綱")
    n = len(items)
    col2 = (n + 1) // 2
    cols = [items[:col2], items[col2:]]
    x0 = [Inches(0.9), Inches(7.0)]
    for ci, col in enumerate(cols):
        y = Inches(1.75)
        for idx, it in enumerate(col):
            num = ci * col2 + idx + 1
            circ = rect(s, x0[ci], y, Inches(0.62), Inches(0.62), fill=MEDIUM_BLUE, round_=True)
            tf = circ.text_frame; tf.margin_left=0; tf.margin_right=0
            p = para(tf, first=True, align=PP_ALIGN.CENTER)
            set_run(p, str(num), 20, WHITE, bold=True)
            tb, tf = textbox(s, Emu(x0[ci])+Inches(0.85), y, Inches(4.9), Inches(0.62),
                             anchor=MSO_ANCHOR.MIDDLE)
            p = para(tf, first=True)
            set_run(p, it, 19, DARK_TEXT, bold=True)
            y = Emu(y) + Inches(0.9)
    return s

def bullets(slide, items, x=Inches(0.85), y=Inches(1.7), w=Inches(11.6), h=Inches(5.2),
            size=23, gap=12):
    """items: str | (bold, rest) | {'red'/'green'/'blue': text} | ('•sub', text) small."""
    tb, tf = textbox(slide, x, y, w, h)
    for i, it in enumerate(items):
        p = para(tf, first=(i == 0), space_after=gap, line=1.05)
        set_run(p, "▸  ", size, GOLD, bold=True)
        if isinstance(it, str):
            set_run(p, it, size, DARK_TEXT)
        elif isinstance(it, tuple):
            set_run(p, it[0] + "  ", size, DEEP_BLUE, bold=True)
            if len(it) > 1 and it[1]:
                set_run(p, it[1], size, DARK_TEXT)
        elif isinstance(it, dict):
            for k, v in it.items():
                c = {"red": ACCENT_RED, "green": SUCCESS_GREEN, "blue": MEDIUM_BLUE}.get(k, DARK_TEXT)
                set_run(p, v, size, c, bold=True)
    return tb

def key_point(slide, label, text, x=Inches(0.85), y=Inches(5.7), w=Inches(11.6), h=Inches(1.25)):
    box = rect(slide, x, y, w, h, fill=DEEP_BLUE, round_=True)
    rect(slide, x, y, Inches(0.14), h, fill=GOLD)
    tf = box.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.4); tf.margin_right = Inches(0.3)
    p = para(tf, first=True, line=1.05)
    set_run(p, label + "  ", 20, GOLD, bold=True)
    set_run(p, text, 21, WHITE, bold=True)
    return box

def highlight_box(slide, label, text, x=Inches(0.85), y=Inches(5.7), w=Inches(11.6), h=Inches(1.15)):
    box = rect(slide, x, y, w, h, fill=HIGHLIGHT_BG, round_=True)
    rect(slide, x, y, Inches(0.14), h, fill=GOLD)
    tf = box.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.4); tf.margin_right = Inches(0.3)
    p = para(tf, first=True, line=1.05)
    if label:
        set_run(p, label + "  ", 19, ACCENT_RED, bold=True)
    set_run(p, text, 19, DARK_TEXT, bold=True)
    return box

def styled_table(slide, headers, rows, x, y, w, col_w=None, header_size=17, cell_size=17,
                 row_h=Inches(0.6), header_h=Inches(0.62)):
    """rows: list of list; cell = str | {'red'/'green'/'bold': text}."""
    nrows = len(rows) + 1; ncols = len(headers)
    total_h = header_h + row_h * len(rows)
    gtbl = slide.shapes.add_table(nrows, ncols, x, y, w, total_h).table
    gtbl.first_row = False; gtbl.horz_banding = False
    if col_w:
        for i, cw in enumerate(col_w):
            gtbl.columns[i].width = cw
    # header
    for j, hd in enumerate(headers):
        c = gtbl.cell(0, j)
        c.fill.solid(); c.fill.fore_color.rgb = DEEP_BLUE
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.margin_top = Inches(0.02); c.margin_bottom = Inches(0.02)
        c.margin_left = Inches(0.08); c.margin_right = Inches(0.06)
        tf = c.text_frame; p = para(tf, first=True, align=PP_ALIGN.CENTER)
        set_run(p, hd, header_size, WHITE, bold=True)
    gtbl.rows[0].height = header_h
    for i, row in enumerate(rows):
        gtbl.rows[i+1].height = row_h
        for j, val in enumerate(row):
            c = gtbl.cell(i+1, j)
            c.fill.solid()
            c.fill.fore_color.rgb = TABLE_ALT if i % 2 else CARD_BG
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.margin_top = Inches(0.02); c.margin_bottom = Inches(0.02)
            c.margin_left = Inches(0.08); c.margin_right = Inches(0.06)
            tf = c.text_frame
            p = para(tf, first=True, align=PP_ALIGN.CENTER if j else PP_ALIGN.LEFT)
            color, bold = DARK_TEXT, False
            txt = val
            if isinstance(val, dict):
                for k, v in val.items():
                    color = {"red": ACCENT_RED, "green": SUCCESS_GREEN, "bold": DEEP_BLUE}.get(k, DARK_TEXT)
                    bold = True; txt = v
            set_run(p, str(txt), cell_size, color, bold=bold)
    return gtbl

def caption(slide, text, x, y, w, size=14):
    tb, tf = textbox(slide, x, y, w, Inches(0.5))
    p = para(tf, first=True, align=PP_ALIGN.CENTER)
    set_run(p, text, size, MUTED_GRAY, italic=True)
    return tb

# ---------------- figure-alone + spotlight pattern ----------------

def figure_slide(prs, title, section, img, cap):
    """A figure/table presented ALONE (large, centered) on its own slide."""
    s = content_slide(prs, title, section)
    fit_image(s, img, Inches(1.4), Inches(1.55), Inches(10.5), Inches(5.0))
    caption(s, cap, Inches(1.0), Inches(6.65), Inches(11.3), size=15)
    return s

def spotlight_slide(prs, title, section, img, label, conclusion,
                    zoom_img=None, crop=None):
    """The SAME figure/table becomes a dimmed full-bleed background, with a bright
    framed 'zoom' box + the conclusion. crop=(l,t,r,b) fractional to zoom into."""
    s = blank(prs, DARK_TEXT)
    # full-bleed dimmed background image
    pic = fit_image(s, img, Inches(0), Inches(0), SW, SH)
    # white veil to dim it
    veil = rect(s, Inches(0), Inches(0), SW, SH, fill=WHITE)
    _set_alpha(veil, 72)
    # thin top bar with title
    bar = rect(s, Inches(0), Inches(0), SW, Inches(1.0), fill=DEEP_BLUE)
    _set_alpha(bar, 94)
    tb, tf = textbox(s, Inches(0.6), Inches(0.1), Inches(12.1), Inches(0.8),
                     anchor=MSO_ANCHOR.MIDDLE)
    p = para(tf, first=True); set_run(p, title, 27, WHITE, bold=True)

    # zoom framed box (left) — cropped detail of the figure
    zx, zy, zw, zh = Inches(0.75), Inches(1.55), Inches(5.7), Inches(5.2)
    frame = rect(s, Emu(zx)-Inches(0.09), Emu(zy)-Inches(0.09),
                 Emu(zw)+Inches(0.18), Emu(zh)+Inches(0.18),
                 fill=WHITE, line=GOLD, line_w=Pt(3.5), round_=True)
    src = zoom_img or img
    if crop:
        src = _make_crop(src, crop)
    fit_image(s, src, zx, zy, zw, zh)
    caption(s, "🔍 特寫 / Zoom-in", zx, Emu(zy)+Emu(zh)+Inches(0.02), zw, size=13)

    # conclusion box (right)
    cx, cy, cw = Inches(6.85), Inches(1.7), Inches(5.75)
    cbox = rect(s, cx, cy, cw, Inches(4.9), fill=DEEP_BLUE, round_=True)
    _set_alpha(cbox, 97)
    rect(s, cx, cy, Inches(0.16), Inches(4.9), fill=GOLD)
    tf = cbox.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.45); tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.4)
    p = para(tf, first=True, space_after=16)
    set_run(p, label, 22, GOLD, bold=True)
    for line in conclusion:
        p = para(tf, space_after=14, line=1.1)
        set_run(p, "•  ", 22, GOLD, bold=True)
        if isinstance(line, tuple):
            set_run(p, line[0], 22, WHITE, bold=True)
            if len(line) > 1 and line[1]:
                set_run(p, "  " + line[1], 20, RGBColor(0xD5,0xE2,0xF2))
        elif isinstance(line, dict):
            for k, v in line.items():
                c = {"red": RGBColor(0xF3,0xB0,0xB0), "green": RGBColor(0xA8,0xE0,0xC4),
                     "gold": GOLD}.get(k, WHITE)
                set_run(p, v, 22, c, bold=True)
        else:
            set_run(p, line, 22, WHITE)
    return s

def _make_crop(img, crop):
    """crop = (left,top,right,bottom) as 0-1 fractions; returns temp path."""
    l, t, r, b = crop
    with Image.open(img) as im:
        W, H = im.size
        box = (int(l*W), int(t*H), int(r*W), int(b*H))
        c = im.crop(box)
        out = img.rsplit(".",1)[0] + "_zoomcrop.png"
        c.save(out)
    return out

def ending_slide(prs, presenter, supervisor, pearl):
    s = blank(prs, DEEP_BLUE)
    rect(s, Inches(0), Inches(0), Inches(0.28), SH, fill=GOLD)
    tb, tf = textbox(s, Inches(0.9), Inches(2.1), Inches(11.6), Inches(1.4),
                     anchor=MSO_ANCHOR.MIDDLE)
    p = para(tf, first=True); set_run(p, "Thank You", 54, WHITE, bold=True)
    p = para(tf); set_run(p, "Questions & Discussion", 26, LIGHT_BLUE)
    # pearl
    box = rect(s, Inches(2.0), Inches(4.3), Inches(9.3), Inches(1.35), fill=MEDIUM_BLUE, round_=True)
    box.line.color.rgb = GOLD; box.line.width = Pt(1.25)
    tf = box.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    tf.margin_left=Inches(0.4); tf.margin_right=Inches(0.4)
    p = para(tf, first=True, align=PP_ALIGN.CENTER, line=1.1)
    set_run(p, "Take-home  ", 18, GOLD, bold=True)
    set_run(p, pearl, 18, WHITE, bold=True)
    tb, tf = textbox(s, Inches(0.9), Inches(6.5), Inches(11.6), Inches(0.6))
    p = para(tf, first=True, align=PP_ALIGN.CENTER)
    set_run(p, f"{presenter}    |    Supervisor: {supervisor}", 15, RGBColor(0x9F,0xB4,0xD1))
    return s

def add_slide_numbers(prs):
    n = len(prs.slides)
    for i, s in enumerate(prs.slides):
        dark = (i == 0) or (i == n-1)
        # detect spotlight (dark bg) -> use light text; simplest: check first shape bg
        tb, tf = textbox(s, Inches(11.9), Inches(7.0), Inches(1.25), Inches(0.4))
        p = para(tf, first=True, align=PP_ALIGN.RIGHT)
        col = RGBColor(0x8A,0xA4,0xC8) if dark else MUTED_GRAY
        set_run(p, f"{i+1} / {n}", 12, col)

def save(prs, path):
    add_slide_numbers(prs)
    prs.save(path)
    print("SAVED", path, "-", len(prs.slides), "slides")
