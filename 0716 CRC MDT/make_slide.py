#!/usr/bin/env python3
"""Colorectal Cancer MDT — single introduction slide (16:9, bilingual, de-identified)."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---- palette ----
NAVY   = RGBColor(0x0F, 0x2A, 0x4A)   # deep clinical blue
NAVY2  = RGBColor(0x1B, 0x3E, 0x66)
STEEL  = RGBColor(0x2E, 0x5C, 0x8A)
INK    = RGBColor(0x1F, 0x2A, 0x37)
GREY   = RGBColor(0x5B, 0x6B, 0x7B)
LIGHT  = RGBColor(0xF2, 0xF5, 0xF9)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
RED    = RGBColor(0xC0, 0x2A, 0x2A)
GOLD   = RGBColor(0xC8, 0x9B, 0x3C)

# specialty accent colors
RAD    = RGBColor(0x1E, 0x6F, 0x8E)   # radiology teal-blue
RAD2   = RGBColor(0x24, 0x82, 0xA6)
NUC    = RGBColor(0x7A, 0x3E, 0x8E)   # nuclear medicine purple

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height
slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank


def _no_line(shp):
    shp.line.fill.background()


def rect(x, y, w, h, color, line=None, shadow=False, round_=False):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if round_ else MSO_SHAPE.RECTANGLE,
        x, y, w, h)
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    if line is None:
        _no_line(shp)
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(1)
    shp.shadow.inherit = False
    return shp


def txt(x, y, w, h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
        space_after=2, line_spacing=1.0, wrap=True):
    """runs: list of paragraphs; each paragraph = list of (text, size, color, bold, italic)."""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        p.space_before = Pt(0)
        p.line_spacing = line_spacing
        for (t, sz, col, bold, ital) in para:
            r = p.add_run()
            r.text = t
            r.font.size = Pt(sz)
            r.font.color.rgb = col
            r.font.bold = bold
            r.font.italic = ital
            r.font.name = "Calibri"
    return tb


# ================= BACKGROUND =================
rect(0, 0, SW, SH, WHITE)

# ---- Header band ----
HDR_H = Inches(1.28)
rect(0, 0, SW, HDR_H, NAVY)
# thin gold accent line under header
rect(0, HDR_H, SW, Pt(3), GOLD)

# hospital / meeting tag
txt(Inches(0.55), Inches(0.16), Inches(9.5), Inches(0.35),
    [[("臺北榮民總醫院  Taipei Veterans General Hospital", 12, RGBColor(0xC9,0xD6,0xE6), False, False)]])
# title
txt(Inches(0.55), Inches(0.40), Inches(11.2), Inches(0.6),
    [[("大腸直腸癌 多專科團隊會議", 27, WHITE, True, False)]])
txt(Inches(0.57), Inches(0.90), Inches(11.2), Inches(0.35),
    [[("Colorectal Cancer Multidisciplinary Team (MDT) Conference", 14, RGBColor(0xB9,0xCB,0xE0), False, True)]])

# "引言 / Introduction" pill on the right
pill = rect(Inches(11.15), Inches(0.42), Inches(1.75), Inches(0.5), STEEL, round_=True)
txt(Inches(11.15), Inches(0.42), Inches(1.75), Inches(0.5),
    [[("引言 Introduction", 12.5, WHITE, True, False)]],
    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# ================= CASE SUMMARY STRIP =================
CS_Y = Inches(1.55)
CS_H = Inches(1.42)
rect(Inches(0.45), CS_Y, Inches(12.43), CS_H, LIGHT, round_=True)
# left accent bar
rect(Inches(0.45), CS_Y, Inches(0.14), CS_H, NAVY)

txt(Inches(0.75), CS_Y + Inches(0.10), Inches(6.0), Inches(0.35),
    [[("個案摘要  Case Summary", 13, NAVY, True, False)]])

# case facts — two columns
facts_l = [
    [("• 76 歲 男性 ", 12.5, INK, True, False), ("(76 y/o Male)", 11, GREY, False, True)],
    [("• 直腸癌 Rectal cancer, s/p ", 12.5, INK, False, False), ("LAR (2024/07/04)", 11.5, INK, True, False)],
    [("• 攝護腺癌 s/p prostatectomy (2010/01/15)", 11.5, INK, False, False)],
]
facts_r = [
    [("• PMH: s/p bilateral PCN；right hydronephrosis", 11.5, INK, False, False)],
    [("• 腫瘤標記 CA19-9 ", 12.5, INK, False, False), ("74.33 U/ml ↑", 12.5, RED, True, False),
     ("  (2026/04/20, normal <27)", 10.5, GREY, False, True)],
    [("• 影像 Imaging: Abd CT + Chest CT (2026/04/17)、Whole-body FDG PET/CT", 11.5, INK, False, False)],
]
txt(Inches(0.75), CS_Y + Inches(0.44), Inches(6.15), Inches(0.95), facts_l,
    space_after=3, line_spacing=1.0)
txt(Inches(6.95), CS_Y + Inches(0.44), Inches(5.85), Inches(0.95), facts_r,
    space_after=3, line_spacing=1.0)

# ================= REQUEST PANELS =================
PANEL_Y = Inches(3.28)
PANEL_H = Inches(3.75)
gap = Inches(0.30)
left0 = Inches(0.45)
total_w = Inches(12.43)
pw = Emu(int((total_w - 2 * gap) / 3))

section_title = txt(Inches(0.45), Inches(3.03), Inches(9.0), Inches(0.3),
    [[("本次討論重點 · Requests to Specialists", 13, NAVY, True, False)]])


def panel(idx, accent, accent2, dept_cn, dept_en, study, date, bullets, question):
    x = Emu(int(left0) + idx * (int(pw) + int(gap)))
    # card
    card = rect(x, PANEL_Y, pw, PANEL_H, WHITE, line=RGBColor(0xD8,0xE0,0xEA), round_=True)
    # header block
    hdr_h = Inches(0.86)
    rect(x, PANEL_Y, pw, hdr_h, accent, round_=True)
    # square off bottom of header by overlaying a thin rect
    rect(x, PANEL_Y + hdr_h - Inches(0.14), pw, Inches(0.14), accent)
    pad = Inches(0.22)
    inner_w = Emu(int(pw) - 2 * int(pad))
    txt(x + pad, PANEL_Y + Inches(0.12), inner_w, Inches(0.34),
        [[(dept_cn + "  ", 15, WHITE, True, False), (dept_en, 11, RGBColor(0xE7,0xEE,0xF6), False, True)]])
    txt(x + pad, PANEL_Y + Inches(0.48), inner_w, Inches(0.34),
        [[(study, 12, WHITE, True, False), ("   " + date, 10.5, RGBColor(0xDCE6F0 // 65536 and 0xDC or 0xDC, 0xE6, 0xF0), False, False)]])

    # bullets
    by = PANEL_Y + hdr_h + Inches(0.16)
    para = []
    for b in bullets:
        para.append([("▸ ", 10.5, accent2, True, False)] + b)
    txt(x + pad, by, inner_w, Inches(1.9), para, space_after=6, line_spacing=1.02)

    # question box at bottom
    qb_h = Inches(0.92)
    qb_y = PANEL_Y + PANEL_H - qb_h - Inches(0.16)
    qbg = rect(x + Inches(0.16), qb_y, Emu(int(pw) - 2 * int(Inches(0.16))), qb_h,
               LIGHT, round_=True)
    rect(x + Inches(0.16), qb_y, Inches(0.10), qb_h, accent)
    txt(x + Inches(0.36), qb_y + Inches(0.08), Emu(int(pw) - int(Inches(0.62))), qb_h,
        [[("請教問題  Question", 10, accent, True, False)],
         question],
        space_after=2, line_spacing=1.0)


# Panel 1 — Radiology Abdomen CT
panel(0, RAD, RAD2, "放射科", "Radiology", "Abdomen CT", "2026/04/17",
      [
        [("S/p LAR，anastomotic wire；pelvic fascia / perirectal 組織增厚", 10.5, INK, False, False)],
        [("Left renal pelvis (PCN) 旁 ", 10.5, INK, False, False),
         ("fat stranding / soft tissue", 10.5, RED, True, False),
         ("，nature TBD", 10.5, INK, False, False)],
        [("Right ", 10.5, INK, False, False),
         ("hydronephrosis", 10.5, RED, True, False),
         ("，obstruction 於 right mid-ureter，no stone", 10.5, INK, False, False)],
      ],
      [("局部復發 vs. 良性？輸尿管阻塞原因？", 11, INK, True, False)])

# Panel 2 — Radiology Chest CT
panel(1, RAD, RAD2, "放射科", "Radiology", "Chest CT", "2026/04/17",
      [
        [("Ill-defined ", 10.5, INK, False, False),
         ("GGOs", 10.5, RED, True, False),
         (" RLL / LLL，inflammatory first", 10.5, INK, False, False)],
        [("Solid nodules ", 10.5, INK, False, False),
         ("<3 mm", 10.5, INK, True, False),
         (" (RLL, RUL)，suggest f/u", 10.5, INK, False, False)],
        [("Borderline ", 10.5, INK, False, False),
         ("lymph nodes", 10.5, RED, True, False),
         ("：mediastinum、right hilum、bil. supraclavicular", 10.5, INK, False, False)],
      ],
      [("肺部 / 淋巴結轉移可能？", 11, INK, True, False)])

# Panel 3 — Nuclear Medicine PET
panel(2, NUC, RGBColor(0x9A,0x5C,0xB0), "核醫科", "Nuclear Med.", "FDG PET/CT", "corr. 2026/04/17",
      [
        [("Small ", 10.5, INK, False, False),
         ("hypermetabolic nodes", 10.5, RED, True, False),
         ("：R supraclavicular / infraclavicular / paratracheal / prevascular", 10.5, INK, False, False)],
        [("Omentum / ant. abd. wall ", 10.5, INK, False, False),
         ("hypermetabolic nodule", 10.5, RED, True, False),
         ("，DDx seeding tumor vs. granuloma", 10.5, INK, False, False)],
        [("DDx：nodal metastases vs. reactive nodes", 10.5, INK, False, False)],
      ],
      [("遠端轉移 / 腹膜腔散播？", 11, INK, True, False)])

# ================= FOOTER =================
txt(Inches(0.45), Inches(7.16), Inches(9.0), Inches(0.3),
    [[("報告者 Presenter: PGY2 趙毅 (Chao Yi)   |   影像判讀請放射科、核醫科協助", 10, GREY, False, False)]])
txt(Inches(11.5), Inches(7.16), Inches(1.4), Inches(0.3),
    [[("1 / 1", 11, GREY, False, False)]], align=PP_ALIGN.RIGHT)

out = "/home/user/Journal-presentation/0716 CRC MDT/CRC_MDT_intro.pptx"
prs.save(out)
print("saved", out)
