"""Paper 2 — Hayakawa et al. Case report + literature review.
LM from CRC treated with FOLFOX + bevacizumab (J Nippon Med Sch 2025)."""
import os, sys
BUILD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BUILD)
import pptx_helpers as H
import render_assets as R
from pptx.util import Inches, Pt

ROOT = os.path.dirname(BUILD)
OUT  = os.path.join(ROOT, "case_LM_CRC_FOLFOX_journal_reading")
FIG  = os.path.join(OUT, "figures")
os.makedirs(FIG, exist_ok=True)

PRES = "Y2 趙毅"; SUP = "VS 藍苑慈"
OCC  = "Journal Reading · Morning Conference"

def f(x): return os.path.join(FIG, x)

# ---- render assets ----
R.bignum_png(f("case_snapshot.png"), [
    ("Stage IVB", "T4aN2bM1b\ntransverse colon", "navy"),
    ("BRAF-mut", "RAS wild-type\nUGT1A1 het.", "gold"),
    ("3 wks", "survival after\nadmission (LM)", "red"),
], title="63-year-old man · poorly-differentiated adenocarcinoma")

R.barh_png(f("sensitivity.png"),
    ["Gadolinium MRI", "CSF cytology", "Either test positive"],
    [82, 87, 100],
    value_labels=["≈82%", "≈87%", "100%"],
    colors=[R.BLUE, R.BLUE, R.GOLD], highlight_idx=2,
    title="Diagnostic sensitivity for LM (literature)", xlabel="% sensitivity",
    figw=12, figh=3.4, fontsize=21)

R.table_png(f("markers.png"),
    ["Time point", "CEA (ng/mL)", "CA19-9 (U/mL)", "Clinical"],
    [["Baseline (dx)", "62.9", "1995.8", "obstruction"],
     ["After 4 cycles", "2.4", "25.2", "LN partial response"],
     ["Neurologic decline", "14.6", "3299.8", "LM — CSF positive"]],
    highlight={(1,1): "green", (1,2): "green", (2,1): "red", (2,2): "red", (2,3): "red"},
    col_widths=[0.30,0.22,0.24,0.24],
    title="Tumor markers: systemic response but CNS progression",
    fontsize=19, header_fs=18)

R.table_png(f("litreview.png"),
    ["17 reported CRC-LM cases (incl. this case)", "value"],
    [["Male", "70%"],
     ["Median age (range)", "54 y  (25–77)"],
     ["Signet-ring cell carcinoma", "9  (53%)"],
     ["Poorly-differentiated adenoca.", "4  (24%)"],
     ["Primary tumor resected", "10 / 17"],
     ["Chemo before LM diagnosis", "9 / 17"],
     ["Median survival (neuro onset)", "7 weeks"]],
    highlight={(2,1): "gold", (6,1): "red"},
    col_widths=[0.72,0.28], title="Literature review — Table 1 synthesis",
    fontsize=19, header_fs=18)

# ---- build ----
prs = H.new_prs()
H.title_slide(prs,
    "Leptomeningeal Metastasis from Colorectal Cancer Treated with FOLFOX plus Bevacizumab: A Case Report",
    "Hayakawa T, Nakamura Y, Masuda H, Takahashi G, Matsutani T, Yoshida H.",
    "Journal of Nippon Medical School · Advance Publication 2025",
    ["Case report", "+ 17-case review", "BRAF-mutant", "LOE V"],
    PRES, SUP, OCC)

H.outline_slide(prs, [
    "Background — LM in CRC",
    "Case: presentation & staging",
    "Treatment & response",
    "Neurologic deterioration",
    "Diagnosis: CSF cytology",
    "Literature review (17 cases)",
    "Diagnosis pearls",
    "Discussion & take-home",
])

# Background
s = H.content_slide(prs, "Background", "01 — Why this case matters")
H.bullets(s, [
    ("LM", "= malignant infiltration of pia mater & arachnoid; ~5% of cancers."),
    ("Increasingly seen in", "melanoma, lung, advanced breast cancer."),
    {"red": "In colorectal cancer LM is rare — and every reported case did poorly."},
    ("This report:", "a rapidly fatal case + a 17-case English-literature review."),
], y=Inches(1.7))
H.key_point(s, "AIM", "Highlight how to suspect & diagnose LM when brain imaging looks normal.")

# Case presentation + Fig1 CT
H.figure_slide(prs, "Case — presentation", "02 — 63-year-old man",
    f("fig1_CT.png") if os.path.exists(f("fig1_CT.png")) else os.path.join(FIG,"fig1_CT.png"),
    "Fig 1: contrast CT — transverse-colon wall thickening, narrowed lumen, lymphadenopathy.")
s = H.content_slide(prs, "Case — staging & molecular profile", "02 — Work-up")
H.bullets(s, [
    ("Presentation:", "constipation + appetite loss → colonic obstruction."),
    ("Pathology:", "poorly-differentiated adenocarcinoma, transverse colon."),
    ("Stage:", "T4aN2bM1b (IVB); CEA 62.9, CA19-9 1995.8 — both elevated."),
    {"blue": "Molecular: RAS wild-type, BRAF-mutant, UGT1A1 heterozygous."},
], y=Inches(1.7))
H.highlight_box(s, "Surgery:", "palliative partial colectomy, then systemic chemotherapy.")

# Treatment & response Fig3 + spotlight
H.figure_slide(prs, "Treatment & response", "03 — FOLFOX + bevacizumab",
    os.path.join(FIG,"fig3_CT_compare.png"),
    "Fig 3: subclavian & para-aortic nodes shrank after 4 cycles (arrows) — partial response.")
