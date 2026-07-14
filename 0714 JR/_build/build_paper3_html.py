"""Paper 3 HTML — Hyun et al. LM 519 cases."""
import os, sys
BUILD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BUILD)
import html_gen as G

ROOT = os.path.dirname(BUILD)
OUT  = os.path.join(ROOT, "LM_519_cases_website")
IMG  = os.path.join(OUT, "presentation_images")
def im(x): return f"presentation_images/{x}"

PRES = "PGY2 趙毅 (Chao Yi)"; SUP = "VS 陳慶恩"
meta = dict(title="Leptomeningeal Metastasis: Clinical Experience of 519 Cases",
    authors="Hyun J-W, Jeong IH, Joung A, Cho HJ, Kim S-H, Kim HJ.",
    journal="European Journal of Cancer · 2016;56:107–114",
    occasion="Journal Reading · 晨會報告",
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

s.append(G.slide_content("Background", "01 · 背景",
    G.card([
      "<b>LM</b> = 惡性細胞多灶散佈到腦膜與 CSF — 毀滅性併發症。",
      "隨癌症存活延長與 MRI 更靈敏，診斷越來越多。",
      '<span class="sig">先前系列樣本小或僅限單一腫瘤。</span>',
      "本研究：519 例 — MRI 時代最大的 LM 世代。"],
      source="Leptomeningeal metastasis (LM) is a devastating complication of systemic cancer, reflecting multifocal seeding of the leptomeninges and cerebrospinal fluid (CSF) by malignant cells. ... the results of previous studies were limited by small sample sizes and/or focusing on restricted primary tumor types.")
    + G.keypoint("AIM", "描述 LM 臨床特徵並找出有利的預後因子。", paraphrase=True,
      source="We sought to determine the clinical characteristics of such patients and identify favorable prognostic factors upon treatment."),
    N, nxt()))

s.append(G.slide_content("Methods", "02 · 方法",
    G.card([
      "<b>設計:</b> 單中心回溯性世代，韓國國家癌症中心。",
      "<b>期間:</b> 2005/9 – 2014/12；519 例符合條件。",
      "<b>診斷:</b> CSF cytology 陽性、MRI 顯示 LM、或臨床判斷。",
      "<b>分析:</b> Kaplan–Meier + Cox regression 分析總存活。"],
      source="We included patients newly diagnosed with LM during a 10-year period, between September 2005 and December 2014. ... Diagnosis of LM was made via positive CSF cytology (malignant cells), MRI scans showing LM, and/or the clinical judgment of physicians."),
    N, nxt()))

s.append(G.slide_figure("Cohort overview", "03 · 519 例",
    G.figure(im("overview.png"),
      "MRI 時代最大的 LM 系列 — 中位總存活僅 3 個月。",
      "整體概況",
      ["519 例 LM，橫跨 10 年",
       "中位年齡 56 歲，中位 KPS 60",
       "中位總存活 3 個月"],
      source="A total of 519 patients were enrolled ... the median age of LM onset was 56 years ... the median KPS at LM diagnosis was 60 ... Median overall survival was 3 months.",
      zoom_img=im("overview.png")),
    N, nxt()))

s.append(G.slide_figure("Primary tumors", "04 · 原發腫瘤",
    G.figure(im("primary.png"),
      "肺癌占 64% — 多為 NSCLC 腺癌。",
      "亞洲的分布特徵",
      ["肺癌 64%（n=334），NSCLC 腺癌最多",
       "乳癌 18%、腸胃道 8%（大腸僅 5 例）",
       "西方世代以乳癌為主 — 種族差異"],
      source="the most common primary tumor was lung cancer (n=334, 64%) followed by breast cancer (n=96, 18%) and gastrointestinal cancer (n=39, 8%). ... previous studies on LM in Western countries found that breast cancer was the most common primary solid tumor.",
      zoom_img=im("primary_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Presenting symptoms", "05 · 臨床表現",
    G.figure(im("symptoms3.png"),
      "以大腦症狀（頭痛）為主；僅 2% 無症狀（意外發現）。",
      "反映多灶神經軸侵犯",
      ["大腦症狀（頭痛）79%",
       "後顱窩 / 腦神經 29%；脊髓 13%",
       "2% 無症狀 — 篩檢時意外發現"],
      source="The most common clinical presentations were cerebral symptoms such as headache (79%), followed by posterior fossa symptoms including various cranial neuropathies (29%) and spinal cord/root symptoms (13%). Eleven (2%) patients were asymptomatic at diagnosis.",
      zoom_img=im("symptoms3.png")),
    N, nxt()))

s.append(G.slide_figure("How LM was diagnosed", "05 · 診斷方式",
    G.figure(im("diagnosis3.png"),
      "MRI 單獨診斷 35%、CSF 單獨 22% — 兩者互補。",
      "MRI 與 CSF 互補",
      ["42% 需兩者皆陽性才確診",
       "35% 僅 MRI 陽性 vs 22% 僅 CSF 陽性",
       "任一單獨都不足 — 應合併使用"],
      source="The diagnosis of LM was established by both CSF cytology and MRI in 42% of the 519 cases, by CSF cytology alone in 22%, and by MRI alone in 35%.",
      zoom_img=im("diagnosis3_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("CSF profile", "05 · CSF 發現",
    G.figure(im("csf.png"),
      "68% 惡性細胞學；59% 蛋白升高 — 蛋白具預後意義。",
      "CSF 的典型變化",
      ["惡性細胞學 68%",
       "蛋白升高（>50 mg/dl）59%",
       "白血球增多 46%、壓力升高 38%"],
      source="Cytology was malignant in 68%, opening pressure was increased in 38%, leucocytes were elevated in 46%, protein was elevated in 59%, and glucose was decreased in 25%.",
      zoom_img=im("csf.png")),
    N, nxt()))

s.append(G.slide_figure("Median survival by treatment", "06 · 治療與存活",
    G.figure(im("survival_tx.png"),
      "化療 + 放療存活最長（5 個月）；僅支持性治療 1 個月。",
      "合併治療最佳",
      ["化療 + 放療 → 5 個月（最長）",
       "單獨化療或放療 → 各 3 個月",
       "僅支持性治療 → 1 個月（p<0.001）"],
      source="Patients treated with both chemotherapy and radiation (5 months) revealed the highest median overall survival than patients treated with chemotherapy (3 months), radiotherapy alone (3 months), or best supportive care (1 month) (p < 0.001).",
      zoom_img=im("survival_tx_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Overall survival", "07 · 總存活",
    G.figure(im("fig1_KM_overall.png"),
      "Fig 1：整體世代 — 中位存活 3 個月（95% CI 2.7–3.3）；506/519 死亡。",
      "中位存活：3 個月",
      ["整體中位 OS 3 個月（95% CI 2.7–3.3）",
       "6 個月存活 28%；1 年存活 10%",
       "追蹤結束時 97%（506/519）已死亡"],
      source="Median overall survival for the entire cohort was 3 months (95% confidence interval 2.7–3.3 months). ... The 6-month survival rate was 28% ... The 1-year survival rate was 10%.",
      zoom_img=im("fig1_KM_overall_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_figure("Survival by lung histology", "07 · 肺癌分型",
    G.figure(im("fig3_KM_lung.png"),
      "Fig 3：NSCLC 3 個月 vs SCLC 1 個月（log-rank p<0.001）。",
      "NSCLC 優於 SCLC",
      ["NSCLC 中位存活 3 個月",
       "SCLC 僅 1 個月（p<0.001）",
       "肺癌內唯一顯著的組間差異"],
      source="the median overall survival for patients with non-small cell lung cancer was 3 months compared to 1 month for patients with small cell lung cancer (p < 0.001).",
      zoom_img=im("fig3_KM_lung.png")),
    N, nxt()))

s.append(G.slide_figure("Prognostic factors", "08 · 預後因子",
    G.figure(im("prognostic.png"),
      "三個因子在多變量分析中維持顯著。",
      "三個關鍵因子",
      ["KPS ≥ 70 → HR 0.6（p<0.001）",
       "CSF 蛋白 ≤ 50 mg/dl → HR 0.7（p=0.002）",
       "接受積極治療 → HR 0.5（p<0.001）"],
      source="CSF protein level ≤50 mg/dl, KPS ≥70 at the time of LM diagnosis, and the application of active treatment continued to be significant upon multivariate analysis.",
      zoom_img=im("prognostic_zoomcrop.png")),
    N, nxt()))

s.append(G.slide_content("Discussion", "09 · 討論",
    G.card([
      "<b>中位 3 個月</b> 與 MRI 時代報告（0.7–4.8 個月）一致。",
      "<b>亞洲 vs 西方:</b> 此處以肺癌為主，西方以乳癌為主。",
      "<b>CSF 蛋白 ≤ 50</b> 是獨立、低成本的預後標記。",
      '<b>臨床:</b> 積極治療保留給 performance status 較好的病人。'],
      source="median survival was 3 months, within the range of previous reports performed in the MRI era (0.7–4.8 months). ... our case series showed that lung cancer was the most common type of primary solid tumor. In contrast, previous studies on LM in Western countries found that breast cancer was the most common ... it seems clinically appropriate to reserve vigorous treatment for patients of relatively good performance status."),
    N, nxt()))

s.append(G.slide_content("Conclusions", "11 · 結論",
    G.card([
      "MRI 時代最大 LM 世代：中位存活仍僅 3 個月。",
      "有利因子：<b>KPS ≥ 70、CSF 蛋白 ≤ 50、積極治療</b>。",
      "MRI 與 CSF cytology 互補 — 應合併使用。"],
      source="despite enhanced diagnosis via MRI and active treatment, the median survival of patients with LM remained only 3 months. A high KPS and normal CSF protein level at the time of LM diagnosis were shown to be favorable prognostic factors upon treatment.")
    + G.keypoint("PEARL", "KPS 好 + CSF 蛋白正常 → 提供合併化放療；否則以緩和為主。", paraphrase=True,
      source="A high KPS and normal CSF protein level ... could be helpful in guiding therapeutic decisions."),
    N, nxt()))

s.append(G.slide_ending(meta,
    "LM 預後仍差（≈3 個月）— KPS、CSF 蛋白與積極治療能辨別誰會受益。"))

doc = G.build_html(meta, "\n".join(s), primary="#173A2E".replace("#173A2E", "#1B4D3E"), accent="#B4530A")
hp = os.path.join(OUT, "presentation.html")
with open(hp, "w", encoding="utf-8") as fo: fo.write(doc)
print("wrote", hp)
G.make_portable(hp, IMG, os.path.join(OUT, "presentation_portable.html"))
