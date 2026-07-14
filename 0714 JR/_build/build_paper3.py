"""Paper 3 — Hyun et al. LM clinical experience of 519 cases (Eur J Cancer 2016)."""
import os, sys
BUILD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BUILD)
import pptx_helpers as H
import render_assets as R
from pptx.util import Inches, Pt

ROOT = os.path.dirname(BUILD)
OUT  = os.path.join(ROOT, "LM_519_cases_journal_reading")
FIG  = os.path.join(OUT, "figures")
os.makedirs(FIG, exist_ok=True)
def f(x): return os.path.join(FIG, x)

PRES = "Y2 趙毅"; SUP = "VS 藍苑慈"; OCC = "Journal Reading · Morning Conference"

# ---- assets ----
R.bignum_png(f("overview.png"), [
    ("519", "patients with LM\n2005–2014, Korea", "navy"),
    ("3 mo", "median overall\nsurvival", "red"),
    ("3", "independent favorable\nprognostic factors", "gold"),
], title="Leptomeningeal Metastasis — largest MRI-era cohort")

R.barh_png(f("primary.png"),
    ["Lung", "Breast", "Gastrointestinal", "Gynecologic", "Hematopoietic", "Other"],
    [64, 18, 8, 2, 3, 5],
    value_labels=["64%  (n=334)", "18%  (n=96)", "8%  (n=39)", "2%", "3%", "5%"],
    highlight_idx=0, title="Primary tumor — lung cancer dominates (Asian cohort)",
    xlabel="% of 519 patients", figw=12, figh=4.2, fontsize=20)

R.barh_png(f("symptoms3.png"),
    ["Cerebral (e.g. headache)", "Posterior fossa / cranial nerves", "Spinal cord / root", "Asymptomatic"],
    [79, 29, 13, 2],
    value_labels=["79%", "29%", "13%", "2%"],
    highlight_idx=0, title="Presenting symptoms reflect multifocal neuraxis involvement",
    xlabel="% of patients", figw=12, figh=3.4, fontsize=20)

R.barh_png(f("diagnosis3.png"),
    ["CSF cytology + MRI (both)", "MRI alone", "CSF cytology alone"],
    [42, 35, 22],
    value_labels=["42%", "35%", "22%"],
    highlight_idx=0, title="How LM was diagnosed", xlabel="% of 519 patients",
    figw=12, figh=3.0, fontsize=21)

R.table_png(f("csf.png"),
    ["CSF finding at diagnosis", "Positive"],
    [["Malignant cytology", "68%"],
     ["Elevated protein (>50 mg/dl)", "59%"],
     ["Pleocytosis (WBC >5)", "46%"],
     ["Raised opening pressure (>200)", "38%"],
     ["Low glucose (<40 mg/dl)", "25%"]],
    highlight={(0,1): "gold", (1,1): "gold"},
    col_widths=[0.72,0.28], title="CSF profile (n=486 studied)",
    fontsize=19, header_fs=18)

R.barh_png(f("survival_tx.png"),
    ["Chemo + Radiation", "Chemotherapy alone", "Radiotherapy alone", "Best supportive care"],
    [5, 3, 3, 1],
    value_labels=["5 months", "3 months", "3 months", "1 month"],
    colors=[R.GOLD, R.BLUE, R.BLUE, R.GRAY],
    title="Median survival by treatment (p < 0.001)", xlabel="months",
    figw=12, figh=3.6, fontsize=21)

R.table_png(f("prognostic.png"),
    ["Favorable factor", "Adj. HR (95% CI)", "p"],
    [["KPS ≥ 70 at diagnosis", "0.6 (0.5–0.7)", "<0.001"],
     ["CSF protein ≤ 50 mg/dl", "0.7 (0.6–0.9)", "0.002"],
     ["Active treatment (CTx/RTx)", "0.5 (0.4–0.6)", "<0.001"]],
    highlight={(0,2): "green", (1,2): "green", (2,2): "green"},
    col_widths=[0.46,0.34,0.20],
    title="Independent prognostic factors (multivariate Cox)",
    fontsize=19, header_fs=18)

