#!/usr/bin/env python3
"""Build the Leptomeningeal Carcinomatosis in CRC journal-reading PPTX."""
import os, sys
sys.path.insert(0, os.path.abspath("../.claude/skills/journal-reading/scripts"))
from PIL import Image
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import generate_aesthetic_pptx as A
from generate_aesthetic_pptx import (
    RGBColor, WHITE, DEEP_BLUE, MEDIUM_BLUE, DARK_TEXT, ACCENT_RED,
    SUCCESS_GREEN, MUTED_GRAY, LIGHT_BG, set_run,
)

FIG = "figures"
EMU = 914400
def emu(inch): return int(inch * EMU)

def fit(path, box_l, box_t, box_w, box_h):
    """Return (l,t,w,h) inches fitting image aspect within box, centered."""
    iw, ih = Image.open(path).size
    ar = iw / ih; bar = box_w / box_h
    if ar > bar:
        w = box_w; h = box_w / ar
    else:
        h = box_h; w = box_h * ar
    l = box_l + (box_w - w) / 2
    t = box_t + (box_h - h) / 2
    return l, t, w, h

# ─────────────────────────────────────────────────────────────
def title_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    A._set_slide_bg(slide, DEEP_BLUE)
    A._add_shape_with_fill(slide, 0, 0, A.SLIDE_W, Inches(0.10), MEDIUM_BLUE)
    # top label
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(11.7), Inches(0.4))
    set_run(tb.text_frame.paragraphs[0], "Journal Reading  ·  Original Study",
            Pt(18), RGBColor(0x9F, 0xC5, 0xE8), bold=True)
    # white card holding the title screenshot
    l, t, w, h = fit(f"{FIG}/title_header.png", 0.9, 1.15, 11.5, 2.9)
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                  Inches(l-0.25), Inches(t-0.22), Inches(w+0.5), Inches(h+0.44))
    card.fill.solid(); card.fill.fore_color.rgb = WHITE; card.line.fill.background()
    slide.shapes.add_picture(f"{FIG}/title_header.png", Inches(l), Inches(t), width=Inches(w))
    # journal citation
    tb2 = slide.shapes.add_textbox(Inches(0.8), Inches(4.45), Inches(11.7), Inches(0.5))
    set_run(tb2.text_frame.paragraphs[0],
            "Taylor G, et al.  Clinical Colorectal Cancer  2018;17(2):e183–e187",
            Pt(17), RGBColor(0xCC, 0xDD, 0xEE), bold=False)
    # study tags
    tags = ["Retrospective case series", "n = 9", "Mayo Clinic, 2000–2014", "Level of Evidence: IV"]
    x = 0.8
    for tg in tags:
        tw = 0.28 + 0.115 * len(tg)
        b = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(5.05), Inches(tw), Inches(0.46))
        b.fill.solid(); b.fill.fore_color.rgb = RGBColor(0x14, 0x50, 0x88); b.line.color.rgb = MEDIUM_BLUE
        tf = b.text_frame; tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        set_run(p, tg, Pt(13), WHITE, bold=True)
        x += tw + 0.25
    # divider + presenter
    A._add_shape_with_fill(slide, Inches(0.8), Inches(5.95), Inches(11.7), Inches(0.02), RGBColor(0x40, 0x60, 0x90))
    tb3 = slide.shapes.add_textbox(Inches(0.8), Inches(6.15), Inches(11.7), Inches(1.0))
    tf3 = tb3.text_frame; tf3.word_wrap = True
    p = tf3.paragraphs[0]
    set_run(p, "Presenter: PGY2 趙毅", Pt(18), WHITE, bold=True)
    set_run(p, "        Supervisor: VS 藍苑慈", Pt(18), RGBColor(0xCC, 0xDD, 0xEE), bold=False)
    p2 = tf3.add_paragraph()
    set_run(p2, "Morning Conference  ·  2026-07-15", Pt(14), RGBColor(0x9F, 0xB5, 0xCC), bold=False)
    return slide

