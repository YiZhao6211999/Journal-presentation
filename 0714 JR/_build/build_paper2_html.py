"""Paper 2 HTML — Hayakawa et al. CRC-LM case report + review. (English)"""
import os, sys
BUILD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BUILD)
import html_gen as G

ROOT = os.path.dirname(BUILD)
OUT  = os.path.join(ROOT, "case_LM_CRC_FOLFOX_website")
IMG  = os.path.join(OUT, "presentation_images")
def im(x): return f"presentation_images/{x}"

PRES = "Y2 趙毅"; SUP = "VS 藍苑慈"
meta = dict(title="Leptomeningeal Metastasis from Colorectal Cancer Treated with FOLFOX plus Bevacizumab: A Case Report",
    authors="Hayakawa T, Nakamura Y, Masuda H, Takahashi G, Matsutani T, Yoshida H.",
    journal="Journal of Nippon Medical School · Advance Publication 2025",
    occasion="Journal Reading · Morning Conference",
    tags=["Case report", "+ 17-case review", "BRAF-mutant", "LOE V"],
    presenter=PRES, supervisor=SUP)

OUTLINE = ["Background — LM in CRC", "Case: presentation & staging", "Treatment & response",
           "Neurologic deterioration", "Diagnosis: CSF cytology", "Literature review (17 cases)",
           "Diagnosis pearls", "Discussion & take-home"]

N = 16; i = [1]; meta["N"] = N
def nxt(): i[0]+=1; return i[0]
s = []
s.append(G.slide_title(meta))
s.append(G.slide_outline(OUTLINE, N, nxt()))

s.append(G.slide_content("Background", "01 · Why this case matters",
    G.card([
      "<b>LM</b> = malignant infiltration of pia mater &amp; arachnoid; ~5% of cancers.",
      "Increasingly seen in melanoma, lung, and advanced breast cancer.",
      '<span class="sig">In colorectal cancer LM is rare — and every reported case did poorly.</span>',
      "This report: a rapidly fatal case + a 17-case English-literature review."],
      source="Leptomeningeal metastasis (LM), defined as malignant infiltration of the pia mater and arachnoid membrane, develops in approximately 5% of patients with cancer and has a poor prognosis and limited treatment options. ... in the few case reports that have described LM from colorectal cancer, all patients had poor outcomes.")
    + G.keypoint("AIM", "Show how to suspect and diagnose LM when brain imaging looks normal.", paraphrase=True,
      source="In patients with cancer who exhibit central nervous system symptoms without abnormal imaging findings, LM should be considered even if the primary tumor is in the transverse colon."),
    N, nxt()))

s.append(G.slide_figure("Case — presentation", "02 · 63-year-old man",
    G.figure(im("fig1_CT.png"),
      "Fig 1: contrast CT — transverse-colon wall thickening, narrowed lumen, lymphadenopathy.",
      "Initial presentation — colonic obstruction",
      ["Constipation + appetite loss → colonic obstruction",
       "Transverse-colon wall thickening, narrowed lumen",
       "Swollen para-aortic and supraclavicular nodes"],
      source="Contrast-enhanced CT of the abdomen revealed wall-thickening in the transverse colon, with a narrowed lumen and multiple lymphadenopathies (Fig. 1A,B). ... the para-aortic and supraclavicular lymph nodes were swollen.",
      zoom_img=im("fig1_CT.png")),
    N, nxt()))

s.append(G.slide_content("Staging & molecular profile", "02 · Work-up",
    G.card([
      "<b>Pathology:</b> poorly-differentiated adenocarcinoma, transverse colon.",
      "<b>Stage:</b> T4aN2bM1b (IVB); CEA 62.9, CA19-9 1995.8 — both elevated.",
      '<b>Molecular:</b> RAS wild-type, <span class="sig">BRAF-mutant</span>, UGT1A1 heterozygous.'],
      source="He was diagnosed with T4aN2bM1b stage IVB ... poorly differentiated adenocarcinoma of the transverse colon ... Further analysis revealed wild-type RAS, mutant BRAF, and heterozygous UGT1A1 in the tumor tissue.")
    + G.highlight("Surgery:", "palliative partial colectomy, then systemic chemotherapy.", paraphrase=True,
      source="...underwent palliative partial colectomy. ... He received 5-fluorouracil-leucovorin-oxaliplatin (FOLFOX) plus bevacizumab chemotherapy."),
    N, nxt()))