# ---- build ----
prs = H.new_prs()
H.title_slide(prs,
    "Leptomeningeal Metastasis: Clinical Experience of 519 Cases",
    "Hyun J-W, Jeong IH, Joung A, Cho HJ, Kim S-H, Kim HJ.",
    "European Journal of Cancer · 2016;56:107–114",
    ["Retrospective cohort", "n = 519", "10-year single-centre", "MRI era"],
    PRES, SUP, OCC)

H.outline_slide(prs, [
    "Background & aim",
    "Methods",
    "Cohort overview",
    "Primary tumors",
    "Symptoms & diagnosis",
    "Treatment",
    "Survival",
    "Prognostic factors & take-home",
])

s = H.content_slide(prs, "Background", "01 — Context")
H.bullets(s, [
    ("LM", "= multifocal seeding of leptomeninges & CSF — a devastating complication."),
    ("Increasingly diagnosed", "with longer cancer survival and more sensitive MRI."),
    {"red": "Prior series were small or limited to one tumor type."},
    ("This study:", "519 patients — the largest LM cohort of the MRI era."),
], y=Inches(1.7))
H.key_point(s, "AIM", "Define the clinical features and identify favorable prognostic factors of LM.")

s = H.content_slide(prs, "Methods", "02 — Design")
H.bullets(s, [
    ("Design:", "single-centre retrospective cohort, National Cancer Center, Korea."),
    ("Period:", "Sept 2005 – Dec 2014; 519 eligible LM patients."),
    ("Diagnosis:", "positive CSF cytology, MRI showing LM, or clinical judgement."),
    ("Analysis:", "Kaplan–Meier + Cox regression for overall survival."),
], y=Inches(1.7))

# Cohort overview
H.figure_slide(prs, "Cohort overview", "03 — 519 patients",
    f("overview.png"),
    "The largest MRI-era LM series — median overall survival just 3 months.")

# Primary tumors + spotlight
H.figure_slide(prs, "Primary tumors", "04 — Where LM comes from",
    f("primary.png"),
    "Lung cancer accounted for 64% — most were NSCLC adenocarcinoma.")
H.spotlight_slide(prs, "Lung cancer dominates", "04 — Primary tumors",
    f("primary.png"),
    "Asian pattern", [
        ("Lung 64%", "(n=334); NSCLC adenocarcinoma most common"),
        ("Breast 18%, GI 8%", "colorectal only 5 of 519"),
        {"gold": "Western cohorts are breast-predominant — an ethnic difference"},
    ], crop=(0.0, 0.0, 1.0, 0.45))

# Symptoms
H.figure_slide(prs, "Presenting symptoms", "05 — Clinical picture",
    f("symptoms3.png"),
    "Cerebral symptoms (headache) predominated; only 2% were asymptomatic (incidental).")

# Diagnosis + spotlight
H.figure_slide(prs, "How LM was diagnosed", "05 — Diagnosis",
    f("diagnosis3.png"),
    "MRI alone diagnosed 35%, CSF alone 22% — the two tests are complementary.")
H.spotlight_slide(prs, "MRI and CSF are complementary", "05 — Diagnosis",
    f("diagnosis3.png"),
    "Use both", [
        ("42% needed both", "positive to secure the diagnosis"),
        ("35% MRI-only", "vs 22% CSF-only positive"),
        {"gold": "Neither test alone is sufficient — combine them"},
    ], crop=(0.0, 0.0, 1.0, 0.55))

# CSF findings
H.figure_slide(prs, "CSF profile", "05 — CSF findings",
    f("csf.png"),
    "Malignant cytology in 68%; elevated protein in 59% — protein carries prognostic weight.")