def image_slide(prs, title, img, caption):
    slide = A.add_content_slide(prs, title)
    l, t, w, h = fit(f"{FIG}/{img}", 0.5, 1.35, 12.4, 5.15)
    # subtle frame
    fr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(l-0.05), Inches(t-0.05), Inches(w+0.1), Inches(h+0.1))
    fr.fill.solid(); fr.fill.fore_color.rgb = WHITE; fr.line.color.rgb = RGBColor(0xCF, 0xD8, 0xDF); fr.line.width = Pt(1)
    slide.shapes.add_picture(f"{FIG}/{img}", Inches(l), Inches(t), width=Inches(w))
    A.add_caption(slide, caption, left=Inches(0.5), top=Inches(6.62), width=Inches(12.3))
    return slide

def spotlight_slide(prs, title, dim_img, zoom_img, zoom_cap, exp_title, bullets, keyline):
    """Table becomes faint background; a bright close-up frame + explanation card."""
    slide = A.add_content_slide(prs, title)
    # faint full-table backdrop
    dl, dt, dw, dh = fit(f"{FIG}/{dim_img}", 0.5, 1.3, 12.4, 5.55)
    slide.shapes.add_picture(f"{FIG}/{dim_img}", Inches(dl), Inches(dt), width=Inches(dw))
    # bright close-up (特寫框框) on the left with red frame
    zl, zt, zw, zh = fit(f"{FIG}/{zoom_img}", 0.55, 1.55, 5.7, 4.15)
    frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(zl-0.09), Inches(zt-0.09), Inches(zw+0.18), Inches(zh+0.18))
    frame.fill.solid(); frame.fill.fore_color.rgb = WHITE
    frame.line.color.rgb = ACCENT_RED; frame.line.width = Pt(3)
    slide.shapes.add_picture(f"{FIG}/{zoom_img}", Inches(zl), Inches(zt), width=Inches(zw))
    cap = slide.shapes.add_textbox(Inches(zl-0.09), Inches(zt+zh+0.12), Inches(zw+0.18), Inches(0.35))
    cp = cap.text_frame.paragraphs[0]; cp.alignment = PP_ALIGN.CENTER
    set_run(cp, "🔍 " + zoom_cap, Pt(12), ACCENT_RED, bold=True)
    # opaque explanation card on the right
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.7), Inches(1.5), Inches(6.2), Inches(3.9))
    card.fill.solid(); card.fill.fore_color.rgb = WHITE; card.line.color.rgb = RGBColor(0xD5, 0xDD, 0xE3); card.line.width = Pt(1)
    A._add_shape_with_fill(slide, Inches(6.7), Inches(1.5), Inches(0.09), Inches(3.9), MEDIUM_BLUE)
    et = slide.shapes.add_textbox(Inches(7.0), Inches(1.62), Inches(5.7), Inches(0.5))
    set_run(et.text_frame.paragraphs[0], exp_title, Pt(19), DEEP_BLUE, bold=True)
    A.add_bullets(slide, bullets, left=Inches(7.0), top=Inches(2.2), width=Inches(5.7), height=Inches(3.1), font_size=Pt(16))
    # key line
    A.add_key_point(slide, [keyline], left=Inches(6.7), top=Inches(5.6), width=Inches(6.2), font_size=Pt(15))
    return slide

# ═════════════════════════════════════════════════════════════
prs = A.create_presentation()

# 1 Title
title_slide(prs)

# 2 Outline
A.add_outline_slide(prs, [
    "Background: Leptomeningeal Carcinomatosis",
    "Study Aim & Methods",
    "Results — Cohort Overview",
    "Primary CRC History (Table 1)",
    "Neurologic Symptoms by Site (Table 2)",
    "LM Course & Outcomes (Table 3)",
    "Survival",
    "Discussion — Rarity & Detection",
    "Discussion — Treatment",
    "Conclusions & Clinical Pearls",
])

