"""Paper 1 — Taylor et al., Mayo Clinic. LM in CRC (Clin Colorectal Cancer 2018)."""
import os, sys
BUILD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BUILD)
import pptx_helpers as H
import render_assets as R
from pptx.util import Inches, Pt

ROOT = os.path.dirname(BUILD)
OUT  = os.path.join(ROOT, "mayo_LM_CRC_journal_reading")
FIG  = os.path.join(OUT, "figures")
os.makedirs(FIG, exist_ok=True)

PRESENTER  = "Y2 趙毅"
SUPERVISOR = "VS 藍苑慈"
OCC        = "Journal Reading · Morning Conference"

# ---------------- render assets ----------------
R.bignum_png(os.path.join(FIG, "incidence.png"), [
    ("0.058%", "LM incidence\n(10 / 17,095 CRC)", "red"),
    ("9", "cases analyzed\n15-year period", "navy"),
    ("7 wks", "median survival\nafter LM diagnosis", "red"),
], title="Leptomeningeal Metastasis in Colorectal Cancer — Mayo Clinic")

R.barh_png(os.path.join(FIG, "survival_drop.png"),
    ["OS after CRC diagnosis", "OS after LM diagnosis"],
    [25.7*4.3, 7],   # convert months to weeks for one scale
    value_labels=["25.7 months", "7 weeks"],
    colors=[R.BLUE, R.RED],
    title="Survival collapses once LM appears", xlabel="weeks", figw=12, figh=3.4,
    fontsize=21)

R.table_png(os.path.join(FIG, "symptoms.png"),
    ["Intracranial LM  (n=6)", "n", "Spinal LM  (n=4)", "n"],
    [["Headache", "3", "Lower-extremity weakness", "2"],
     ["Cranial-nerve palsy", "2", "Gait disturbance", "2"],
     ["Vision changes", "2", "Bowel/bladder incontinence", "1"],
     ["Seizure / nausea", "1", "Reduced DTRs / radiculopathy", "1"],
     ["No symptoms (incidental)", "1", "No symptoms (incidental)", "1"]],
    highlight={(4,0): "gold", (4,2): "gold"},
    col_widths=[0.36,0.08,0.42,0.08], title="Symptoms mirror the site of disease",
    fontsize=19, header_fs=18)

R.table_png(os.path.join(FIG, "course.png"),
    ["Pt", "LM site", "Diagnosis", "Treatment for LM", "OS (wks)"],
    [["1", "L-spine", "MRI", "Spine RT (+ regorafenib)", "39"],
     ["2", "Intracranial", "MRI", "WBRT (+ FOLFOX)", "7"],
     ["3", "Intracranial", "MRI", "WBRT", "4"],
     ["5", "IC + T-spine", "MRI + CSF+", "Spine RT + WBRT", "7"],
     ["6", "L-spine", "MRI", "None / hospice", "2"],
     ["9", "Intracranial", "MRI", "WBRT (+ FOLFOX+Avastin)", "25"]],
    highlight={(4,4): "red"},
    col_widths=[0.06,0.20,0.16,0.42,0.12],
    title="Course & outcome — median survival 7 weeks (range 2–39)",
    fontsize=18, header_fs=17)

R.barh_png(os.path.join(FIG, "incidence_cmp.png"),
    ["Mayo Clinic (this study)", "MD Anderson (Giglio 2005)"],
    [0.058, 0.023],
    value_labels=["0.058%  (10/17,095)", "0.023%  (10/43,761)"],
    colors=[R.GOLD, R.BLUE],
    title="Higher detection than a decade earlier", xlabel="% of CRC primaries",
    figw=12, figh=3.0, fontsize=20)

# ---------------- build slides ----------------
prs = H.new_prs()

H.title_slide(prs,
    "Leptomeningeal Carcinomatosis in Colorectal Cancer: The Mayo Clinic Experience",
    "Taylor G, Karlin N, Halfdanarson TR, Coppola K, Grothey A.",
    "Clinical Colorectal Cancer · 2018;17(2):e183–e187",
    ["Retrospective case series", "LOE IV", "n = 9", "15-year cohort"],
    PRESENTER, SUPERVISOR, OCC)

H.outline_slide(prs, [
    "Background — why LM matters",
    "Aim & Methods",
    "How rare is it? (incidence)",
    "Survival after LM",
    "Clinical presentation",
    "Diagnosis & treatment",
    "Discussion & literature",
    "Conclusions & take-home",
])

# Background
s = H.content_slide(prs, "Background", "01 — Why leptomeningeal metastasis matters")
H.bullets(s, [
    ("LM = neoplastic meningitis.", "malignant seeding of the pia–arachnoid & CSF."),
    ("Common in", "breast, non-small-cell lung, melanoma → 5–25%."),
    {"red": "In colorectal cancer the incidence is < 1% — very poorly described."},
    ("Gadolinium T1 MRI", "is the most sensitive imaging tool for diagnosis."),
], y=Inches(1.7))
H.key_point(s, "GAP", "Almost no data guide the course or management of LM in CRC.")

# Aim & methods
s = H.content_slide(prs, "Aim & Methods", "02 — Study design")
H.bullets(s, [
    ("Aim:", "estimate incidence, clinical course & outcome of LM in CRC."),
    ("Design:", "single-centre retrospective chart review, Mayo Clinic."),
    ("Period:", "all CRC primaries diagnosed 2000–2014 (n = 17,095)."),
    ("LM defined by", "imaging, pathology or CSF cytology."),
    {"blue": "93 records screened → 9 confirmed CRC-LM cases analyzed."},
], y=Inches(1.7))

