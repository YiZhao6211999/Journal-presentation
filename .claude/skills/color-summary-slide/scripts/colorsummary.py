"""
colorsummary.py — Reusable helpers for "color-coded summary slides".

A small design-system on top of python-pptx that reproduces the look used for
clinical diagnostic-process summaries: a navy header bar, a colour legend that
maps colours to *information types*, step-card timelines with arrows, key-value
data panels with flag chips, stacked interpretation cards, a navy takeaway bar,
and an image panel with annotations.

Core idea — COLOUR ENCODES MEANING, not decoration. Every card / chip / run is
tagged with a semantic *type* key (see TYPES); the module resolves it to a
consistent accent + background pair so a whole deck reads as one system.

Usage (16:9):

    from colorsummary import Deck

    deck = Deck()
    s = deck.header("Diagnostic Process ①", "one-line context", page="1 / 3")
    deck.legend(s, ["clinical", "imaging", "csf", "infection", "tumor"])
    deck.banner(s, 0.5, 1.66, 12.33, 0.72, "clinical",
                [[("06/30 Trigger  ", 15, True, "clinical"),
                  ("acute consciousness change", 14, False, "dark")]])
    deck.timeline(s, [
        {"tag": "07/01", "title": "Brain CT", "type": "imaging",
         "lines": [("Arachnoid cyst only", 13.5, True, "dark")]},
        ...
    ], top=2.62)
    deck.takeaway(s, [[("Key shift  ", 15, True, "sub"),
                       ("...", 14, False, "white")]])
    deck.save("out.pptx")

Rich text format used everywhere:
    runs = [ line, line, ... ]           # a paragraph per line
    line = (text, size, bold, colour)    # a single-run line, OR
    line = [ (text, size, bold, colour), (text, size, bold, colour), ... ]
    colour = an RGBColor, or a string key into COLORS / TYPES accent.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# --------------------------------------------------------------------------
# Palette
# --------------------------------------------------------------------------
COLORS = {
    "navy":  RGBColor(0x1B, 0x2A, 0x4A),   # structure / diagnosis / takeaway
    "white": RGBColor(0xFF, 0xFF, 0xFF),
    "dark":  RGBColor(0x20, 0x27, 0x33),
    "grey":  RGBColor(0x5B, 0x62, 0x6E),
    "sub":   RGBColor(0xCF, 0xDD, 0xEC),   # light text on navy
    "mint":  RGBColor(0x8F, 0xD9, 0xB0),   # highlight on navy
    "light": RGBColor(0xF4, 0xF7, 0xFA),
}

# Semantic information TYPES -> (accent, tint background).
# Rename / extend these per domain; keep the mapping stable within a deck.
TYPES = {
    "clinical":  (RGBColor(0xC8, 0x7A, 0x1A), RGBColor(0xFB, 0xF3, 0xE4)),  # amber
    "imaging":   (RGBColor(0x1F, 0x6F, 0xB2), RGBColor(0xE9, 0xF1, 0xF9)),  # blue
    "csf":       (RGBColor(0x6D, 0x3B, 0x9E), RGBColor(0xF2, 0xEC, 0xFA)),  # purple (lab/fluid)
    "lab":       (RGBColor(0x6D, 0x3B, 0x9E), RGBColor(0xF2, 0xEC, 0xFA)),  # alias of csf
    "infection": (RGBColor(0xB5, 0x2A, 0x2A), RGBColor(0xFB, 0xEC, 0xEC)),  # red / negative / danger
    "danger":    (RGBColor(0xB5, 0x2A, 0x2A), RGBColor(0xFB, 0xEC, 0xEC)),  # alias
    "tumor":     (RGBColor(0x1E, 0x7A, 0x4B), RGBColor(0xE7, 0xF4, 0xEC)),  # green / positive
    "good":      (RGBColor(0x1E, 0x7A, 0x4B), RGBColor(0xE7, 0xF4, 0xEC)),  # alias
    "diagnosis": (RGBColor(0x1B, 0x2A, 0x4A), RGBColor(0xE7, 0xEC, 0xF3)),  # navy
}

# Human labels shown in the legend (override by passing (key,label) tuples).
LEGEND_LABELS = {
    "clinical": "Clinical", "imaging": "Imaging", "csf": "CSF", "lab": "Lab",
    "infection": "Infection–neg", "danger": "Alert",
    "tumor": "Tumor/positive", "good": "Normal", "diagnosis": "Diagnosis",
}


def accent(t):
    """Accent colour for a type key (or pass through an RGBColor)."""
    if isinstance(t, RGBColor):
        return t
    if t in TYPES:
        return TYPES[t][0]
    return COLORS.get(t, COLORS["dark"])


def tint(t):
    """Background tint for a type key (or pass through an RGBColor)."""
    if isinstance(t, RGBColor):
        return t
    if t in TYPES:
        return TYPES[t][1]
    return COLORS.get(t, COLORS["light"])


def _col(c):
    """Resolve a colour token used inside rich-text runs."""
    if isinstance(c, RGBColor):
        return c
    if c in COLORS:
        return COLORS[c]
    if c in TYPES:
        return TYPES[c][0]
    return COLORS["dark"]


# --------------------------------------------------------------------------
# Low-level primitives
# --------------------------------------------------------------------------
def box(slide, x, y, w, h, fill=None, line=None, lw=1.2,
        shape=MSO_SHAPE.RECTANGLE, radius=None):
    sp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = fill if isinstance(fill, RGBColor) else _col(fill)
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line if isinstance(line, RGBColor) else _col(line)
        sp.line.width = Pt(lw)
    sp.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            sp.adjustments[0] = radius
        except Exception:
            pass
    return sp


def text(slide, x, y, w, h, runs, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, space=2):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = Pt(3); tf.margin_right = Pt(3)
    tf.margin_top = Pt(1); tf.margin_bottom = Pt(1)
    first = True
    for line in runs:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align; p.space_after = Pt(space); p.space_before = Pt(0)
        segs = line if isinstance(line, list) else [line]
        for (t, sz, b, c) in segs:
            r = p.add_run(); r.text = t
            r.font.size = Pt(sz); r.font.bold = b
            r.font.color.rgb = _col(c); r.font.name = "Calibri"
    return tb


def chip(slide, x, y, w, h, label, fill, tcolor="white", size=12, bold=True):
    sp = box(slide, x, y, w, h, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    tf = sp.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Pt(5); tf.margin_right = Pt(5)
    tf.margin_top = Pt(1); tf.margin_bottom = Pt(1)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label; r.font.size = Pt(size); r.font.bold = bold
    r.font.color.rgb = _col(tcolor); r.font.name = "Calibri"
    return sp


def arrow(slide, x, y, w, color, h=0.30):
    sp = box(slide, x, y, w, 0.0, shape=MSO_SHAPE.RIGHT_ARROW)
    sp.height = Inches(h)
    sp.fill.solid(); sp.fill.fore_color.rgb = accent(color)
    sp.line.fill.background()
    return sp


# --------------------------------------------------------------------------
# Deck / high-level components
# --------------------------------------------------------------------------
class Deck:
    def __init__(self, width=13.333, height=7.5, header_color="navy",
                 accent_bar="imaging"):
        self.prs = Presentation()
        self.prs.slide_width = Inches(width)
        self.prs.slide_height = Inches(height)
        self.W, self.H = width, height
        self.blank = self.prs.slide_layouts[6]
        self.header_color = header_color
        self.accent_bar = accent_bar

    # -- header ------------------------------------------------------------
    def header(self, title, sub="", page="", title_size=27):
        s = self.prs.slides.add_slide(self.blank)
        box(s, 0, 0, self.W, self.H, fill="white")
        box(s, 0, 0, self.W, 1.05, fill=self.header_color)
        box(s, 0, 1.05, self.W, 0.08, fill=accent(self.accent_bar))
        text(s, 0.5, 0.10, self.W - 1.0, 0.55,
             [[(title, title_size, True, "white")]], anchor=MSO_ANCHOR.MIDDLE)
        if sub:
            text(s, 0.52, 0.66, self.W - 1.0, 0.32, [[(sub, 13.5, False, "sub")]])
        if page:
            text(s, self.W - 1.0, self.H - 0.38, 0.8, 0.3,
                 [[(page, 12, False, "grey")]], align=PP_ALIGN.RIGHT)
        return s

    # -- id_header (conference / tumor-board intro) ------------------------
    def id_header(self, name, demo="", diagnosis="", chart="", page="",
                  accent_key="imaging", id_size=21, dx_size=15):
        """Two-line patient-identifier header for a conference / tumor-board
        *intro* slide. Line 1 = masked name · demographics · chart #; line 2 =
        the full diagnosis. `name` MUST already be de-identified — mask the
        middle character(s), e.g. "王O明" — and only use a real chart number
        for an internal conference where local convention allows it (never for
        anything that leaves the hospital). Returns the slide.
        """
        s = self.prs.slides.add_slide(self.blank)
        box(s, 0, 0, self.W, self.H, fill="white")
        box(s, 0, 0, self.W, 1.30, fill=self.header_color)
        box(s, 0, 1.30, self.W, 0.08, fill=accent(accent_key))
        idline = name
        if demo:
            idline += "    ·    " + demo
        if chart:
            idline += "    ·    " + chart
        text(s, 0.5, 0.12, self.W - 1.0, 0.5, [[(idline, id_size, True, "white")]],
             anchor=MSO_ANCHOR.MIDDLE)
        if diagnosis:
            text(s, 0.5, 0.68, self.W - 1.0, 0.48,
                 [[(diagnosis, dx_size, True, "sub")]], anchor=MSO_ANCHOR.MIDDLE)
        if page:
            text(s, self.W - 1.0, self.H - 0.36, 0.8, 0.3,
                 [[(page, 12, False, "grey")]], align=PP_ALIGN.RIGHT)
        return s

    # -- question banner (framed decision / ask) ---------------------------
    def question(self, s, lead, body, x=0.5, y=1.86, w=None, h=0.54,
                 kind="diagnosis"):
        """Framed one-line decision question — the "subtitle" of a conference
        intro slide (e.g. "Surgical resection vs neoadjuvant first?"). `lead`
        is the bold clause, `body` the rest."""
        w = w if w is not None else (self.W - 1.0)
        self.banner(s, x, y, w, h, kind,
                    [[(lead, 15, True, kind), (body, 12.5, False, "dark")]])

    # -- legend (colour -> information type) -------------------------------
    def legend(self, s, keys, x=0.5, y=1.22):
        cx = x
        for k in keys:
            if isinstance(k, tuple):
                key, lab = k
            else:
                key, lab = k, LEGEND_LABELS.get(k, k.title())
            box(s, cx, y + 0.06, 0.22, 0.22, fill=accent(key), shape=MSO_SHAPE.OVAL)
            text(s, cx + 0.26, y, 2.2, 0.34, [[(lab, 11.5, True, "dark")]],
                 anchor=MSO_ANCHOR.MIDDLE)
            cx += 0.30 + 0.02 + 0.098 * len(lab) + 0.16

    # -- banner (single accented strip) ------------------------------------
    def banner(self, s, x, y, w, h, kind, runs, radius=0.10):
        box(s, x, y, w, h, fill=tint(kind), line=accent(kind), lw=1.3,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=radius)
        text(s, x + 0.22, y + 0.04, w - 0.4, h - 0.08, runs,
             anchor=MSO_ANCHOR.MIDDLE, space=2)

    # -- timeline of step cards with arrows --------------------------------
    def timeline(self, s, steps, x=0.5, top=2.62, width=None, height=3.30,
                 gap=0.30):
        width = width if width is not None else (self.W - 1.0)
        n = len(steps)
        cw = (width - (n - 1) * gap) / n
        for i, st in enumerate(steps):
            acc = accent(st["type"]); bg = tint(st["type"])
            xx = x + i * (cw + gap)
            box(s, xx, top, cw, height, fill=bg, line=acc, lw=1.3,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
            box(s, xx, top, cw, 0.52, fill=acc, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10)
            box(s, xx, top + 0.33, cw, 0.19, fill=acc)
            text(s, xx, top + 0.02, cw, 0.52, [[(st["tag"], 15, True, "white")]],
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            text(s, xx + 0.1, top + 0.60, cw - 0.2, 0.5,
                 [[(st["title"], 14, True, acc)]], align=PP_ALIGN.CENTER)
            text(s, xx + 0.16, top + 1.20, cw - 0.30, height - 1.3,
                 [[seg] for seg in st["lines"]], space=5)
            if i < n - 1:
                arrow(s, xx + cw + 0.02, top + height / 2 - 0.15, gap - 0.04, acc)

    # -- milestones (vertical dated list, e.g. hospital course) ------------
    def milestones(self, s, x, y, w, h, title, kind, rows, foot=None,
                   date_size=12.5, body_size=11.5):
        """Vertical dated milestone card — the "住院大事記 / hospital course"
        block, and a compact alternative to `timeline` when there are more
        events than fit horizontally. `rows`: list of (date, text). Optional
        `foot`: (label, text) rendered as a small grey footer line (e.g.
        molecular / tumor markers)."""
        body = []
        for d, t in rows:
            body.append([(d + "  ", date_size, True, kind),
                         (t, body_size, False, "dark")])
        if foot:
            body.append([(foot[0] + "  ", body_size, True, "grey"),
                         (foot[1], body_size - 0.5, False, "grey")])
        self.card(s, x, y, w, h, kind, title, body)

    # -- key-value data panel with flag chips ------------------------------
    def kv_panel(self, s, x, y, w, h, title, kind, rows,
                 key_w=2.65, val_w=1.75, flag_w=1.12):
        """rows: list of (key, value, flag, flag_type). flag/flag_type may be ''."""
        acc = accent(kind)
        box(s, x, y, w, h, fill=tint(kind), line=acc, lw=1.4,
            shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
        chip(s, x + 0.22, y + 0.20, min(w - 0.44, 4.2), 0.44, title, acc, size=14)
        ry = y + 0.80
        rh = max(0.36, (h - 0.95) / max(len(rows), 1))
        for i, row in enumerate(rows):
            k, v, flag, ft = (row + ("", "", ""))[:4]
            yy = ry + i * rh
            if i % 2 == 0:
                box(s, x + 0.18, yy, w - 0.36, rh - 0.06, fill="white")
            text(s, x + 0.30, yy, key_w, rh, [[(k, 13.5, False, "dark")]],
                 anchor=MSO_ANCHOR.MIDDLE)
            text(s, x + 0.30 + key_w, yy, val_w, rh, [[(v, 14, True, acc)]],
                 anchor=MSO_ANCHOR.MIDDLE)
            if flag:
                chip(s, x + 0.30 + key_w + val_w + 0.05, yy + 0.04,
                     flag_w, rh - 0.14, flag, accent(ft or kind), size=11)

    # -- stacked interpretation cards --------------------------------------
    def card(self, s, x, y, w, h, kind, title, body_runs, title_w=None,
             solid=False):
        """One interpretation card. solid=True -> filled accent (e.g. diagnosis)."""
        if solid:
            box(s, x, y, w, h, fill=accent(kind), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
            if title:
                text(s, x + 0.28, y + 0.12, w - 0.55, 0.4, [[(title, 15, True, "sub")]])
            text(s, x + 0.28, y + (0.55 if title else 0.15), w - 0.55, h - 0.6,
                 body_runs, space=3)
        else:
            acc = accent(kind)
            box(s, x, y, w, h, fill=tint(kind), line=acc, lw=1.3,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
            if title:
                chip(s, x + 0.20, y + 0.14, title_w or min(w - 0.4, 4.9), 0.42,
                     title, acc, size=13.5)
            text(s, x + 0.28, y + (0.66 if title else 0.14), w - 0.55, h - 0.7,
                 body_runs, space=3)

    # -- navy takeaway bar -------------------------------------------------
    def takeaway(self, s, runs, x=0.5, y=6.15, w=None, h=0.72):
        w = w if w is not None else (self.W - 1.0)
        box(s, x, y, w, h, fill="navy", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10)
        text(s, x + 0.25, y + 0.04, w - 0.5, h - 0.08, runs,
             anchor=MSO_ANCHOR.MIDDLE, space=2)

    # -- image panel (de-identified image + annotations) -------------------
    def image(self, s, img_path, x=0.5, y=1.35, height=5.35, border="imaging",
              caption=""):
        pic = s.shapes.add_picture(img_path, Inches(x), Inches(y), height=Inches(height))
        w = pic.width / 914400.0
        box(s, x, y, w, height, line=border, lw=1.5)
        if caption:
            text(s, x, y + height + 0.05, w, 0.32, [[(caption, 11.5, False, "grey")]],
                 align=PP_ALIGN.CENTER)
        return x + w  # right edge, for placing annotations

    def save(self, path):
        self.prs.save(path)
        return path