# 3 Background
s = A.add_content_slide(prs, "Background — Leptomeningeal Carcinomatosis")
A.add_section_num(s, "01 — Background")
A.add_bullets(s, [
    ("Definition:", "tumor spread to the leptomeninges / CSF — also called neoplastic meningitis."),
    ("Common primaries:", "breast, non–small-cell lung cancer, melanoma (5%–25%)."),
    ("In colorectal cancer (CRC):", "exceedingly rare — incidence far below 1%."),
    ("Diagnosis:", "Gd-enhanced T1 MRI is most sensitive — leptomeningeal enhancement or subarachnoid nodules."),
    ("Gap:", "very little literature on the course & management of LM in CRC."),
], top=Inches(1.55), font_size=Pt(20))
A.add_key_point(s, [("Why it matters:", "new neurologic complaints in a metastatic CRC patient should raise suspicion for CNS / leptomeningeal spread.")],
                left=Inches(0.8), top=Inches(5.7), width=Inches(11.7), font_size=Pt(17))

# 4 Aim & Methods
s = A.add_content_slide(prs, "Study Aim & Methods")
A.add_section_num(s, "02 — Methods")
A.add_bullets(s, [
    ("Aim:", "estimate LM incidence in CRC at one institution & describe clinical course + outcome."),
    ("Design:", "single-center retrospective chart review, Mayo Clinic (AZ + Rochester)."),
    ("Period:", "all CRC primaries diagnosed 2000–2014 (n = 17,095)."),
    ("Case-finding:", "ICD-9 codes (198.4 / 349.2) + CSF cytology, CNS biopsy & imaging term searches."),
    ("Inclusion:", "histologically confirmed CRC + LM by imaging, pathology or cytology."),
    ("Exclusion:", "non-CRC primary; isolated parenchymal or vertebral-body metastasis."),
], top=Inches(1.55), font_size=Pt(19))
A.add_highlight_box(s, ["93 records screened → 9 confirmed LM-in-CRC cases analysed (1 excluded: care given elsewhere)."],
                    left=Inches(0.8), top=Inches(6.0), width=Inches(11.7), font_size=Pt(16))

# 5 Results overview
s = A.add_content_slide(prs, "Results — Cohort Overview")
A.add_section_num(s, "03 — Results")
# 4 stat tiles
stats = [("10 / 17,095", "CRC primaries with LM", "0.058% incidence"),
         ("9", "patients analysed", "5 F / 4 M"),
         ("57.1 yr", "mean age at CRC dx", "range 47–63"),
         ("4 / 9", "metastatic at CRC dx", "1 with LM at staging")]
x = 0.6
for big, lab, sub in stats:
    card = slide_card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.55), Inches(2.9), Inches(1.9))
    card.fill.solid(); card.fill.fore_color.rgb = DEEP_BLUE; card.line.fill.background()
    tf = card.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.1)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    set_run(p, big, Pt(30), RGBColor(0xFF, 0xD7, 0x00), bold=True)
    p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER
    set_run(p2, lab, Pt(14), WHITE, bold=True)
    p3 = tf.add_paragraph(); p3.alignment = PP_ALIGN.CENTER
    set_run(p3, sub, Pt(11), RGBColor(0xB9, 0xCC, 0xDD), bold=False)
    x += 3.05
A.add_bullets(s, [
    ("LM sites:", "5 intracranial · 3 spinal · 1 both  (all diagnosed on MRI)."),
    ("Other metastases:", "liver, lung, brain, axial skeleton and nodal disease."),
    ("Parenchymal brain mets:", "present in 5 of 9 patients alongside LM."),
    ("CSF studied in 3:", "1 positive for malignant cells; all with elevated protein."),
], top=Inches(3.75), height=Inches(3.4), font_size=Pt(18))

# 6-7 Table 1
image_slide(prs, "Primary CRC History — Table 1",
            "table1.png",
            "Table 1. Primary colorectal cancer history for all 9 patients (pathology, stage, prior treatment, metastatic sites, timing).")
