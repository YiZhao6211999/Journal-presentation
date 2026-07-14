"""Paper 1 HTML — Taylor et al. Mayo Clinic LM in CRC. (English)"""
import os, sys
BUILD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BUILD)
import html_gen as G

ROOT = os.path.dirname(BUILD)
OUT  = os.path.join(ROOT, "mayo_LM_CRC_website")
IMG  = os.path.join(OUT, "presentation_images")
def im(f): return f"presentation_images/{f}"

PRES = "Y2 趙毅"; SUP = "VS 藍苑慈"
meta = dict(title="Leptomeningeal Carcinomatosis in Colorectal Cancer: The Mayo Clinic Experience",
    authors="Taylor G, Karlin N, Halfdanarson TR, Coppola K, Grothey A.",
    journal="Clinical Colorectal Cancer · 2018;17(2):e183–e187",
    occasion="Journal Reading · Morning Conference",
    tags=["Retrospective case series", "LOE IV", "n = 9", "15-year cohort"],
    presenter=PRES, supervisor=SUP)

OUTLINE = ["Background — why LM matters", "Aim & Methods", "How rare is it?",
           "Survival after LM", "Clinical presentation", "Diagnosis & treatment",
           "Course & literature", "Conclusions & take-home"]

s = []; N = 14; i = [1]
def nxt(): i[0]+=1; return i[0]
meta["N"] = N
s.append(G.slide_title(meta))
s.append(G.slide_outline(OUTLINE, N, nxt()))

# Background
s.append(G.slide_content("Background", "01 · Why LM matters",
    G.card([
      "<b>LM</b> = neoplastic meningitis — malignant seeding of the pia–arachnoid and CSF.",
      "Common in <b>breast, non-small-cell lung, melanoma</b> → 5–25%.",
      'In colorectal cancer the incidence is <span class="sig">&lt; 1%</span> — very poorly described.',
      "<b>Gadolinium T1 MRI</b> is the most sensitive diagnostic tool."],
      source="Most commonly arising from breast, non–small-cell lung cancer, and melanoma with a frequency of 5% to 25%, its incidence in colorectal cancer (CRC) is far less than 1%.")
    + G.keypoint("GAP", "Almost no data guide the course or management of LM in CRC.",
      source="There remains a paucity of literature with regard to the course and management of LM in colorectal cancers (CRCs)."),
    N, nxt()))

# Aim & methods
s.append(G.slide_content("Aim & Methods", "02 · Study design",
    G.card([
      "<b>Aim:</b> estimate incidence, clinical course &amp; outcome of LM in CRC.",
      "<b>Design:</b> single-centre retrospective chart review, Mayo Clinic.",
      "<b>Period:</b> all CRC primaries diagnosed 2000–2014 (n = 17,095).",
      "<b>LM defined by</b> imaging, pathology, or CSF cytology.",
      "<b>93 records screened → 9 confirmed CRC-LM cases analyzed.</b>"],
      source="LM in CRC primary cases between 2000 and 2014 were identified in the Mayo Clinic databases. The charts were retrospectively reviewed. ... The medical record review yielded 93 unique cases ... Nine cases were included in the analysis."),
    N, nxt()))

# Incidence figure + spotlight
s.append(G.slide_figure("How rare is it?", "03 · Incidence",
    G.figure(im("incidence.png"),
      "Only 10 leptomeningeal metastases among 17,095 colorectal primaries over 15 years.",
      "0.058% — the largest CRC-LM series",
      ["<b>10 / 17,095</b> CRC primaries developed LM",
       "<b>9 cases</b> analyzable across 15 years",
       "The <b>largest published CRC-LM series</b> to date"],
      source="From 17,095 cases of colorectal cancer recorded at our institution between the years of 2000 and 2014, 10 (0.058%) patients with LM were identified.",
      zoom_img=im("incidence_zoomcrop.png")),
    N, nxt()))

# Survival figure + spotlight
s.append(G.slide_figure("Survival after LM", "04 · Outcome",
    G.figure(im("survival_drop.png"),
      "Median OS after CRC diagnosis 25.7 months — but only 7 weeks after LM is diagnosed.",
      "7 weeks — survival collapses after LM",
      ["Median survival after LM <b>= 7 weeks</b> (range 2–39)",
       "vs <b>25.7 months</b> median OS from CRC diagnosis",
       "One outlier survived 39 weeks (spine RT + regorafenib)"],
      source="Median survival after LM diagnosis was 7 weeks (range, 2-39 weeks). ... Median overall survival (OS) after diagnosis of CRC was 25.7 months.",
      zoom_img=im("survival_drop_zoomcrop.png")),
    N, nxt()))

# Symptoms figure + spotlight
s.append(G.slide_figure("Clinical presentation", "05 · Symptoms",
    G.figure(im("symptoms.png"),
      "Symptoms tracked the anatomical site; 3 patients also had parenchymal brain metastases.",
      "Symptoms mirror the site of disease",
      ["<b>Intracranial</b> → headache, cranial-nerve palsy, vision change",
       "<b>Spinal</b> → leg weakness, gait ataxia, incontinence",
       "<b>2 of 9 were asymptomatic</b> — found incidentally on imaging"],
      source="Patients presented with a variety of symptoms, which corresponded to site of the lesions. ... not all patients had neurologic findings, with LM lesions found incidentally in 2 cases.",
      zoom_img=im("symptoms_zoomcrop.png")),
    N, nxt()))