H.spotlight_slide(prs, "Systemic disease responded", "03 — Response",
    os.path.join(FIG,"fig3_CT_compare.png"),
    "Partial response", [
        ("Nodes regressed", "after 4 cycles (RECIST partial response)"),
        ("CEA 62.9 → 2.4", "CA19-9 1995.8 → 25.2"),
        {"gold": "…yet the CNS compartment was about to progress"},
    ], crop=(0.0, 0.5, 1.0, 1.0))

# Neurologic deterioration timeline
s = H.content_slide(prs, "Neurologic deterioration", "04 — After 6 cycles")
H.bullets(s, [
    ("Admission:", "general fatigue & anorexia — conscious, ambulatory, no meningism."),
    ("Day 6:", "brief loss of consciousness; no headache/vomiting."),
    {"red": "Episodes grew more frequent & prolonged; function declined rapidly."},
    ("Markers re-rose:", "CEA 14.6, CA19-9 3299.8 — systemic imaging still clear."),
], y=Inches(1.7))
H.key_point(s, "CLUE", "CNS symptoms with normal brain CT/MRI → don't stop — sample the CSF.")

# negative brain imaging Fig4
H.figure_slide(prs, "Brain imaging was negative", "05 — The diagnostic trap",
    os.path.join(FIG,"fig4_brain.png"),
    "Fig 4: contrast CT (A) & FLAIR MRI (B) — no brain metastasis, no hydrocephalus.")

# CSF cytology Fig5 + spotlight
H.figure_slide(prs, "CSF cytology confirms LM", "05 — Diagnosis",
    os.path.join(FIG,"fig5_CSF_cytology.png"),
    "Fig 5: lumbar-puncture CSF — atypical adenocarcinoma cells (Papanicolaou, ×400).")
H.spotlight_slide(prs, "The diagnosis was in the CSF", "05 — Diagnosis",
    os.path.join(FIG,"fig5_CSF_cytology.png"),
    "CSF cytology", [
        ("Adenocarcinoma cells", "in CSF = definitive LM"),
        ("Simple MRI missed it", "— gadolinium-enhanced MRI should have been used"),
        {"red": "Patient died of cachexia 3 weeks after admission"},
    ], crop=(0.28, 0.3, 0.78, 0.75))

# markers table (discordance)
H.figure_slide(prs, "Compartmental discordance", "06 — Key observation",
    f("markers.png"),
    "FOLFOX + bevacizumab controlled extramedullary disease but not the leptomeningeal compartment.")

# Literature review
H.figure_slide(prs, "Literature review — 17 cases", "07 — Context",
    f("litreview.png"),
    "Synthesis of all 17 English-literature CRC-LM cases (Table 1).")
H.spotlight_slide(prs, "What the 17 cases teach us", "07 — Context",
    f("litreview.png"),
    "Pattern", [
        ("Signet-ring cell", "carcinoma is the dominant histology (53%)"),
        ("70% male", "median age 54 years"),
        {"red": "Median survival ≈ 7 weeks from neurologic onset"},
    ], crop=(0.0, 0.55, 1.0, 1.0))

# Diagnosis pearls sensitivity bar + spotlight
H.figure_slide(prs, "Diagnosis pearls", "08 — MRI vs CSF",
    f("sensitivity.png"),
    "Neither test alone is perfect — but if either is positive, sensitivity reaches 100%.")
H.spotlight_slide(prs, "Use BOTH tests", "08 — MRI vs CSF",
    f("sensitivity.png"),
    "100% if either +", [
        ("Gadolinium MRI ≈ 82%", "CSF cytology ≈ 87%"),
        ("Either test positive", "→ diagnostic rate 100%"),
        {"gold": "Order gadolinium MRI AND CSF cytology together"},
    ], crop=(0.0, 0.45, 1.0, 1.0))

# Molecular & treatment discussion
s = H.content_slide(prs, "Molecular & treatment", "09 — Discussion")
H.bullets(s, [
    ("BRAF mutation", "occurs in only ~6% of advanced CRC — poor-prognosis subgroup."),
    ("Cremolini et al. (2020):", "FOLFOX/FOLFOXIRI + bevacizumab optimal for BRAF-mutant CRC."),
    ("Anti-VEGF in LM:", "helped in breast cancer (Wu 2015) — unproven in CRC-LM."),
    {"blue": "Chemo reduced extramedullary but not intramedullary (CNS) disease."},
], y=Inches(1.7), size=21)

# Learning points
s = H.content_slide(prs, "Learning points", "10 — Take-home")
H.bullets(s, [
    ("Suspect LM", "in any cancer patient with CNS symptoms + normal imaging."),
    ("Even transverse-colon", "primaries can seed the leptomeninges."),
    ("Diagnose with", "gadolinium MRI + CSF cytology — not simple MRI."),
    {"red": "Prognosis is dismal; early diagnosis mainly guides supportive care."},
], y=Inches(1.7), size=21)

# Conclusions
s = H.content_slide(prs, "Conclusions", "11 — Bottom line")
H.bullets(s, [
    {"blue": "Rare BRAF-mutant CRC-LM — fatal within 3 weeks of CNS onset."},
    ("Systemic FOLFOX + bevacizumab", "controlled nodes but not the CSF compartment."),
    ("Diagnosis hinges on CSF cytology", "when brain imaging is unremarkable."),
], y=Inches(1.8), size=22)
H.key_point(s, "PEARL", "New neuro symptoms + clear brain MRI in CRC → tap the CSF and add gadolinium MRI.")

H.ending_slide(prs, PRES, SUP,
    "When brain imaging is normal but CNS symptoms persist in CRC — think LM, sample the CSF.")

H.save(prs, os.path.join(OUT, "presentation.pptx"))