spotlight_slide(prs, "Table 1 — What It Tells Us",
    "table1_dim.png", "table1_zoom.png", "Metastatic sites · Year & time to LM",
    "Heterogeneous, heavily-treated disease",
    [
        ("Histology:", "mostly adenocarcinoma; 3 mucinous, 1 signet-ring."),
        ("Stage at dx:", "wide range — several already M1 / node-positive."),
        ("Prior therapy:", "resection + multi-line 5-FU–based chemo ± targeted agents."),
        ("Time to LM:", "median 25.3 mo — but range 0–68.1 mo (2 had LM at diagnosis)."),
    ],
    ("Take-home:", "LM appears late in an aggressive, widely metastatic course — yet can also be present at first diagnosis.")
)

# 8-9 Table 2
image_slide(prs, "Neurologic Symptoms by LM Site — Table 2",
            "table2.png",
            "Table 2. Presenting neurologic symptoms grouped by intracranial vs spinal leptomeningeal disease.")
spotlight_slide(prs, "Table 2 — What It Tells Us",
    "table2_dim.png", "table2_zoom.png", "Intracranial vs spinal symptoms",
    "Symptoms mirror lesion location",
    [
        ("Intracranial:", "headache (3), cranial-nerve palsy (2), vision changes (2), seizure."),
        ("Spinal:", "lower-extremity weakness (2), gait disturbance (2), incontinence."),
        ("Beware:", "LM was found incidentally with NO symptoms in 2 patients."),
    ],
    ("Take-home:", "symptom pattern localizes the lesion — but a normal neuro exam does not exclude LM.")
)

# 10-11 Table 3
image_slide(prs, "LM Course & Outcomes — Table 3",
            "table3.png",
            "Table 3. Leptomeningeal carcinomatosis course — diagnosis, CSF, site, treatment and survival for each patient.")
spotlight_slide(prs, "Table 3 — What It Tells Us",
    "table3_dim.png", "table3_zoom.png", "Treatment for LM · Overall survival",
    "Palliative treatment, short survival",
    [
        ("Diagnosis:", "MRI in all 9; CSF confirmed in only 1."),
        ("Treatment:", "7/9 palliative radiotherapy (WBR or targeted spine); NO intrathecal chemo."),
        ("Systemic therapy:", "continued in 3 (FOLFOX, regorafenib, radium-223)."),
        {"red": "OS after LM: median 7 weeks (range 2–39 weeks)."},
    ],
    ("Take-home:", "management was almost entirely palliative; survival after LM is measured in weeks.")
)

# 12 Survival
s = A.add_content_slide(prs, "Survival")
A.add_section_num(s, "04 — Outcomes")
surv = [("25.7 mo", "Median OS after CRC diagnosis", "range 1–68 mo"),
        ("25.3 mo", "Median time CRC → LM", "range 0–68.1 mo"),
        ("7 weeks", "Median OS after LM diagnosis", "range 2–39 weeks")]
x = 1.35
for big, lab, sub in surv:
    card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.75), Inches(3.4), Inches(2.4))
    card.fill.solid(); card.fill.fore_color.rgb = ACCENT_RED if "LM diagnosis" in lab else DEEP_BLUE
    card.line.fill.background()
    tf = card.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.12)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    set_run(p, big, Pt(40), WHITE if "LM diagnosis" in lab else RGBColor(0xFF,0xD7,0x00), bold=True)
    p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER
    set_run(p2, lab, Pt(15), WHITE, bold=True)
    p3 = tf.add_paragraph(); p3.alignment = PP_ALIGN.CENTER
    set_run(p3, sub, Pt(12), RGBColor(0xEE,0xEE,0xEE), bold=False)
    x += 3.7
A.add_key_point(s, [("Prognosis:", "once LM is diagnosed in CRC, survival is measured in weeks — one outlier patient survived far longer.")],
                left=Inches(0.8), top=Inches(4.7), width=Inches(11.7), font_size=Pt(18))