# Diagnosis & treatment
s.append(G.slide_content("Diagnosis & Treatment", "06 · Management",
    G.card([
      "<b>Diagnosis:</b> all 9 by MRI; 3 had CSF studies (1 malignant, all ↑ protein).",
      "<b>Radiotherapy:</b> 7 / 9 (78%) — WBRT for intracranial, focal RT for spine.",
      "<b>Systemic therapy:</b> 3 continued chemo after LM (FOLFOX, regorafenib, Ra-223).",
      '<span class="sig">No patient received intrathecal chemotherapy.</span>'],
      source="All patients were diagnosed with MRI ... 7 of the 9 receiving either targeted spine radiation or whole brain radiation. Three patients received systemic therapy for CRC after diagnosis of LM. No intrathecal chemotherapy was used.")
    + G.highlight("Intent:", "radiotherapy was <b>palliative</b> — to control neurologic symptoms, not to cure.",
      source="Intent was palliative.", paraphrase=True),
    N, nxt()))

# Course table figure + spotlight
s.append(G.slide_figure("Course & outcome", "06 · Course",
    G.figure(im("course.png"),
      "Table 3 (selected patients): treatment was overwhelmingly palliative; median survival 7 weeks.",
      "Treatment was almost entirely palliative",
      ["Most received only WBRT or spine RT",
       "One patient had hospice alone → survived 2 weeks",
       "Survival outliers had added systemic therapy (39 / 25 weeks)"],
      source="Nearly all patients underwent treatment for LM ... Median survival after LM diagnosis was 7 weeks (range, 2-39 weeks).",
      zoom_img=im("course.png")),
    N, nxt()))

# Discussion incidence comparison
s.append(G.slide_figure("Discussion — a rising signal", "07 · Discussion",
    G.figure(im("incidence_cmp.png"),
      "Higher than MD Anderson's 0.023% (Giglio 2005) — better MRI + longer CRC survival.",
      "Two reasons detection is rising",
      ["More sensitive MRI → detects more LM",
       "Longer overall CRC survival → more patients live to develop LM",
       "Consistent with Yust-Katz (2013) genitourinary series"],
      source="Giglio et al reported 10 cases in 43,761 patients with CRC, a frequency of 0.023%. At our institution, the frequency was slightly higher at ... 0.058%. Explanations ... include better detection methods, with more sensitive MRI ... and longer OS after diagnosis of CRC.",
      zoom_img=im("incidence_cmp.png")),
    N, nxt()))

# Treatment inferences
s.append(G.slide_content("Discussion — treatment inferences", "07 · Discussion",
    G.card([
      "<b>Mack et al. (2016):</b> reserve intrathecal chemo for diffuse, non-nodular LM only.",
      "<b>Le Rhun et al. (2013):</b> intrathecal therapy — toxicity often outweighs benefit.",
      "<b>Irinotecan &amp; capecitabine</b> cross the blood-brain barrier — untested in CRC-LM.",
      "<b>Patient 9:</b> concurrent lung adenocarcinoma → consider a 2nd-primary search."],
      source="Mack et al ... suggest reserving intrathecal chemotherapy for cases of diffuse, nonadherent LM only ... Irinotecan and capecitabine ... can be considered given their ability to cross the blood-brain barrier ... this raises the question of whether a search for second primary neoplasms should be considered when LM is diagnosed in CRC."),
    N, nxt()))

# Limitations
s.append(G.slide_content("Limitations & appraisal", "08 · Appraisal",
    G.card([
      '<span class="sig">Retrospective, single-centre, only 9 patients — no control group.</span>',
      "LM may be <b>under-diagnosed</b> when large parenchymal lesions dominate attention.",
      "<b>Take-away 1:</b> LM is a rare, late, ominous event in CRC.",
      "<b>Take-away 2:</b> most patients get palliative RT; supportive care is reasonable."],
      source="To our knowledge, this is the single largest published series ... there remains the possibility that LM is often overlooked, and therefore underdiagnosed."),
    N, nxt()))

# Conclusions
s.append(G.slide_content("Conclusions", "09 · Bottom line",
    G.card([
      "Largest CRC-LM series: incidence <b>0.058%</b>, median survival <b>7 weeks</b>.",
      "<b>Diagnosis:</b> gadolinium MRI ± CSF cytology.",
      "<b>Management:</b> palliative — RT controls symptoms, not survival.",
      "Consider BBB-penetrating agents; a 2nd-primary search in selected cases."],
      source="LM continues to portend a poor prognosis, with median OS after diagnosis only 7 weeks ... Based on our analysis, supportive care remains a sensible option [for] the management of LM in CRC.")
    + G.keypoint("PEARL", "New neurologic symptoms in metastatic CRC → think LM; MRI early, treat to comfort.",
      paraphrase=True, source="A low threshold for MRI in metastatic CRC with new neurologic symptoms enables earlier, palliative-focused management."),
    N, nxt()))

s.append(G.slide_ending(meta,
    "LM in CRC is rare and rapidly fatal (≈7 weeks) — diagnose early with MRI, manage palliatively."))

htmldoc = G.build_html(meta, "\n".join(s))
hp = os.path.join(OUT, "presentation.html")
with open(hp, "w", encoding="utf-8") as fo: fo.write(htmldoc)
print("wrote", hp, "slides:", i[0])
G.make_portable(hp, IMG, os.path.join(OUT, "presentation_portable.html"))