s.append(G.slide_figure("Treatment & response", "03 · FOLFOX + bevacizumab",
    G.figure(im("fig3_CT_compare.png"),
      "Fig 3: subclavian & para-aortic nodes shrank after 4 cycles (arrows) — partial response.",
      "Systemic disease responded",
      ["Nodes regressed after 4 cycles (RECIST partial response)",
       "CEA 62.9 → 2.4; CA19-9 1995.8 → 25.2",
       "…yet the CNS compartment was about to progress"],
      source="After four cycles of chemotherapy, the para-aortic and subclavian lymph node metastases showed a partial response ... Both CEA and CA19-9 levels decreased to levels below those before chemotherapy (2.4 and 25.2 U/mL, respectively).",
      zoom_img=im("fig3_CT_compare_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_content("Neurologic deterioration", "04 · After 6 cycles",
    G.card([
      "<b>Admission:</b> fatigue &amp; anorexia — conscious, ambulatory, no meningism.",
      "<b>Day 6:</b> brief loss of consciousness; no headache or vomiting.",
      '<span class="sig">Episodes grew more frequent &amp; prolonged; function declined rapidly.</span>',
      "<b>Markers re-rose:</b> CEA 14.6, CA19-9 3299.8 — systemic imaging still clear."],
      source="On day 6 after admission, he lost consciousness for a few minutes ... Thereafter, the frequency and duration of loss of consciousness increased ... Serum CEA and CA19-9 were markedly elevated at 14.6 and 3299.8 U/mL.")
    + G.keypoint("CLUE", "CNS symptoms with a normal brain CT/MRI → don't stop — sample the CSF.", paraphrase=True,
      source="brain CT and MRI findings showed no evidence of cerebral hemorrhage or infarction ... A lumbar puncture was performed."),
    N, nxt()))

s.append(G.slide_figure("Brain imaging was negative", "05 · The diagnostic trap",
    G.figure(im("fig4_brain.png"),
      "Fig 4: contrast CT (A) & FLAIR MRI (B) — no brain metastasis, no hydrocephalus.",
      "Imaging looked normal",
      ["Contrast CT and simple MRI: no brain metastasis",
       "No hydrocephalus, no ventricular enlargement",
       "Simple MRI is insufficient — gadolinium enhancement is needed"],
      source="Contrast-enhanced CT (Fig. 4A) and simple MRI (Fig. 4B) did not suggest brain metastases, and there were no signs of hydrocephalus or ventricular enlargement. ... simple head MRI alone was insufficient in our patient, and gadolinium-enhanced MRI should have been performed.",
      zoom_img=im("fig4_brain.png")),
    N, nxt()))

s.append(G.slide_figure("CSF cytology confirms LM", "05 · Diagnosis",
    G.figure(im("fig5_CSF_cytology.png"),
      "Fig 5: lumbar-puncture CSF — atypical adenocarcinoma cells (Papanicolaou, ×400).",
      "The answer was in the CSF",
      ["Adenocarcinoma cells in CSF = definitive LM",
       "Simple MRI missed it → gadolinium should have been used",
       "Patient died of cachexia 3 weeks after admission"],
      source="A lumbar puncture was performed, and cytopathology of the cerebrospinal fluid (CSF) revealed adenocarcinoma cells (Fig. 5). ... Three weeks after admission to our hospital, the patient died of cachexia.",
      zoom_img=im("fig5_CSF_cytology_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Compartmental discordance", "06 · Key observation",
    G.figure(im("markers.png"),
      "FOLFOX + bevacizumab controlled extramedullary disease but not the leptomeningeal compartment.",
      "One therapy, two outcomes",
      ["Lymph nodes (extramedullary) → good response",
       "Leptomeninges (intramedullary) → progression",
       "Tumor markers surged again as the CNS progressed"],
      source="use of FOLFOX and bevacizumab chemotherapy reduced extramedullary lesions but not intramedullary lesions.",
      zoom_img=im("markers.png")),
    N, nxt()))

s.append(G.slide_figure("Literature review — 17 cases", "07 · Context",
    G.figure(im("litreview.png"),
      "Synthesis of all 17 English-literature CRC-LM cases (Table 1).",
      "What the 17 cases teach us",
      ["Signet-ring cell carcinoma dominates (53%)",
       "70% male, median age 54 years",
       "Median survival ≈ 7 weeks from neurologic onset"],
      source="Seventeen cases of LM from colorectal cancer, including our case, have been reported in the English literature (Table 1). Among the 17 reported patients, 70% were men, and the median age was 54 years ... signet ring cell carcinoma (n = 9) ... median survival time, 7 weeks from onset of neurological symptoms.",
      zoom_img=im("litreview_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Diagnosis pearls — MRI vs CSF", "08 · Diagnostic pearls",
    G.figure(im("sensitivity.png"),
      "Neither test alone is perfect — but if either is positive, sensitivity reaches 100%.",
      "Do both → 100%",
      ["Gadolinium MRI ≈ 82%",
       "CSF cytology ≈ 87%",
       "Either test positive → diagnostic rate 100%"],
      source="MRI and CSF cytology showed diagnostic sensitivities of approximately 82% and 87%, respectively (Table 1). If either test result was positive, the diagnostic rate was set to 100%. ... Therefore, both examinations must be performed to accurately diagnose LM.",
      zoom_img=im("sensitivity_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_content("Molecular & treatment", "09 · Discussion",
    G.card([
      "<b>BRAF mutation</b> occurs in only ~6% of advanced CRC — a poor-prognosis subgroup.",
      "<b>Cremolini et al. (2020):</b> FOLFOX/FOLFOXIRI + bevacizumab optimal for BRAF-mutant CRC.",
      "<b>Anti-VEGF in LM:</b> helped in breast cancer (Wu 2015) — unproven in CRC-LM.",
      "<b>This case:</b> chemo shrank extramedullary disease but not the CNS."],
      source="BRAF mutations, which are rare in colorectal cancer (approximately 6% of all advanced colorectal cancers) ... A meta-analysis ... found that FOLFOX and bevacizumab chemotherapy was the optimal primary chemotherapy ... the efficacy of anti-VEGF therapy is unknown in cases of LM from colorectal cancer."),
    N, nxt()))

s.append(G.slide_content("Learning points", "10 · Take-home",
    G.card([
      "Suspect LM in any cancer patient with CNS symptoms + normal imaging.",
      "Even a transverse-colon primary can seed the leptomeninges.",
      "Diagnose with <b>gadolinium MRI + CSF cytology</b> — not simple MRI.",
      '<span class="sig">Prognosis is dismal; early diagnosis mainly guides supportive care.</span>'],
      source="In patients with cancer who exhibit central nervous system symptoms without abnormal imaging findings, LM should be considered even if the primary tumor is in the transverse colon. In such cases, cytological examination of cerebrospinal fluid and imaging studies should be conducted."),
    N, nxt()))

s.append(G.slide_content("Conclusions", "11 · Bottom line",
    G.card([
      "Rare BRAF-mutant CRC-LM — fatal within 3 weeks of CNS onset.",
      "Systemic FOLFOX + bevacizumab controlled nodes but not the CSF compartment.",
      "Diagnosis hinges on CSF cytology when brain imaging is unremarkable."],
      source="This rare case of LM originated from a poorly differentiated adenocarcinoma of the transverse colon. ... use of FOLFOX and bevacizumab chemotherapy reduced extramedullary lesions but not intramedullary lesions.")
    + G.keypoint("PEARL", "New neuro symptoms + clear brain MRI in CRC → tap the CSF and add gadolinium MRI.", paraphrase=True,
      source="both examinations must be performed to accurately diagnose LM."),
    N, nxt()))

s.append(G.slide_ending(meta,
    "When brain imaging is normal but CNS symptoms persist in CRC — think LM, sample the CSF."))

doc = G.build_html(meta, "\n".join(s), primary="#153E5C", accent="#C0392B")
hp = os.path.join(OUT, "presentation.html")
with open(hp, "w", encoding="utf-8") as fo: fo.write(doc)
print("wrote", hp)
G.make_portable(hp, IMG, os.path.join(OUT, "presentation_portable.html"))