A.add_caption(s, "Note: overall-survival ranges differ slightly between the abstract and results text of the original paper.",
              left=Inches(0.8), top=Inches(6.5), width=Inches(11.7))

# 13 Discussion — rarity
s = A.add_content_slide(prs, "Discussion — Rarity & Detection")
A.add_section_num(s, "05 — Discussion")
A.add_bullets(s, [
    ("Largest CRC-LM series:", "to the authors' knowledge, the biggest published to date."),
    ("Frequency:", "0.058% here vs 0.023% (MD Anderson, Giglio 2004) — still <0.1%."),
    ("Why slightly higher?", "more sensitive MRI + longer CRC survival → more time to develop LM."),
    ("Under-diagnosis:", "with parenchymal brain mets present (5/9), subtle LM is easily overlooked."),
], top=Inches(1.55), font_size=Pt(19))
A.add_highlight_box(s, ["As CRC survival and imaging improve, LM may be diagnosed more often over time."],
                    left=Inches(0.8), top=Inches(5.7), width=Inches(11.7), font_size=Pt(17))

# 14 Discussion — treatment
s = A.add_content_slide(prs, "Discussion — Treatment Options")
A.add_section_num(s, "05 — Discussion")
A.add_bullets(s, [
    ("No CRC-specific guideline:", "management is extrapolated from other solid tumors."),
    ("Radiotherapy:", "WBR for intracranial, targeted RT for spinal LM — palliative, symptom control."),
    ("Intrathecal chemo:", "not used; limited survival benefit vs toxicity in solid-tumor LM."),
    ("Systemic options:", "irinotecan & capecitabine cross the blood–brain barrier — consider if not used."),
    ("Biomarkers:", "K-ras wild-type → cetuximab (patient 2); erlotinib active in lung LM."),
], top=Inches(1.55), font_size=Pt(18))
A.add_highlight_box(s, ["Patient 9 had a concurrent lung adenocarcinoma — consider a second primary when LM appears in CRC."],
                    left=Inches(0.8), top=Inches(5.85), width=Inches(11.7), font_size=Pt(16))

# 15 Conclusions
s = A.add_content_slide(prs, "Conclusions & Clinical Pearls")
A.add_section_num(s, "06 — Conclusions")
A.add_bullets(s, [
    {"green": "LM is an exceedingly rare (<0.1%) but devastating progression of CRC."},
    ("Prognosis:", "poor — median OS only ~7 weeks after diagnosis."),
    ("Diagnosis:", "MRI-based; suspect with new neurologic symptoms in metastatic CRC."),
    ("Management:", "largely palliative — radiotherapy for symptom control; supportive care is sensible."),
    ("Consider:", "BBB-penetrating agents (irinotecan, capecitabine) & a search for a second primary."),
], top=Inches(1.55), font_size=Pt(19))
A.add_key_point(s, [
    ("Clinical Practice Points", ""),
    "• LM is a rare metastatic progression of primary CRC.",
    "• An LM diagnosis portends a poor prognosis (median OS ~7 weeks).",
    "• Most patients receive palliative whole-brain or targeted spine radiation.",
], left=Inches(0.8), top=Inches(5.35), width=Inches(11.7), font_size=Pt(15))

# 16 Ending
A.add_ending_slide(prs, presenter="PGY2 趙毅", supervisor="VS 藍苑慈",
                   citation="Taylor G, Karlin N, Halfdanarson TR, Coppola K, Grothey A. "
                            "Leptomeningeal Carcinomatosis in Colorectal Cancer: The Mayo Clinic Experience. "
                            "Clin Colorectal Cancer 2018;17(2):e183–e187.")

A.add_slide_numbers(prs)
out = "lepto_CRC_journal_reading/presentation.pptx"
os.makedirs("lepto_CRC_journal_reading/figures", exist_ok=True)
prs.save(out)
print("Saved", out, "-", len(prs.slides._sldIdLst), "slides")
