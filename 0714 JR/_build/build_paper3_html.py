"""Paper 3 HTML — Hyun et al. LM 519 cases. (English)"""
import os, sys
BUILD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BUILD)
import html_gen as G

ROOT = os.path.dirname(BUILD)
OUT  = os.path.join(ROOT, "LM_519_cases_website")
IMG  = os.path.join(OUT, "presentation_images")
def im(x): return f"presentation_images/{x}"

PRES = "Y2 趙毅"; SUP = "VS 藍苑慈"
meta = dict(title="Leptomeningeal Metastasis: Clinical Experience of 519 Cases",
    authors="Hyun J-W, Jeong IH, Joung A, Cho HJ, Kim S-H, Kim HJ.",
    journal="European Journal of Cancer · 2016;56:107–114",
    occasion="Journal Reading · Morning Conference",
    tags=["Retrospective cohort", "n = 519", "10-year single-centre", "MRI era"],
    presenter=PRES, supervisor=SUP)

OUTLINE = ["Background & aim", "Methods", "Cohort overview", "Primary tumors",
           "Symptoms & diagnosis", "Treatment & survival", "Prognostic factors",
           "Discussion & take-home"]

N = 16; i = [1]; meta["N"] = N
def nxt(): i[0]+=1; return i[0]
s = []
s.append(G.slide_title(meta))
s.append(G.slide_outline(OUTLINE, N, nxt()))

s.append(G.slide_content("Background", "01 · Context",
    G.card([
      "<b>LM</b> = multifocal seeding of the leptomeninges &amp; CSF — a devastating complication.",
      "Increasingly diagnosed with longer cancer survival and more sensitive MRI.",
      '<span class="sig">Prior series were small or limited to one tumor type.</span>',
      "This study: 519 patients — the largest LM cohort of the MRI era."],
      source="Leptomeningeal metastasis (LM) is a devastating complication of systemic cancer, reflecting multifocal seeding of the leptomeninges and cerebrospinal fluid (CSF) by malignant cells. ... the results of previous studies were limited by small sample sizes and/or focusing on restricted primary tumor types.")
    + G.keypoint("AIM", "Define the clinical features and identify favorable prognostic factors of LM.", paraphrase=True,
      source="We sought to determine the clinical characteristics of such patients and identify favorable prognostic factors upon treatment."),
    N, nxt()))

s.append(G.slide_content("Methods", "02 · Design",
    G.card([
      "<b>Design:</b> single-centre retrospective cohort, National Cancer Center, Korea.",
      "<b>Period:</b> Sept 2005 – Dec 2014; 519 eligible LM patients.",
      "<b>Diagnosis:</b> positive CSF cytology, MRI showing LM, or clinical judgement.",
      "<b>Analysis:</b> Kaplan–Meier + Cox regression for overall survival."],
      source="We included patients newly diagnosed with LM during a 10-year period, between September 2005 and December 2014. ... Diagnosis of LM was made via positive CSF cytology (malignant cells), MRI scans showing LM, and/or the clinical judgment of physicians."),
    N, nxt()))

s.append(G.slide_figure("Cohort overview", "03 · 519 patients",
    G.figure(im("overview.png"),
      "The largest MRI-era LM series — median overall survival just 3 months.",
      "The big picture",
      ["519 LM patients over 10 years",
       "Median age 56, median KPS 60",
       "Median overall survival 3 months"],
      source="A total of 519 patients were enrolled ... the median age of LM onset was 56 years ... the median KPS at LM diagnosis was 60 ... Median overall survival was 3 months.",
      zoom_img=im("overview.png")),
    N, nxt()))