# Treatment survival + spotlight
H.figure_slide(prs, "Median survival by treatment", "06 — Treatment",
    f("survival_tx.png"),
    "Chemo + radiation gave the longest median survival (5 months); supportive care 1 month.")
H.spotlight_slide(prs, "Combined therapy did best", "06 — Treatment",
    f("survival_tx.png"),
    "5 vs 1 month", [
        ("Chemoradiation", "5 months — the longest"),
        ("Chemo or RT alone", "3 months each"),
        {"red": "Best supportive care alone — only 1 month (p<0.001)"},
    ], crop=(0.0, 0.0, 1.0, 1.0))

# KM overall + spotlight
H.figure_slide(prs, "Overall survival", "07 — Survival",
    f("fig1_KM_overall.png"),
    "Fig 1: whole cohort — median survival 3 months (95% CI 2.7–3.3); 506/519 died.")
H.spotlight_slide(prs, "Median survival: 3 months", "07 — Survival",
    f("fig1_KM_overall.png"),
    "3 months", [
        ("Whole cohort", "median OS 3 months (95% CI 2.7–3.3)"),
        ("6-month survival 28%", "1-year 10%"),
        {"red": "97% (506/519) had died at last follow-up"},
    ], crop=(0.0, 0.0, 1.0, 1.0))

# KM lung
H.figure_slide(prs, "Survival by lung histology", "07 — Survival",
    f("fig3_KM_lung.png"),
    "Fig 3: NSCLC 3 months vs SCLC 1 month (log-rank p<0.001) — the only within-group difference.")

# Prognostic factors + spotlight
H.figure_slide(prs, "Prognostic factors", "08 — What predicts survival",
    f("prognostic.png"),
    "Three factors stayed significant on multivariate analysis.")
H.spotlight_slide(prs, "Three factors that matter", "08 — Prognosis",
    f("prognostic.png"),
    "KPS · CSF protein · Rx", [
        ("KPS ≥ 70", "HR 0.6 (p<0.001)"),
        ("CSF protein ≤ 50 mg/dl", "HR 0.7 (p=0.002)"),
        ("Active treatment", "HR 0.5 (p<0.001)"),
    ], crop=(0.0, 0.0, 1.0, 1.0))

# Discussion
s = H.content_slide(prs, "Discussion", "09 — Interpretation")
H.bullets(s, [
    ("Median 3 months", "consistent with MRI-era reports (0.7–4.8 months)."),
    ("Asian vs Western:", "lung-predominant here vs breast-predominant in the West."),
    ("CSF protein ≤ 50", "an independent, low-cost prognostic marker."),
    {"blue": "Reserve vigorous treatment for good-performance-status patients."},
], y=Inches(1.7), size=21)

# Limitations
s = H.content_slide(prs, "Limitations", "10 — Appraisal")
H.bullets(s, [
    {"red": "Retrospective, single-centre — treatment not randomized."},
    ("Performance status", "influenced who received vigorous therapy (selection bias)."),
    ("No true sensitivity/specificity", "— all patients were test-positive by design."),
], y=Inches(1.8), size=21)

# Conclusions
s = H.content_slide(prs, "Conclusions", "11 — Bottom line")
H.bullets(s, [
    {"blue": "Largest MRI-era LM cohort: median survival still only 3 months."},
    ("Favorable factors:", "KPS ≥ 70, CSF protein ≤ 50, and active treatment."),
    ("MRI + CSF cytology", "are complementary — use both."),
], y=Inches(1.8), size=22)
H.key_point(s, "PEARL", "Good KPS + normal CSF protein → offer combined chemo-RT; otherwise prioritise comfort.")

H.ending_slide(prs, PRES, SUP,
    "LM prognosis stays poor (≈3 months) — KPS, CSF protein & active treatment identify who benefits.")

H.save(prs, os.path.join(OUT, "presentation.pptx"))