# Incidence — figure alone + spotlight
H.figure_slide(prs, "How rare is it?", "03 — Incidence",
    os.path.join(FIG, "incidence.png"),
    "Only 10 leptomeningeal metastases among 17,095 colorectal primaries over 15 years.")
H.spotlight_slide(prs, "Incidence — the headline number", "03 — Incidence",
    os.path.join(FIG, "incidence.png"),
    "0.058%", [
        ("10 / 17,095 CRC primaries", "developed LM"),
        ("9 cases analyzable", "over the full 15 years"),
        ("Largest published CRC-LM series", "to date"),
    ], crop=(0.0, 0.28, 0.36, 0.86))

# Survival
H.figure_slide(prs, "Survival after LM", "04 — Outcome",
    os.path.join(FIG, "survival_drop.png"),
    "Median OS after CRC diagnosis 25.7 months — but only 7 weeks after LM is diagnosed.")
H.spotlight_slide(prs, "Survival collapses once LM appears", "04 — Outcome",
    os.path.join(FIG, "survival_drop.png"),
    "7 weeks", [
        ("Median survival after LM", "= 7 weeks (range 2–39)"),
        ("vs 25.7 months", "median OS from CRC diagnosis"),
        ("One outlier", "survived 39 weeks on spine RT + regorafenib"),
    ], crop=(0.0, 0.45, 1.0, 1.0))

# Presentation
H.figure_slide(prs, "Clinical presentation", "05 — Symptoms",
    os.path.join(FIG, "symptoms.png"),
    "Symptoms tracked the anatomical site; 3 patients also had parenchymal brain metastases.")
H.spotlight_slide(prs, "Symptoms mirror the site", "05 — Symptoms",
    os.path.join(FIG, "symptoms.png"),
    "Site-driven", [
        ("Intracranial", "→ headache, cranial-nerve palsy, vision change"),
        ("Spinal", "→ leg weakness, gait ataxia, incontinence"),
        {"gold": "2 of 9 were asymptomatic — found incidentally on imaging"},
    ], crop=(0.0, 0.72, 1.0, 1.0))

# Diagnosis & treatment
s = H.content_slide(prs, "Diagnosis & Treatment", "06 — Management")
H.bullets(s, [
    ("Diagnosis:", "all 9 by MRI; 3 had CSF studies (1 malignant, all ↑protein)."),
    ("Radiotherapy:", "7 / 9 (78%) — WBRT for intracranial, focal RT for spine."),
    ("Systemic therapy:", "3 continued chemo after LM (FOLFOX, regorafenib, Ra-223)."),
    {"red": "No patient received intrathecal chemotherapy."},
], y=Inches(1.7))
H.highlight_box(s, "Intent:", "radiotherapy was palliative — to control neurologic symptoms, not to cure.")

# Course table
H.figure_slide(prs, "Course & outcome", "06 — Management",
    os.path.join(FIG, "course.png"),
    "Table 3 (selected patients): treatment was overwhelmingly palliative.")

# Discussion — incidence comparison
H.figure_slide(prs, "Discussion — a rising signal", "07 — Discussion",
    os.path.join(FIG, "incidence_cmp.png"),
    "Higher than MD Anderson's 0.023% (Giglio 2005) — better MRI + longer CRC survival.")

s = H.content_slide(prs, "Discussion — treatment inferences", "07 — Discussion")
H.bullets(s, [
    ("Mack et al. (2016):", "reserve intrathecal chemo for diffuse non-nodular LM only."),
    ("Le Rhun et al. (2013):", "intrathecal therapy — toxicity often outweighs benefit."),
    ("Irinotecan & capecitabine", "cross the blood-brain barrier — untested in CRC-LM."),
    ("Patient 9:", "concurrent lung adenocarcinoma → consider a 2nd primary search."),
], y=Inches(1.7), size=21)

# Limitations
s = H.content_slide(prs, "Limitations & Clinical Practice Points", "08 — Appraisal")
H.bullets(s, [
    {"red": "Retrospective, single-centre, only 9 patients — no control group."},
    ("LM may be under-diagnosed", "when large parenchymal lesions dominate attention."),
    ("Take-away 1:", "LM is a rare, late, ominous event in CRC."),
    ("Take-away 2:", "most patients get palliative RT; supportive care is reasonable."),
], y=Inches(1.7), size=21)

# Conclusions
s = H.content_slide(prs, "Conclusions", "09 — Bottom line")
H.bullets(s, [
    {"blue": "Largest CRC-LM series: incidence 0.058%, median survival 7 weeks."},
    ("Diagnosis:", "gadolinium MRI ± CSF cytology."),
    ("Management:", "palliative — RT controls symptoms, not survival."),
    ("Consider", "BBB-penetrating agents & a 2nd-primary search in select cases."),
], y=Inches(1.8), size=22)
H.key_point(s, "PEARL", "New neurologic symptoms in metastatic CRC → think LM; MRI early, treat to comfort.")

H.ending_slide(prs, PRESENTER, SUPERVISOR,
    "LM in CRC is rare and rapidly fatal (≈7 weeks) — diagnose early with MRI, manage palliatively.")

H.save(prs, os.path.join(OUT, "presentation.pptx"))