s.append(G.slide_figure("Primary tumors", "04 · Where LM comes from",
    G.figure(im("primary.png"),
      "Lung cancer accounted for 64% — most were NSCLC adenocarcinoma.",
      "An Asian distribution pattern",
      ["Lung 64% (n=334); NSCLC adenocarcinoma most common",
       "Breast 18%, GI 8% (colorectal only 5 of 519)",
       "Western cohorts are breast-predominant — an ethnic difference"],
      source="the most common primary tumor was lung cancer (n=334, 64%) followed by breast cancer (n=96, 18%) and gastrointestinal cancer (n=39, 8%). ... previous studies on LM in Western countries found that breast cancer was the most common primary solid tumor.",
      zoom_img=im("primary_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Presenting symptoms", "05 · Clinical picture",
    G.figure(im("symptoms3.png"),
      "Cerebral symptoms (headache) predominated; only 2% were asymptomatic (incidental).",
      "Reflects multifocal neuraxis involvement",
      ["Cerebral symptoms (headache) 79%",
       "Posterior fossa / cranial nerves 29%; spinal 13%",
       "2% asymptomatic — found incidentally on screening"],
      source="The most common clinical presentations were cerebral symptoms such as headache (79%), followed by posterior fossa symptoms including various cranial neuropathies (29%) and spinal cord/root symptoms (13%). Eleven (2%) patients were asymptomatic at diagnosis.",
      zoom_img=im("symptoms3.png")),
    N, nxt()))

s.append(G.slide_figure("How LM was diagnosed", "05 · Diagnosis",
    G.figure(im("diagnosis3.png"),
      "MRI alone diagnosed 35%, CSF alone 22% — the two tests are complementary.",
      "MRI and CSF are complementary",
      ["42% needed both tests positive to confirm",
       "35% MRI-only positive vs 22% CSF-only positive",
       "Neither test alone is sufficient — combine them"],
      source="The diagnosis of LM was established by both CSF cytology and MRI in 42% of the 519 cases, by CSF cytology alone in 22%, and by MRI alone in 35%.",
      zoom_img=im("diagnosis3_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("CSF profile", "05 · CSF findings",
    G.figure(im("csf.png"),
      "Malignant cytology in 68%; elevated protein in 59% — protein carries prognostic weight.",
      "Typical CSF changes",
      ["Malignant cytology 68%",
       "Elevated protein (>50 mg/dl) 59%",
       "Pleocytosis 46%; raised opening pressure 38%"],
      source="Cytology was malignant in 68%, opening pressure was increased in 38%, leucocytes were elevated in 46%, protein was elevated in 59%, and glucose was decreased in 25%.",
      zoom_img=im("csf.png")),
    N, nxt()))

s.append(G.slide_figure("Median survival by treatment", "06 · Treatment & survival",
    G.figure(im("survival_tx.png"),
      "Chemo + radiation gave the longest median survival (5 months); supportive care 1 month.",
      "Combined therapy did best",
      ["Chemo + radiation → 5 months (the longest)",
       "Chemo or RT alone → 3 months each",
       "Best supportive care alone → 1 month (p<0.001)"],
      source="Patients treated with both chemotherapy and radiation (5 months) revealed the highest median overall survival than patients treated with chemotherapy (3 months), radiotherapy alone (3 months), or best supportive care (1 month) (p < 0.001).",
      zoom_img=im("survival_tx_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Overall survival", "07 · Survival",
    G.figure(im("fig1_KM_overall.png"),
      "Fig 1: whole cohort — median survival 3 months (95% CI 2.7–3.3); 506/519 died.",
      "Median survival: 3 months",
      ["Whole-cohort median OS 3 months (95% CI 2.7–3.3)",
       "6-month survival 28%; 1-year survival 10%",
       "97% (506/519) had died at last follow-up"],
      source="Median overall survival for the entire cohort was 3 months (95% confidence interval 2.7–3.3 months). ... The 6-month survival rate was 28% ... The 1-year survival rate was 10%.",
      zoom_img=im("fig1_KM_overall_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Survival by lung histology", "07 · Lung subtypes",
    G.figure(im("fig3_KM_lung.png"),
      "Fig 3: NSCLC 3 months vs SCLC 1 month (log-rank p<0.001).",
      "NSCLC outlives SCLC",
      ["NSCLC median survival 3 months",
       "SCLC only 1 month (p<0.001)",
       "The only significant within-lung difference"],
      source="the median overall survival for patients with non-small cell lung cancer was 3 months compared to 1 month for patients with small cell lung cancer (p < 0.001).",
      zoom_img=im("fig3_KM_lung.png")),
    N, nxt()))

s.append(G.slide_figure("Prognostic factors", "08 · What predicts survival",
    G.figure(im("prognostic.png"),
      "Three factors stayed significant on multivariate analysis.",
      "Three factors that matter",
      ["KPS ≥ 70 → HR 0.6 (p<0.001)",
       "CSF protein ≤ 50 mg/dl → HR 0.7 (p=0.002)",
       "Active treatment → HR 0.5 (p<0.001)"],
      source="CSF protein level ≤50 mg/dl, KPS ≥70 at the time of LM diagnosis, and the application of active treatment continued to be significant upon multivariate analysis.",
      zoom_img=im("prognostic_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_content("Discussion", "09 · Interpretation",
    G.card([
      "<b>Median 3 months</b> is consistent with MRI-era reports (0.7–4.8 months).",
      "<b>Asian vs Western:</b> lung-predominant here vs breast-predominant in the West.",
      "<b>CSF protein ≤ 50</b> is an independent, low-cost prognostic marker.",
      "<b>Clinically:</b> reserve vigorous treatment for good-performance-status patients."],
      source="median survival was 3 months, within the range of previous reports performed in the MRI era (0.7–4.8 months). ... our case series showed that lung cancer was the most common type of primary solid tumor. In contrast, previous studies on LM in Western countries found that breast cancer was the most common ... it seems clinically appropriate to reserve vigorous treatment for patients of relatively good performance status."),
    N, nxt()))

s.append(G.slide_content("Conclusions", "11 · Bottom line",
    G.card([
      "Largest MRI-era LM cohort: median survival still only 3 months.",
      "Favorable factors: <b>KPS ≥ 70, CSF protein ≤ 50, and active treatment</b>.",
      "MRI and CSF cytology are complementary — use both."],
      source="despite enhanced diagnosis via MRI and active treatment, the median survival of patients with LM remained only 3 months. A high KPS and normal CSF protein level at the time of LM diagnosis were shown to be favorable prognostic factors upon treatment.")
    + G.keypoint("PEARL", "Good KPS + normal CSF protein → offer combined chemo-RT; otherwise prioritise comfort.", paraphrase=True,
      source="A high KPS and normal CSF protein level ... could be helpful in guiding therapeutic decisions."),
    N, nxt()))

s.append(G.slide_ending(meta,
    "LM prognosis stays poor (≈3 months) — KPS, CSF protein, and active treatment identify who benefits."))

doc = G.build_html(meta, "\n".join(s), primary="#1B4D3E", accent="#B4530A")
hp = os.path.join(OUT, "presentation.html")
with open(hp, "w", encoding="utf-8") as fo: fo.write(doc)
print("wrote", hp)
G.make_portable(hp, IMG, os.path.join(OUT, "presentation_portable.html"))
