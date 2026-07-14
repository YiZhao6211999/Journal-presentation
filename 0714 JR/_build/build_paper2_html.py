"""Paper 2 HTML — Hayakawa et al. CRC-LM case report + review."""
import os, sys
BUILD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BUILD)
import html_gen as G

ROOT = os.path.dirname(BUILD)
OUT  = os.path.join(ROOT, "case_LM_CRC_FOLFOX_website")
IMG  = os.path.join(OUT, "presentation_images")
def im(x): return f"presentation_images/{x}"

PRES = "PGY2 趙毅 (Chao Yi)"; SUP = "VS 陳慶恩"
meta = dict(title="Leptomeningeal Metastasis from Colorectal Cancer Treated with FOLFOX plus Bevacizumab: A Case Report",
    authors="Hayakawa T, Nakamura Y, Masuda H, Takahashi G, Matsutani T, Yoshida H.",
    journal="Journal of Nippon Medical School · Advance Publication 2025",
    occasion="Journal Reading · 晨會報告",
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

s.append(G.slide_content("Background", "01 · 為什麼重要",
    G.card([
      "<b>LM</b> = 惡性細胞浸潤 pia mater 與 arachnoid，約占癌症病人 5%。",
      "近年 melanoma、肺癌、晚期乳癌越來越常見。",
      '<span class="sig">在大腸直腸癌極罕見 — 且每個報告病例預後都很差。</span>',
      "本文：一個快速致命的病例 + 17 例英文文獻回顧。"],
      source="Leptomeningeal metastasis (LM), defined as malignant infiltration of the pia mater and arachnoid membrane, develops in approximately 5% of patients with cancer and has a poor prognosis and limited treatment options. ... in the few case reports that have described LM from colorectal cancer, all patients had poor outcomes.")
    + G.keypoint("AIM", "示範當腦部影像正常時，如何懷疑並診斷 LM。", paraphrase=True,
      source="In patients with cancer who exhibit central nervous system symptoms without abnormal imaging findings, LM should be considered even if the primary tumor is in the transverse colon."),
    N, nxt()))

s.append(G.slide_figure("Case — presentation", "02 · 63 歲男性",
    G.figure(im("fig1_CT.png"),
      "Fig 1：顯影 CT — 橫結腸壁增厚、管腔狹窄、多發淋巴結腫大。",
      "初始表現 — 大腸阻塞",
      ["便秘 + 食慾不振 → 大腸阻塞",
       "橫結腸壁增厚、管腔狹窄",
       "腹主動脈旁與鎖骨上淋巴結腫大"],
      source="Contrast-enhanced CT of the abdomen revealed wall-thickening in the transverse colon, with a narrowed lumen and multiple lymphadenopathies (Fig. 1A,B). ... the para-aortic and supraclavicular lymph nodes were swollen.",
      zoom_img=im("fig1_CT.png")),
    N, nxt()))

s.append(G.slide_content("Staging & molecular profile", "02 · 分期與分子",
    G.card([
      "<b>病理:</b> poorly-differentiated adenocarcinoma，橫結腸。",
      "<b>分期:</b> T4aN2bM1b (IVB)；CEA 62.9、CA19-9 1995.8 皆升高。",
      '<b>分子:</b> RAS wild-type、<span class="sig">BRAF-mutant</span>、UGT1A1 heterozygous。'],
      source="He was diagnosed with T4aN2bM1b stage IVB ... poorly differentiated adenocarcinoma of the transverse colon ... Further analysis revealed wild-type RAS, mutant BRAF, and heterozygous UGT1A1 in the tumor tissue.")
    + G.highlight("手術:", "緩和性部分結腸切除，接著全身性化療。", paraphrase=True,
      source="...underwent palliative partial colectomy. ... He received 5-fluorouracil-leucovorin-oxaliplatin (FOLFOX) plus bevacizumab chemotherapy."),
    N, nxt()))

s.append(G.slide_figure("Treatment & response", "03 · FOLFOX + bevacizumab",
    G.figure(im("fig3_CT_compare.png"),
      "Fig 3：4 個療程後鎖骨下與腹主動脈旁淋巴結縮小（箭頭）— 部分反應。",
      "全身性疾病有反應",
      ["淋巴結縮小（RECIST partial response）",
       "CEA 62.9 → 2.4；CA19-9 1995.8 → 25.2",
       "但 CNS compartment 即將惡化"],
      source="After four cycles of chemotherapy, the para-aortic and subclavian lymph node metastases showed a partial response ... Both CEA and CA19-9 levels decreased to levels below those before chemotherapy (2.4 and 25.2 U/mL, respectively).",
      zoom_img=im("fig3_CT_compare_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_content("Neurologic deterioration", "04 · 6 個療程後",
    G.card([
      "<b>入院:</b> 疲倦、食慾差 — 意識清楚、可行走、無腦膜刺激徵。",
      "<b>第 6 天:</b> 短暫失去意識；無頭痛或嘔吐。",
      '<span class="sig">發作越來越頻繁與延長，功能快速下降。</span>',
      "腫瘤標記再升：CEA 14.6、CA19-9 3299.8 — 全身影像仍正常。"],
      source="On day 6 after admission, he lost consciousness for a few minutes ... Thereafter, the frequency and duration of loss of consciousness increased ... Serum CEA and CA19-9 were markedly elevated at 14.6 and 3299.8 U/mL.")
    + G.keypoint("CLUE", "CNS 症狀 + 腦 CT/MRI 正常 → 不要停手，去採檢 CSF。", paraphrase=True,
      source="brain CT and MRI findings showed no evidence of cerebral hemorrhage or infarction ... A lumbar puncture was performed."),
    N, nxt()))

s.append(G.slide_figure("Brain imaging was negative", "05 · 診斷陷阱",
    G.figure(im("fig4_brain.png"),
      "Fig 4：顯影 CT (A) 與 FLAIR MRI (B) — 無腦轉移、無水腦。",
      "影像看起來正常",
      ["顯影 CT 與 simple MRI 皆無腦轉移",
       "無水腦、無腦室擴大",
       "簡單 MRI 不足 — 需 gadolinium 增強"],
      source="Contrast-enhanced CT (Fig. 4A) and simple MRI (Fig. 4B) did not suggest brain metastases, and there were no signs of hydrocephalus or ventricular enlargement. ... simple head MRI alone was insufficient in our patient, and gadolinium-enhanced MRI should have been performed.",
      zoom_img=im("fig4_brain.png")),
    N, nxt()))

s.append(G.slide_figure("CSF cytology confirms LM", "05 · 確診",
    G.figure(im("fig5_CSF_cytology.png"),
      "Fig 5：腰椎穿刺 CSF — 非典型腺癌細胞（Papanicolaou, ×400）。",
      "答案在 CSF 裡",
      ["CSF 中腺癌細胞 = 確診 LM",
       "simple MRI 漏掉了 → 應用 gadolinium",
       "入院後 3 週死於 cachexia"],
      source="A lumbar puncture was performed, and cytopathology of the cerebrospinal fluid (CSF) revealed adenocarcinoma cells (Fig. 5). ... Three weeks after admission to our hospital, the patient died of cachexia.",
      zoom_img=im("fig5_CSF_cytology_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Compartmental discordance", "06 · 關鍵觀察",
    G.figure(im("markers.png"),
      "FOLFOX + bevacizumab 控制了 extramedullary 病灶，卻控制不了 leptomeningeal compartment。",
      "同一治療、兩種結果",
      ["淋巴結（extramedullary）→ 反應良好",
       "腦脊髓（intramedullary）→ 進展",
       "腫瘤標記於 CNS 惡化時再度飆高"],
      source="use of FOLFOX and bevacizumab chemotherapy reduced extramedullary lesions but not intramedullary lesions.",
      zoom_img=im("markers.png")),
    N, nxt()))

s.append(G.slide_figure("Literature review — 17 cases", "07 · 全貌",
    G.figure(im("litreview.png"),
      "17 例英文文獻 CRC-LM 綜合（Table 1）。",
      "17 例告訴我們的規律",
      ["Signet-ring cell carcinoma 為主（53%）",
       "70% 男性，中位年齡 54 歲",
       "從神經症狀起中位存活 ≈ 7 週"],
      source="Seventeen cases of LM from colorectal cancer, including our case, have been reported in the English literature (Table 1). Among the 17 reported patients, 70% were men, and the median age was 54 years ... signet ring cell carcinoma (n = 9) ... median survival time, 7 weeks from onset of neurological symptoms.",
      zoom_img=im("litreview_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Diagnosis pearls — MRI vs CSF", "08 · 診斷要訣",
    G.figure(im("sensitivity.png"),
      "任一測試單獨都不完美 — 但只要有一個陽性，敏感度達 100%。",
      "兩者一起做 → 100%",
      ["Gadolinium MRI ≈ 82%",
       "CSF cytology ≈ 87%",
       "任一陽性 → 診斷率 100%"],
      source="MRI and CSF cytology showed diagnostic sensitivities of approximately 82% and 87%, respectively (Table 1). If either test result was positive, the diagnostic rate was set to 100%. ... Therefore, both examinations must be performed to accurately diagnose LM.",
      zoom_img=im("sensitivity_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_content("Molecular & treatment", "09 · 討論",
    G.card([
      "<b>BRAF mutation</b> 僅見於 ~6% 晚期 CRC — 預後差的亞群。",
      "<b>Cremolini et al. (2020):</b> BRAF-mutant CRC 首選 FOLFOX/FOLFOXIRI + bevacizumab。",
      "<b>Anti-VEGF 於 LM:</b> 乳癌有幫助（Wu 2015）— CRC-LM 未證實。",
      '<b>本例:</b> 化療縮小 extramedullary 但無法控制 CNS。'],
      source="BRAF mutations, which are rare in colorectal cancer (approximately 6% of all advanced colorectal cancers) ... A meta-analysis ... found that FOLFOX and bevacizumab chemotherapy was the optimal primary chemotherapy ... the efficacy of anti-VEGF therapy is unknown in cases of LM from colorectal cancer."),
    N, nxt()))

s.append(G.slide_content("Learning points", "10 · 學習重點",
    G.card([
      "任何癌症病人 CNS 症狀 + 影像正常 → 懷疑 LM。",
      "即使原發在橫結腸也可能散佈到腦膜。",
      "以 <b>gadolinium MRI + CSF cytology</b> 診斷，而非 simple MRI。",
      '<span class="sig">預後極差；早期診斷主要用於引導支持性治療。</span>'],
      source="In patients with cancer who exhibit central nervous system symptoms without abnormal imaging findings, LM should be considered even if the primary tumor is in the transverse colon. In such cases, cytological examination of cerebrospinal fluid and imaging studies should be conducted."),
    N, nxt()))

s.append(G.slide_content("Conclusions", "11 · 結論",
    G.card([
      "罕見 BRAF-mutant CRC-LM — CNS 症狀出現後 3 週內死亡。",
      "全身 FOLFOX + bevacizumab 控制淋巴結但控制不了 CSF compartment。",
      "腦影像無異常時，診斷關鍵在 CSF cytology。"],
      source="This rare case of LM originated from a poorly differentiated adenocarcinoma of the transverse colon. ... use of FOLFOX and bevacizumab chemotherapy reduced extramedullary lesions but not intramedullary lesions.")
    + G.keypoint("PEARL", "CRC 出現新神經症狀但腦 MRI 乾淨 → 採 CSF 並加做 gadolinium MRI。", paraphrase=True,
      source="both examinations must be performed to accurately diagnose LM."),
    N, nxt()))

s.append(G.slide_ending(meta,
    "CRC 病人腦影像正常但 CNS 症狀持續 — 想到 LM，採檢 CSF。"))

doc = G.build_html(meta, "\n".join(s), primary="#153E5C", accent="#C0392B")
hp = os.path.join(OUT, "presentation.html")
with open(hp, "w", encoding="utf-8") as fo: fo.write(doc)
print("wrote", hp)
G.make_portable(hp, IMG, os.path.join(OUT, "presentation_portable.html"))
