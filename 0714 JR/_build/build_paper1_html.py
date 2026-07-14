"""Paper 1 HTML — Taylor et al. Mayo Clinic LM in CRC."""
import os, sys
BUILD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BUILD)
import html_gen as G

ROOT = os.path.dirname(BUILD)
OUT  = os.path.join(ROOT, "mayo_LM_CRC_website")
IMG  = os.path.join(OUT, "presentation_images")
def im(f): return f"presentation_images/{f}"

PRES = "PGY2 趙毅 (Chao Yi)"; SUP = "VS 陳慶恩"
meta = dict(title="Leptomeningeal Carcinomatosis in Colorectal Cancer: The Mayo Clinic Experience",
    authors="Taylor G, Karlin N, Halfdanarson TR, Coppola K, Grothey A.",
    journal="Clinical Colorectal Cancer · 2018;17(2):e183–e187",
    occasion="Journal Reading · 晨會報告",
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
s.append(G.slide_content("Background", "01 · 為什麼重要",
    G.card([
      "<b>LM</b> = neoplastic meningitis — 惡性細胞散佈到 pia–arachnoid 與腦脊髓液 (CSF)。",
      "常見於 <b>breast、non-small-cell lung、melanoma</b> → 發生率 5–25%。",
      '在大腸直腸癌 (CRC) 發生率 <span class="sig">&lt; 1%</span>，文獻極少。',
      "Gadolinium T1 MRI 是最敏感的診斷工具。"],
      source="Most commonly arising from breast, non–small-cell lung cancer, and melanoma with a frequency of 5% to 25%, its incidence in colorectal cancer (CRC) is far less than 1%.")
    + G.keypoint("GAP", "幾乎沒有資料能指引 CRC-LM 的病程與治療。",
      source="There remains a paucity of literature with regard to the course and management of LM in colorectal cancers (CRCs).", paraphrase=True),
    N, nxt()))

# Aim & methods
s.append(G.slide_content("Aim & Methods", "02 · 研究設計",
    G.card([
      "<b>目的:</b> 估算 CRC-LM 發生率、描述病程與預後。",
      "<b>設計:</b> 單中心回溯性病歷回顧 (Mayo Clinic)。",
      "<b>期間:</b> 2000–2014 所有 CRC 原發 (n = 17,095)。",
      "<b>LM 診斷:</b> 影像、病理、或 CSF cytology。",
      '篩檢 93 筆病歷 → <b>9 例</b> 確診 CRC-LM 納入分析。'],
      source="LM in CRC primary cases between 2000 and 2014 were identified in the Mayo Clinic databases. The charts were retrospectively reviewed. ... The medical record review yielded 93 unique cases ... Nine cases were included in the analysis."),
    N, nxt()))

# Incidence figure + spotlight
s.append(G.slide_figure("How rare is it?", "03 · 發生率",
    G.figure(im("incidence.png"),
      "只有 10 例 LM，出自 15 年間 17,095 例 CRC 原發。",
      "0.058% — 史上最大的 CRC-LM 系列",
      ["<b>10 / 17,095</b> CRC 原發發生 LM",
       "<b>9 例</b> 可分析，橫跨 15 年",
       "為<b>目前最大的 CRC-LM 系列</b>"],
      source="From 17,095 cases of colorectal cancer recorded at our institution between the years of 2000 and 2014, 10 (0.058%) patients with LM were identified.",
      zoom_img=im("incidence_zoomcrop.png")),
    N, nxt()))

# Survival figure + spotlight
s.append(G.slide_figure("Survival after LM", "04 · 預後",
    G.figure(im("survival_drop.png"),
      "CRC 診斷後中位存活 25.7 個月 — 但 LM 診斷後僅 7 週。",
      "7 週 — LM 出現後存活急遽崩落",
      ['LM 後中位存活 <b>= 7 週</b>（範圍 2–39 週）',
       'vs CRC 診斷後 <b>25.7 個月</b>',
       "一例存活 39 週（spine RT + regorafenib）"],
      source="Median survival after LM diagnosis was 7 weeks (range, 2-39 weeks). ... Median overall survival (OS) after diagnosis of CRC was 25.7 months.",
      zoom_img=im("survival_drop_zoomcrop.png")),
    N, nxt()))

# Symptoms figure + spotlight
s.append(G.slide_figure("Clinical presentation", "05 · 臨床表現",
    G.figure(im("symptoms.png"),
      "症狀對應解剖位置；3 例同時有腦實質轉移。",
      "症狀反映病灶位置",
      ["<b>顱內</b> → 頭痛、腦神經麻痺、視力改變",
       "<b>脊髓</b> → 下肢無力、步態不穩、大小便失禁",
       '<b>9 例中有 2 例無症狀</b>，影像意外發現'],
      source="Patients presented with a variety of symptoms, which corresponded to site of the lesions. ... not all patients had neurologic findings, with LM lesions found incidentally in 2 cases.",
      zoom_img=im("symptoms_zoomcrop.png")),
    N, nxt()))

# Diagnosis & treatment
s.append(G.slide_content("Diagnosis & Treatment", "06 · 診斷與治療",
    G.card([
      "<b>診斷:</b> 9 例全靠 MRI；3 例做 CSF（1 例惡性細胞，全部蛋白升高）。",
      '<b>放療:</b> 7/9 (78%) — 顱內 WBRT、脊髓 focal RT。',
      "<b>全身治療:</b> 3 例 LM 後續用 FOLFOX / regorafenib / Ra-223。",
      '<span class="sig">無任何一例接受 intrathecal chemotherapy。</span>'],
      source="All patients were diagnosed with MRI ... 7 of the 9 receiving either targeted spine radiation or whole brain radiation. Three patients received systemic therapy for CRC after diagnosis of LM. No intrathecal chemotherapy was used.")
    + G.highlight("目的:", "放療是<b>緩和性</b> — 控制神經症狀，並非治癒。",
      source="Intent was palliative.", paraphrase=True),
    N, nxt()))

# Course table figure + spotlight
s.append(G.slide_figure("Course & outcome", "06 · 病程",
    G.figure(im("course.png"),
      "Table 3（選取病人）：治療以緩和為主，中位存活 7 週。",
      "治療幾乎全為緩和性",
      ["多數僅 WBRT 或 spine RT",
       "1 例僅 hospice → 存活 2 週",
       "存活離群值靠合併全身治療（39 / 25 週）"],
      source="Nearly all patients underwent treatment for LM ... Median survival after LM diagnosis was 7 weeks (range, 2-39 weeks).",
      zoom_img=im("course.png")),
    N, nxt()))

# Discussion incidence comparison
s.append(G.slide_figure("Discussion — a rising signal", "07 · 討論",
    G.figure(im("incidence_cmp.png"),
      "高於 MD Anderson 的 0.023%（Giglio 2005）— MRI 更靈敏 + CRC 存活更長。",
      "偵測率上升的兩個原因",
      ["MRI 靈敏度提升 → 偵測更多 LM",
       "CRC 整體存活延長 → 更多人活到出現 LM",
       "與 Yust-Katz (2013) 泌尿系列推論一致"],
      source="Giglio et al reported 10 cases in 43,761 patients with CRC, a frequency of 0.023%. At our institution, the frequency was slightly higher at ... 0.058%. Explanations ... include better detection methods, with more sensitive MRI ... and longer OS after diagnosis of CRC.",
      zoom_img=im("incidence_cmp.png")),
    N, nxt()))

# Treatment inferences
s.append(G.slide_content("Discussion — treatment inferences", "07 · 討論",
    G.card([
      "<b>Mack et al. (2016):</b> intrathecal 只保留給 diffuse、非結節型 LM。",
      "<b>Le Rhun et al. (2013):</b> intrathecal 常毒性大於益處。",
      "<b>Irinotecan & capecitabine</b> 可穿越 BBB — 在 CRC-LM 尚未被研究。",
      "<b>Patient 9:</b> 合併肺腺癌 → LM 時應考慮尋找第二原發癌。"],
      source="Mack et al ... suggest reserving intrathecal chemotherapy for cases of diffuse, nonadherent LM only ... Irinotecan and capecitabine ... can be considered given their ability to cross the blood-brain barrier ... this raises the question of whether a search for second primary neoplasms should be considered when LM is diagnosed in CRC."),
    N, nxt()))

# Limitations
s.append(G.slide_content("Limitations & appraisal", "08 · 侷限",
    G.card([
      '<span class="sig">回溯性、單中心、僅 9 人，無對照組。</span>',
      "當大顆腦實質病灶存在時，LM 可能被忽略而<b>低估</b>。",
      "<b>重點 1:</b> LM 是 CRC 罕見、晚期、預後極差的事件。",
      "<b>重點 2:</b> 多數病人接受緩和放療；supportive care 合理。"],
      source="To our knowledge, this is the single largest published series ... there remains the possibility that LM is often overlooked, and therefore underdiagnosed."),
    N, nxt()))

# Conclusions
s.append(G.slide_content("Conclusions", "09 · 結論",
    G.card([
      "最大 CRC-LM 系列：發生率 <b>0.058%</b>，中位存活 <b>7 週</b>。",
      "<b>診斷:</b> gadolinium MRI ± CSF cytology。",
      "<b>治療:</b> 緩和為主 — 放療控制症狀，非延長存活。",
      "可考慮 BBB 穿透藥物；特定病人尋找第二原發癌。"],
      source="LM continues to portend a poor prognosis, with median OS after diagnosis only 7 weeks ... Based on our analysis, supportive care remains a sensible option [for] the management of LM in CRC.")
    + G.keypoint("PEARL", "轉移性 CRC 出現新神經症狀 → 想到 LM；早做 MRI，以緩和為目標。",
      paraphrase=True, source="A low threshold for MRI in metastatic CRC with new neurologic symptoms enables earlier, palliative-focused management."),
    N, nxt()))

s.append(G.slide_ending(meta,
    "LM in CRC 罕見且快速致命（≈7 週）— 早期以 MRI 診斷，緩和性處置。"))

htmldoc = G.build_html(meta, "\n".join(s))
hp = os.path.join(OUT, "presentation.html")
with open(hp, "w", encoding="utf-8") as f: f.write(htmldoc)
print("wrote", hp, "slides:", i[0])
G.make_portable(hp, IMG, os.path.join(OUT, "presentation_portable.html"))
