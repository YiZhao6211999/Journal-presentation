#!/usr/bin/env python3
"""Colorectal Cancer MDT Conference — one-page introduction slide (16:9, landscape).

Backbone = imaging reports transcribed from the source Google Doc:
  - Abdominal CT (Radiology, 2026/04/17)
  - Chest CT     (Radiology, 2026/04/17)
  - Whole-Body FDG PET/CT (Nuclear Medicine, 2026/07/01)
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---- palette -------------------------------------------------------------
NAVY      = RGBColor(0x0F, 0x2A, 0x4A)   # title bar
BANNER_BG = RGBColor(0xEC, 0xF1, 0xF7)   # patient banner
RAD_BLUE  = RGBColor(0x1B, 0x5E, 0x9E)   # radiology headers
NUC_TEAL  = RGBColor(0x0E, 0x7C, 0x6B)   # nuclear medicine header
CARD_BG   = RGBColor(0xFF, 0xFF, 0xFF)
CARD_LINE = RGBColor(0xD5, 0xDD, 0xE6)
CONCL_BG  = RGBColor(0xFB, 0xF3, 0xE0)   # conclusion strip
CONCL_LN  = RGBColor(0xE3, 0xB9, 0x6B)
FOCUS_BG  = RGBColor(0x0F, 0x2A, 0x4A)
INK       = RGBColor(0x22, 0x2B, 0x35)
MUTE      = RGBColor(0x5C, 0x6A, 0x7A)
RED       = RGBColor(0xC0, 0x2A, 0x2A)   # attention / positive findings
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)

FONT = "Calibri"

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
slide = prs.slides.add_slide(prs.slide_layouts[6])   # blank
SW, SH = prs.slide_width, prs.slide_height


def _set_fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color


def _no_line(shape):
    shape.line.fill.background()


def rect(x, y, w, h, fill=None, line=None, line_w=0.75, rounded=False, radius=0.06):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        x, y, w, h)
    if rounded:
        try:
            shp.adjustments[0] = radius
        except Exception:
            pass
    if fill is None:
        shp.fill.background()
    else:
        _set_fill(shp, fill)
    if line is None:
        _no_line(shp)
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_w)
    shp.shadow.inherit = False
    return shp


def textbox(x, y, w, h, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    return tb, tf


def run(p, text, size, color=INK, bold=False, italic=False, font=FONT):
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    r.font.name = font
    # make CJK glyphs use the same face
    rPr = r._r.get_or_add_rPr()
    ea = rPr.find(qn('a:ea'))
    if ea is None:
        ea = rPr.makeelement(qn('a:ea'), {})
        rPr.append(ea)
    ea.set('typeface', font)
    return r


# ---- 1. Title bar --------------------------------------------------------
rect(0, 0, SW, Inches(0.92), fill=NAVY)
# accent strip
rect(0, Inches(0.92), SW, Inches(0.05), fill=RGBColor(0xE3, 0xB9, 0x6B))
tb, tf = textbox(Inches(0.4), Inches(0.10), Inches(9.6), Inches(0.75),
                 anchor=MSO_ANCHOR.MIDDLE)
p = tf.paragraphs[0]
run(p, "Colorectal Cancer Multidisciplinary Team Conference", 25, WHITE, bold=True)
p2 = tf.add_paragraph()
run(p2, "Case introduction · Imaging & Nuclear Medicine review", 12,
    RGBColor(0xBF, 0xD2, 0xE6))

# date badge (top-right)
tb, tf = textbox(Inches(10.1), Inches(0.10), Inches(2.85), Inches(0.75),
                 anchor=MSO_ANCHOR.MIDDLE)
tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
run(tf.paragraphs[0], "Taipei Veterans General Hospital", 11, WHITE, bold=True)
p = tf.add_paragraph(); p.alignment = PP_ALIGN.RIGHT
run(p, "MDT conference · 2026/07/16", 10, RGBColor(0xBF, 0xD2, 0xE6))

# ---- 2. Patient banner ---------------------------------------------------
by = Inches(1.06)
bh = Inches(0.62)
rect(Inches(0.3), by, SW - Inches(0.6), bh, fill=BANNER_BG,
     line=CARD_LINE, line_w=1.0, rounded=True, radius=0.18)

tb, tf = textbox(Inches(0.5), by, SW - Inches(1.0), bh, anchor=MSO_ANCHOR.MIDDLE)
p = tf.paragraphs[0]
run(p, "Wu, Cheng-Han  吳承翰", 16, NAVY, bold=True)
run(p, "      Chart No. ", 12, MUTE, bold=True)
run(p, "3706695-8", 13, INK, bold=True)
run(p, "      Age/Sex ", 12, MUTE, bold=True)
run(p, "76 y/o, Male", 13, INK, bold=True)
run(p, "      Dx ", 12, MUTE, bold=True)
run(p, "Rectal cancer, s/p LAR (2024/07/04)", 13, INK, bold=True)
run(p, "  ·  Prostate cancer, s/p prostatectomy (2010)", 11, MUTE)

# ---- 3. Three imaging columns -------------------------------------------
COL_TOP = Inches(1.92)
COL_BOT = Inches(6.62)
COL_H   = COL_BOT - COL_TOP
MARGIN  = Inches(0.3)
GAP     = Inches(0.18)
COL_W   = int((SW - 2 * MARGIN - 2 * GAP) / 3)

HEADER_H = Inches(0.66)


def column(idx, x, tag, tag_color, title, meta, findings, conclusion):
    # card outline
    rect(x, COL_TOP, COL_W, COL_H, fill=CARD_BG, line=CARD_LINE,
         line_w=1.0, rounded=True, radius=0.035)
    # header band
    hdr = rect(x, COL_TOP, COL_W, HEADER_H, fill=tag_color,
               rounded=True, radius=0.035)
    tb, tf = textbox(x + Inches(0.14), COL_TOP + Inches(0.02),
                     COL_W - Inches(0.28), HEADER_H, anchor=MSO_ANCHOR.MIDDLE)
    p = tf.paragraphs[0]
    run(p, f"{tag}  ", 12, RGBColor(0xFF, 0xE9, 0xB0), bold=True)
    run(p, title, 14.5, WHITE, bold=True)
    p2 = tf.add_paragraph()
    run(p2, meta, 9.5, RGBColor(0xDD, 0xE9, 0xF2))

    # findings body
    body_top = COL_TOP + HEADER_H + Inches(0.08)
    body_h = COL_H - HEADER_H - Inches(0.86)
    tb, tf = textbox(x + Inches(0.12), body_top, COL_W - Inches(0.24), body_h)
    first = True
    for txt, flag in findings:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(3)
        p.line_spacing = 0.98
        run(p, "▪ ", 9, tag_color, bold=True)
        # split highlighted DDx / attention segments
        run(p, txt, 9.5, INK)
        if flag:
            run(p, "  " + flag, 9, RED, bold=True)

    # conclusion strip
    cs_h = Inches(0.72)
    cs_y = COL_BOT - cs_h - Inches(0.06)
    rect(x + Inches(0.1), cs_y, COL_W - Inches(0.2), cs_h, fill=CONCL_BG,
         line=CONCL_LN, line_w=0.75, rounded=True, radius=0.09)
    tb, tf = textbox(x + Inches(0.2), cs_y, COL_W - Inches(0.4), cs_h,
                     anchor=MSO_ANCHOR.MIDDLE)
    p = tf.paragraphs[0]
    run(p, "IMPRESSION  ", 8.5, RGBColor(0xB1, 0x7A, 0x1E), bold=True)
    p2 = tf.add_paragraph(); p2.line_spacing = 0.98
    run(p2, conclusion, 9.5, INK, bold=True)


x0 = MARGIN
x1 = MARGIN + COL_W + GAP
x2 = MARGIN + 2 * (COL_W + GAP)

# --- Column 1: Abdominal CT ---
abd_findings = [
    ("S/p LAR — surgical wire at anastomosis; pelvic fascia & perirectal thickening", "no interval change"),
    ("S/p bilateral percutaneous nephrostomy (PCN)", ""),
    ("Fat stranding / soft tissue around left PCN, left renal pelvis (3/31)", "⚠ nature TBD"),
    ("Right hydronephrosis — obstruction at right mid-ureter, no stone", "⚠ cause TBD"),
    ("Diffuse bladder wall thickening + internal air — DDx cystitis", ""),
    ("Left adrenal nodule 1.3 cm (stable); bilateral renal & hepatic cysts", ""),
    ("Aortoiliac atherosclerosis; spondylosis, scoliosis", ""),
]
column(1, x0, "①", RAD_BLUE, "Abdominal CT",
       "Radiology · 2026/04/17 · CT urography ± IV contrast · vs 2025/09/16",
       abd_findings,
       "Rectal cancer post-Tx. Left-PCN soft tissue & right hydronephrosis — further evaluation.")

# --- Column 2: Chest CT ---
chest_findings = [
    ("Ill-defined ground-glass opacities in RLL & LLL", "inflammatory first"),
    ("Solid nodules <3 mm in RLL / RUL (stable)", "f/u"),
    ("Calcification in RLL", ""),
    ("Small–borderline nodes at mediastinum & right hilum (stable)", "⚠ TBD"),
    ("Small–borderline nodes at bilateral supraclavicular fossa", "⚠ significance unknown"),
    ("Hypodense left thyroid nodule — sonography correlation", ""),
    ("Spondylosis, scoliosis", ""),
]
column(2, x1, "②", RAD_BLUE, "Chest CT",
       "Radiology · 2026/04/17 · post-contrast · vs 2025/04/12",
       chest_findings,
       "GGOs — inflammatory. Supraclavicular & mediastinal nodes of unknown significance — correlate & f/u.")

# --- Column 3: PET ---
pet_findings = [
    ("F-18 FDG 7.02 mCi · glucose 124 · correlated w/ 2026/04/17 CTs", ""),
    ("Nodes: R supraclavicular, R infraclavicular, R upper paratracheal, R prevascular", "⚠ DDx mets vs reactive"),
    ("Borderline nodes: bilat. interlobar, subcarina, precarina, AP window, paratracheal", "DDx reactive vs mets"),
    ("Hypermetabolic nodule at omentum / anterior abd. wall (1251/248)", "⚠ DDx seeding tumor vs granuloma"),
    ("Calcified granuloma over RLL", ""),
    ("No other hypermetabolic lesion in whole body", ""),
]
column(3, x2, "③", NUC_TEAL, "Whole-Body FDG PET/CT",
       "Nuclear Medicine · 2026/07/01 · GE Discovery MI Gen 2",
       pet_findings,
       "Right neck / thoracic nodes & omental nodule — DDx nodal / peritoneal metastases vs reactive/granuloma.")

# CA19-9 chip over PET column header-right
chip_w, chip_h = Inches(1.55), Inches(0.4)
chip_x = x2 + COL_W - chip_w - Inches(0.12)
chip_y = COL_TOP + HEADER_H + Inches(0.0)
# (kept inside body; skip to avoid overlap)

# ---- 4. Focus / lab bar --------------------------------------------------
fb_y = Inches(6.74)
fb_h = Inches(0.52)
rect(MARGIN, fb_y, SW - 2 * MARGIN, fb_h, fill=FOCUS_BG, rounded=True, radius=0.14)
tb, tf = textbox(MARGIN + Inches(0.2), fb_y, SW - 2 * MARGIN - Inches(2.2), fb_h,
                 anchor=MSO_ANCHOR.MIDDLE)
p = tf.paragraphs[0]
run(p, "FOCUS FOR DISCUSSION   ", 10, RGBColor(0xE3, 0xB9, 0x6B), bold=True)
run(p, "Right neck / mediastinal nodes & omental nodule — reactive vs metastatic recurrence?  "
       "Right hydronephrosis — benign vs malignant obstruction?", 11, WHITE, bold=True)

# CA19-9 tumor marker (right of focus bar)
tb, tf = textbox(SW - MARGIN - Inches(2.15), fb_y, Inches(2.0), fb_h,
                 anchor=MSO_ANCHOR.MIDDLE)
tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
p = tf.paragraphs[0]
run(p, "CA 19-9  ", 10, RGBColor(0xBF, 0xD2, 0xE6), bold=True)
run(p, "74.33", 13, RGBColor(0xFF, 0xC5, 0xC5), bold=True)
run(p, " U/mL ↑", 9, RGBColor(0xFF, 0xC5, 0xC5), bold=True)
p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.RIGHT
run(p2, "(normal <27 · 2026/04/20)", 8, RGBColor(0xBF, 0xD2, 0xE6))

# ---- 5. Page number ------------------------------------------------------
tb, tf = textbox(SW - Inches(1.2), SH - Inches(0.34), Inches(1.0), Inches(0.28))
tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
run(tf.paragraphs[0], "1 / 1", 9, MUTE)

out = "/home/user/Journal-presentation/0716 CRC MDT/CRC_MDT_intro.pptx"
prs.save(out)
print("saved:", out)
