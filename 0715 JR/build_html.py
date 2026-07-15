#!/usr/bin/env python3
"""Build the Leptomeningeal Carcinomatosis in CRC presentation website (HTML)."""
import base64, os, html

IMGDIR = "lepto_CRC_website/presentation_images"
OUT = "lepto_CRC_website"

def b64(name):
    with open(f"{IMGDIR}/{name}", "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()

IMAGES = ["title_header", "table1", "table2", "table3",
          "table1_zoom", "table2_zoom", "table3_zoom", "abstract"]

# ─── source excerpts (verbatim from the paper) ───
EX = {
 "background": "Leptomeningeal carcinomatosis (LM), or neoplastic meningitis, is an uncommon metastatic complication of solid tumor progression. Most commonly arising from breast, non–small-cell lung cancer, and melanoma with a frequency of 5% to 25%, its incidence in colorectal cancer (CRC) is far less than 1%. … Gadolinium-enhanced T1-weighted magnetic resonance imaging (MRI) remains the most sensitive imaging diagnostic tool, with LM defined by abnormal leptomeningeal enhancement or small subarachnoid nodules.",
 "methods": "The Cancer Registry identified all CRC primaries diagnosed between the years of 2000 and 2014 at our institution. … International Classification of Diseases, Ninth Revision code searches for “198.4: secondary malignant neoplasm of other parts of the nervous system” and “349.2: disorders of meninges, not elsewhere classified” … Inclusion criteria included histologically confirmed CRC and leptomeningeal disease diagnosed through imaging, pathology, or cytology. Exclusion criteria included any noncolorectal primary cancer and any nonleptomeningeal CNS metastasis, such as solitary parenchymal lesions or vertebral body lesions.",
 "results": "From 17,095 cases of colorectal cancer recorded at our institution between the years of 2000 and 2014, 10 (0.058%) patients with LM were identified. Nine cases were included in the analysis, as the tenth patient presented with an unknown oncologic history … Of the 9 patients, 5 were female, and the mean age at diagnosis of CRC was 57.1 years (range, 47-63 years). Four patients had metastatic disease at the time of initial CRC diagnosis. … Five of the 9 patients had parenchymal brain metastases as well as leptomeningeal disease.",
 "table1": "Initial therapies were standard of care treatments, including surgical resection, 5-fluorouracil-based chemotherapy regimens, and in some cases radiation (Table 1). For those with localized tumors at the time of initial diagnosis, the median time to distant metastasis was 15.5 months (range, 1.5-33 months). … The median time to diagnosis of LM from the initial diagnosis of CRC was 25.3 months (range, 0-68.1 months).",
 "table2": "Patients presented with a variety of symptoms, which corresponded to site of the lesions. The most frequent complaints were headache, cranial nerve palsy, vision changes, gait disturbance, and lower extremity weakness (Table 2). … However, not all patients had neurologic findings, with LM lesions found incidentally in 2 cases.",
 "table3": "All patients were diagnosed with MRI (Table 3). Three patients had cerebrospinal fluid studies; 1 of these was positive for malignant cells, all had elevated protein. … Nearly all patients underwent treatment for LM, with 7 of the 9 receiving either targeted spine radiation or whole brain radiation. Three patients received systemic therapy for CRC after diagnosis of LM. No intrathecal chemotherapy was used. Median survival after LM diagnosis was 7 weeks (range, 2-39 weeks).",
 "survival": "Median overall survival (OS) after diagnosis of CRC was 25.7 months (range, 1-68 months). The median time to diagnosis of LM from the initial diagnosis of CRC was 25.3 months (range, 0-68.1 months). … Median survival after LM diagnosis was 7 weeks (range, 2-39 weeks).",
 "rarity": "In their 2004 review of LM cases in gastrointestinal malignancies at MD Anderson between 1944 and 2002, Giglio et al reported 10 cases in 43,761 patients with CRC, a frequency of 0.023%. At our institution, the frequency was slightly higher at 10 cases in 17,095 CRC primaries, or 0.058%. Explanations for the higher frequency include better detection methods, with more sensitive MRI capabilities, and longer OS after diagnosis of CRC over the last 20 years.",
 "treatment": "There are no published recommendations for best treatment of LM arising from colorectal primaries; we are limited to referencing previously published case series … Notably, none of our patients received intrathecal chemotherapy for LM. … Mack et al … suggest reserving intrathecal chemotherapy for cases of diffuse, nonadherent LM only, and using systemic chemotherapy for nodular solid-type LM. … All but 2 patients in our series received radiation therapy for LM.",
 "conclusion": "To our knowledge, this is the single largest published series of cases detailing the clinical course of LM in patients with primary CRC. It remains an exceedingly rare complication of metastatic disease progression in CRC. … LM continues to portend a poor prognosis, with median OS after diagnosis only 7 weeks in our series. … Irinotecan and capecitabine have not been studied as therapy for CRC LM and can be considered given their ability to cross the blood-brain barrier … Based on our analysis, supportive care remains a sensible option [for] the management of LM in CRC.",
}

def esc(t): return html.escape(t)

def build(portable: bool):
    def src(name):
        return b64(f"{name}.png") if portable else f"presentation_images/{name}.png"

    def card(prefix, rest, srckey):
        return (f'<li class="card" data-src="{esc(EX[srckey])}">'
                f'<strong>{esc(prefix)}</strong> {esc(rest)}</li>')

    def bullets(items, srckey):
        return "\n".join(card(p, r, srckey) for p, r in items)

    slides = []

    # 1 TITLE
    slides.append(f'''
    <section class="slide title-slide">
      <div class="counter"></div>
      <div class="kicker">Journal Reading · Original Study</div>
      <div class="title-card"><img src="{src('title_header')}" alt="Article title"></div>
      <div class="cite">Taylor G, et&nbsp;al. <em>Clinical Colorectal Cancer</em> 2018;17(2):e183–e187</div>
      <div class="tags">
        <span>Retrospective case series</span><span>n = 9</span>
        <span>Mayo Clinic · 2000–2014</span><span>Level of Evidence IV</span>
      </div>
      <div class="presenter">
        <div><b>Presenter:</b> PGY2 趙毅 &nbsp;&nbsp; <b>Supervisor:</b> VS 藍苑慈</div>
        <div class="sub">Morning Conference · 2026-07-15</div>
      </div>
    </section>''')

    # 2 OUTLINE
    outline = ["Background — Leptomeningeal Carcinomatosis","Study Aim & Methods",
      "Results — Cohort Overview","Primary CRC History (Table 1)",
      "Neurologic Symptoms by Site (Table 2)","LM Course & Outcomes (Table 3)",
      "Survival","Discussion — Rarity & Detection","Discussion — Treatment",
      "Conclusions & Clinical Pearls"]
    ol = "".join(f'<li><span class="n">{i+1}</span>{esc(t)}</li>' for i,t in enumerate(outline))
    slides.append(f'''
    <section class="slide">
      <div class="counter"></div>
      <h2>Outline</h2>
      <ol class="outline">{ol}</ol>
    </section>''')

    # 3 BACKGROUND
    slides.append(f'''
    <section class="slide">
      <div class="counter"></div>
      <h2>Background — Leptomeningeal Carcinomatosis</h2>
      <div class="sec">01 — Background</div>
      <ul class="content">
        {bullets([("Definition:","tumor spread to the leptomeninges / CSF — also called neoplastic meningitis."),
                  ("Common primaries:","breast, non–small-cell lung cancer, melanoma (5%–25%)."),
                  ("In colorectal cancer (CRC):","exceedingly rare — incidence far below 1%."),
                  ("Diagnosis:","Gd-enhanced T1 MRI is most sensitive — leptomeningeal enhancement or subarachnoid nodules."),
                  ("Gap:","very little literature on the course & management of LM in CRC.")],"background")}
      </ul>
      <div class="keybox"><b>Why it matters:</b> new neurologic complaints in a metastatic CRC patient should raise suspicion for CNS / leptomeningeal spread.</div>
    </section>''')

    # 4 METHODS
    slides.append(f'''
    <section class="slide">
      <div class="counter"></div>
      <h2>Study Aim &amp; Methods</h2>
      <div class="sec">02 — Methods</div>
      <ul class="content">
        {bullets([("Aim:","estimate LM incidence in CRC at one institution & describe clinical course + outcome."),
                  ("Design:","single-center retrospective chart review, Mayo Clinic (AZ + Rochester)."),
                  ("Period:","all CRC primaries diagnosed 2000–2014 (n = 17,095)."),
                  ("Case-finding:","ICD-9 codes (198.4 / 349.2) + CSF cytology, CNS biopsy & imaging term searches."),
                  ("Inclusion:","histologically confirmed CRC + LM by imaging, pathology or cytology."),
                  ("Exclusion:","non-CRC primary; isolated parenchymal or vertebral-body metastasis.")],"methods")}
      </ul>
      <div class="hlbox">93 records screened → <b>9 confirmed LM-in-CRC cases</b> analysed (1 excluded: care given elsewhere).</div>
    </section>''')

    # 5 RESULTS OVERVIEW
    tiles = [("10 / 17,095","CRC primaries with LM","0.058% incidence"),
             ("9","patients analysed","5 F / 4 M"),
             ("57.1 yr","mean age at CRC dx","range 47–63"),
             ("4 / 9","metastatic at CRC dx","1 with LM at staging")]
    tilehtml = "".join(f'<div class="tile"><div class="big">{esc(b)}</div><div class="lab">{esc(l)}</div><div class="tsub">{esc(s)}</div></div>' for b,l,s in tiles)
    slides.append(f'''
    <section class="slide">
      <div class="counter"></div>
      <h2>Results — Cohort Overview</h2>
      <div class="sec">03 — Results</div>
      <div class="tiles">{tilehtml}</div>
      <ul class="content">
        {bullets([("LM sites:","5 intracranial · 3 spinal · 1 both  (all diagnosed on MRI)."),
                  ("Other metastases:","liver, lung, brain, axial skeleton and nodal disease."),
                  ("Parenchymal brain mets:","present in 5 of 9 patients alongside LM."),
                  ("CSF studied in 3:","1 positive for malignant cells; all with elevated protein.")],"results")}
      </ul>
    </section>''')

    # TABLE slide helper
    def table_slide(num, title, sec, tbl, zoom, zcap, exp_title, exp_items, keyline, srckey):
        exp = "".join(f'<li><strong>{esc(p)}</strong> {esc(r)}</li>' if not red else f'<li class="red">{esc(r)}</li>' for p,r,red in exp_items)
        return f'''
    <section class="slide table-slide">
      <div class="counter"></div>
      <h2>{esc(title)}</h2>
      <div class="sec">{esc(sec)}</div>
      <div class="table-wrap">
        <img class="tableimg" src="{src(tbl)}" alt="{esc(title)}">
      </div>
      <div class="table-actions">
        <button class="btn primary" data-modal="modal-{tbl}">📖 Show explanation</button>
        <button class="btn" data-modal="src-{tbl}">📄 Original excerpt</button>
        <span class="hint">Double-click the table to zoom · press <kbd>Esc</kbd> to close</span>
      </div>
      <!-- explanation modal (跳出式框框) -->
      <div class="modal" id="modal-{tbl}">
        <div class="modal-box">
          <button class="modal-x" data-close>×</button>
          <div class="modal-grid">
            <figure class="zoomfig"><img src="{src(zoom)}" alt="close-up">
              <figcaption>🔍 {esc(zcap)}</figcaption></figure>
            <div class="modal-text">
              <h3>{esc(exp_title)}</h3>
              <ul>{exp}</ul>
              <div class="keybox small">{keyline}</div>
            </div>
          </div>
        </div>
      </div>
      <!-- source excerpt modal -->
      <div class="modal" id="src-{tbl}">
        <div class="modal-box narrow">
          <button class="modal-x" data-close>×</button>
          <h3>Original text — {esc(title.split('—')[0].strip())}</h3>
          <p class="excerpt">{esc(EX[srckey])}</p>
          <div class="exsrc">Source: Taylor G, et al. Clin Colorectal Cancer 2018;17(2):e183–e187</div>
        </div>
      </div>
      <div class="dblzoom" data-img="{src(tbl)}"></div>
    </section>'''

    # 6 Table 1
    slides.append(table_slide(1,"Primary CRC History — Table 1","03 — Results",
        "table1","table1_zoom","Metastatic sites · Year & time to LM",
        "Heterogeneous, heavily-treated disease",
        [("Histology:","mostly adenocarcinoma; 3 mucinous, 1 signet-ring.",False),
         ("Stage at dx:","wide range — several already M1 / node-positive.",False),
         ("Prior therapy:","resection + multi-line 5-FU–based chemo ± targeted agents.",False),
         ("Time to LM:","median 25.3 mo, range 0–68.1 mo (2 had LM at diagnosis).",False)],
        "<b>Take-home:</b> LM appears late in an aggressive, widely metastatic course — yet can be present at first diagnosis.","table1"))

    # 7 Table 2
    slides.append(table_slide(2,"Neurologic Symptoms by LM Site — Table 2","03 — Results",
        "table2","table2_zoom","Intracranial vs spinal symptoms",
        "Symptoms mirror lesion location",
        [("Intracranial:","headache (3), cranial-nerve palsy (2), vision changes (2), seizure.",False),
         ("Spinal:","lower-extremity weakness (2), gait disturbance (2), incontinence.",False),
         ("Beware:","LM was found incidentally with NO symptoms in 2 patients.",False)],
        "<b>Take-home:</b> symptom pattern localizes the lesion — but a normal neuro exam does not exclude LM.","table2"))

    # 8 Table 3
    slides.append(table_slide(3,"LM Course & Outcomes — Table 3","04 — Outcomes",
        "table3","table3_zoom","Treatment for LM · Overall survival",
        "Palliative treatment, short survival",
        [("Diagnosis:","MRI in all 9; CSF confirmed in only 1.",False),
         ("Treatment:","7/9 palliative radiotherapy (WBR or targeted spine); NO intrathecal chemo.",False),
         ("Systemic therapy:","continued in 3 (FOLFOX, regorafenib, radium-223).",False),
         ("","OS after LM: median 7 weeks (range 2–39 weeks).",True)],
        "<b>Take-home:</b> management was almost entirely palliative; survival after LM is measured in weeks.","table3"))

    # 9 SURVIVAL
    surv = [("25.7 mo","Median OS after CRC diagnosis","range 1–68 mo",False),
            ("25.3 mo","Median time CRC → LM","range 0–68.1 mo",False),
            ("7 weeks","Median OS after LM diagnosis","range 2–39 weeks",True)]
    survhtml = "".join(f'<div class="tile {"danger" if d else ""}"><div class="big">{esc(b)}</div><div class="lab">{esc(l)}</div><div class="tsub">{esc(s)}</div></div>' for b,l,s,d in surv)
    slides.append(f'''
    <section class="slide">
      <div class="counter"></div>
      <h2>Survival</h2>
      <div class="sec">04 — Outcomes</div>
      <div class="tiles big3" data-src="{esc(EX['survival'])}">{survhtml}</div>
      <div class="keybox"><b>Prognosis:</b> once LM is diagnosed in CRC, survival is measured in weeks — one outlier patient survived far longer.</div>
      <div class="note">Note: overall-survival ranges differ slightly between the abstract and results text of the original paper.</div>
    </section>''')

    # 10 DISCUSSION rarity
    slides.append(f'''
    <section class="slide">
      <div class="counter"></div>
      <h2>Discussion — Rarity &amp; Detection</h2>
      <div class="sec">05 — Discussion</div>
      <ul class="content">
        {bullets([("Largest CRC-LM series:","to the authors' knowledge, the biggest published to date."),
                  ("Frequency:","0.058% here vs 0.023% (MD Anderson, Giglio 2004) — still <0.1%."),
                  ("Why slightly higher?","more sensitive MRI + longer CRC survival → more time to develop LM."),
                  ("Under-diagnosis:","with parenchymal brain mets present (5/9), subtle LM is easily overlooked.")],"rarity")}
      </ul>
      <div class="hlbox">As CRC survival and imaging improve, LM may be diagnosed more often over time.</div>
    </section>''')

    # 11 DISCUSSION treatment
    slides.append(f'''
    <section class="slide">
      <div class="counter"></div>
      <h2>Discussion — Treatment Options</h2>
      <div class="sec">05 — Discussion</div>
      <ul class="content">
        {bullets([("No CRC-specific guideline:","management is extrapolated from other solid tumors."),
                  ("Radiotherapy:","WBR for intracranial, targeted RT for spinal LM — palliative."),
                  ("Intrathecal chemo:","not used; limited survival benefit vs toxicity in solid-tumor LM."),
                  ("Systemic options:","irinotecan & capecitabine cross the blood–brain barrier — consider if not used."),
                  ("Biomarkers:","K-ras wild-type → cetuximab (patient 2); erlotinib active in lung LM.")],"treatment")}
      </ul>
      <div class="hlbox">Patient 9 had a concurrent lung adenocarcinoma — consider a <b>second primary</b> when LM appears in CRC.</div>
    </section>''')

    # 12 CONCLUSIONS
    slides.append(f'''
    <section class="slide">
      <div class="counter"></div>
      <h2>Conclusions &amp; Clinical Pearls</h2>
      <div class="sec">06 — Conclusions</div>
      <ul class="content">
        <li class="green" data-src="{esc(EX['conclusion'])}"><strong>LM is an exceedingly rare (&lt;0.1%) but devastating progression of CRC.</strong></li>
        {bullets([("Prognosis:","poor — median OS only ~7 weeks after diagnosis."),
                  ("Diagnosis:","MRI-based; suspect with new neurologic symptoms in metastatic CRC."),
                  ("Management:","largely palliative — radiotherapy for symptom control; supportive care is sensible."),
                  ("Consider:","BBB-penetrating agents (irinotecan, capecitabine) & a search for a second primary.")],"conclusion")}
      </ul>
      <div class="keybox">
        <b>Clinical Practice Points</b>
        <div>• LM is a rare metastatic progression of primary CRC.</div>
        <div>• An LM diagnosis portends a poor prognosis (median OS ~7 weeks).</div>
        <div>• Most patients receive palliative whole-brain or targeted spine radiation.</div>
      </div>
    </section>''')

    # 13 ENDING
    slides.append(f'''
    <section class="slide end-slide">
      <div class="counter"></div>
      <h1>Thank You</h1>
      <div class="qa">Questions &amp; Discussion</div>
      <div class="endinfo"><b>Presenter:</b> PGY2 趙毅 &nbsp;|&nbsp; <b>Supervisor:</b> VS 藍苑慈</div>
      <div class="endcite">Taylor G, Karlin N, Halfdanarson TR, Coppola K, Grothey A. Leptomeningeal Carcinomatosis in Colorectal Cancer: The Mayo Clinic Experience. Clin Colorectal Cancer 2018;17(2):e183–e187.</div>
    </section>''')

    body = "\n".join(slides)
    return PAGE.replace("__SLIDES__", body)


PAGE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Leptomeningeal Carcinomatosis in CRC — Journal Reading</title>
<style>
:root{--blue:#0A4075;--blue2:#1A5E9A;--accent:#2980B9;--red:#C0392B;--green:#1E8449;
  --ink:#1E293B;--muted:#7F8C8D;--bg:#F8F9FA;--gold:#F1C40F;}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:-apple-system,"Segoe UI",Helvetica,"PingFang TC","Microsoft JhengHei",Arial,sans-serif;
  color:var(--ink);background:#0b1622;}
.deck{scroll-snap-type:y mandatory;overflow-y:scroll;height:100vh}
.slide{scroll-snap-align:start;min-height:100vh;width:100%;padding:4.2vh 6vw 6vh;
  background:var(--bg);position:relative;display:flex;flex-direction:column;
  border-bottom:1px solid #dde3e8}
h2{color:var(--blue);font-size:2.5vw;font-weight:800;line-height:1.15}
.slide>h2{border-bottom:4px solid var(--blue2);padding-bottom:.4vh;display:inline-block;margin-bottom:.4vh}
.sec{color:var(--accent);font-weight:800;letter-spacing:.12em;font-size:1.05vw;
  text-transform:uppercase;margin:.4vh 0 1.6vh}
ul.content{list-style:none;display:flex;flex-direction:column;gap:1.35vh;max-width:1150px}
ul.content>li{font-size:1.55vw;line-height:1.35;padding:1.1vh 1.4vw 1.1vh 2.2vw;background:#fff;
  border-radius:10px;border-left:5px solid var(--accent);position:relative;
  box-shadow:0 1px 4px rgba(0,0,0,.05)}
ul.content>li strong{color:var(--blue)}
ul.content>li.green{border-left-color:var(--green)} ul.content>li.green strong{color:var(--green)}
.card{cursor:pointer;transition:.15s} .card:hover{box-shadow:0 3px 14px rgba(41,128,185,.25);transform:translateY(-1px)}
.card::after{content:"📄";position:absolute;right:.9vw;top:50%;transform:translateY(-50%);
  opacity:0;font-size:1.2vw;transition:.15s} .card:hover::after{opacity:.5}
.keybox{background:var(--blue);color:#fff;border-radius:12px;padding:1.5vh 1.8vw;
  font-size:1.4vw;line-height:1.4;margin-top:auto} .keybox b{color:var(--gold)}
.keybox.small{font-size:1.05rem;margin-top:14px}
.keybox div{margin-top:.5vh;font-size:1.15vw}
.hlbox{background:#FFF3CD;border-left:6px solid #F0C040;border-radius:10px;padding:1.3vh 1.6vw;
  font-size:1.35vw;line-height:1.4;margin-top:auto}
.note{color:var(--muted);font-size:1vw;margin-top:1.4vh}
/* counter */
.counter{position:absolute;right:1.6vw;bottom:1.4vh;color:var(--muted);font-size:.95vw;font-weight:600}
/* title slide */
.title-slide{background:linear-gradient(150deg,#0A4075,#12233b);color:#fff;justify-content:center;align-items:center;text-align:center}
.title-slide .kicker{color:#9FC5E8;font-weight:800;letter-spacing:.08em;font-size:1.2vw;margin-bottom:2.4vh}
.title-card{background:#fff;border-radius:14px;padding:2.4vh 2.4vw;max-width:78vw;box-shadow:0 18px 50px rgba(0,0,0,.4)}
.title-card img{max-width:100%;display:block}
.cite{margin-top:2.6vh;color:#CCDDEE;font-size:1.35vw}
.tags{display:flex;gap:.8vw;flex-wrap:wrap;justify-content:center;margin-top:2.4vh}
.tags span{background:#14508a;border:1px solid #2f6fae;color:#fff;font-weight:700;font-size:1vw;
  padding:.7vh 1.1vw;border-radius:999px}
.presenter{margin-top:3vh;padding-top:2.4vh;border-top:1px solid #3a5985;font-size:1.4vw}
.presenter b{color:#fff}.presenter .sub{color:#9FB5CC;font-size:1.05vw;margin-top:.6vh}
/* outline */
ol.outline{list-style:none;columns:2;column-gap:4vw;margin-top:1vh;max-width:1200px}
ol.outline li{font-size:1.55vw;padding:1.15vh 0;display:flex;align-items:center;gap:1vw;break-inside:avoid}
ol.outline .n{background:var(--blue);color:#fff;font-weight:800;width:2.2vw;height:2.2vw;min-width:2.2vw;
  border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:1.15vw}
/* tiles */
.tiles{display:flex;gap:1.3vw;margin:1vh 0 2vh;flex-wrap:wrap}
.tiles.big3{gap:2vw;margin:3vh auto;justify-content:center}
.tile{flex:1;min-width:180px;background:var(--blue);color:#fff;border-radius:14px;padding:2vh 1.2vw;text-align:center}
.tiles.big3 .tile{max-width:22vw;padding:4vh 1.5vw}
.tile.danger{background:var(--red)}
.tile .big{color:var(--gold);font-weight:800;font-size:2.6vw;line-height:1}
.tile.danger .big{color:#fff}
.tiles.big3 .tile .big{font-size:3.4vw}
.tile .lab{font-weight:700;font-size:1.05vw;margin-top:1vh}
.tiles.big3 .tile .lab{font-size:1.3vw}
.tile .tsub{color:#B9CCDD;font-size:.9vw;margin-top:.5vh}
.tile.danger .tsub{color:#f3dede}
/* table slide */
.table-slide{align-items:center}
.table-wrap{flex:1;display:flex;align-items:center;justify-content:center;width:100%;min-height:0;margin:.6vh 0}
.tableimg{max-width:min(1150px,92vw);max-height:62vh;border:1px solid #cfd8df;border-radius:8px;
  box-shadow:0 4px 18px rgba(0,0,0,.1);cursor:zoom-in;background:#fff}
.table-actions{display:flex;gap:1vw;align-items:center;flex-wrap:wrap;justify-content:center;margin-top:.4vh}
.btn{background:#fff;border:2px solid var(--blue2);color:var(--blue);font-weight:700;font-size:1.15vw;
  padding:.9vh 1.5vw;border-radius:999px;cursor:pointer;transition:.15s}
.btn:hover{background:#eef5fb}
.btn.primary{background:var(--blue);color:#fff} .btn.primary:hover{background:var(--blue2)}
.hint{color:var(--muted);font-size:.9vw}.hint kbd{background:#e6eaee;border-radius:4px;padding:1px 6px;font-size:.85vw}
/* modal (跳出式框框) */
.modal{position:fixed;inset:0;background:rgba(10,22,34,.72);display:none;align-items:center;
  justify-content:center;z-index:60;padding:4vh 4vw;backdrop-filter:blur(3px)}
.modal.open{display:flex}
.modal-box{background:#fff;border-radius:16px;max-width:1050px;width:100%;max-height:90vh;overflow:auto;
  padding:3vh 2.4vw;position:relative;box-shadow:0 24px 70px rgba(0,0,0,.5);animation:pop .18s ease}
.modal-box.narrow{max-width:760px}
@keyframes pop{from{transform:scale(.94);opacity:0}to{transform:scale(1);opacity:1}}
.modal-x{position:absolute;right:1.2vw;top:1.4vh;border:none;background:#eef1f4;width:38px;height:38px;
  border-radius:50%;font-size:22px;cursor:pointer;color:#555;line-height:1}
.modal-x:hover{background:#dfe4e9}
.modal-grid{display:grid;grid-template-columns:1fr 1fr;gap:2vw;align-items:start}
.zoomfig{border:3px solid var(--red);border-radius:10px;overflow:hidden;background:#fff}
.zoomfig img{width:100%;display:block}
.zoomfig figcaption{background:var(--red);color:#fff;font-weight:700;text-align:center;padding:8px;font-size:.95rem}
.modal-text h3{color:var(--blue);font-size:1.5rem;margin-bottom:12px}
.modal-text ul{list-style:none;display:flex;flex-direction:column;gap:10px}
.modal-text li{font-size:1.12rem;line-height:1.4;padding-left:16px;border-left:4px solid var(--accent)}
.modal-text li strong{color:var(--blue)}
.modal-text li.red{border-left-color:var(--red);color:var(--red);font-weight:700}
.excerpt{font-size:1.18rem;line-height:1.6;color:#2a3542;font-style:italic;
  background:#f5f7f9;border-left:5px solid var(--accent);padding:16px 20px;border-radius:8px}
.exsrc{color:var(--muted);font-size:.9rem;margin-top:14px}
.modal-box h3{color:var(--blue)}
/* double-click zoom */
.dblzoom{position:fixed;inset:0;background:rgba(10,22,34,.9);display:none;z-index:70;cursor:zoom-out}
.dblzoom.open{display:flex;align-items:center;justify-content:center;padding:3vh 3vw}
.dblzoom img{max-width:96vw;max-height:94vh;border-radius:6px;box-shadow:0 10px 40px #000}
/* ending */
.end-slide{background:linear-gradient(150deg,#0A4075,#12233b);color:#fff;justify-content:center;align-items:center;text-align:center}
.end-slide h1{font-size:5vw;font-weight:800}
.qa{color:#CCDDEE;font-size:2vw;margin-top:1.5vh}
.endinfo{margin-top:5vh;padding-top:2.4vh;border-top:1px solid #3a5985;font-size:1.5vw}
.endcite{color:#9FB5CC;font-size:1vw;margin-top:2.4vh;max-width:70vw;line-height:1.5}
/* dot nav */
.dots{position:fixed;right:1.1vw;top:50%;transform:translateY(-50%);z-index:40;display:flex;flex-direction:column;gap:11px}
.dots button{width:12px;height:12px;border-radius:50%;border:2px solid #fff;background:transparent;
  cursor:pointer;padding:0;opacity:.55;transition:.15s;box-shadow:0 0 0 1px rgba(0,0,0,.25)}
.dots button.active{background:#fff;opacity:1;transform:scale(1.25)}
/* toolbar */
.toolbar{position:fixed;left:1.1vw;bottom:1.4vh;z-index:40;display:flex;gap:8px}
.toolbar button{background:rgba(10,64,117,.92);color:#fff;border:none;border-radius:999px;
  padding:9px 16px;font-size:.85rem;font-weight:700;cursor:pointer}
.toolbar button:hover{background:var(--blue2)}
@media (max-width:900px){
  h2{font-size:5vw}ul.content>li{font-size:3.5vw}.keybox,.hlbox{font-size:3.2vw}
  .sec{font-size:2.6vw}.modal-grid{grid-template-columns:1fr}ol.outline{columns:1}
  .tile .big{font-size:6vw}.tile .lab{font-size:2.6vw}.btn{font-size:3vw}
  .title-slide .kicker{font-size:3vw}.cite,.presenter{font-size:3.4vw}.tags span{font-size:2.6vw}
  .counter{font-size:2.4vw}.dots{display:none}
}
/* print / presenter */
@media print{
  body{background:#fff}.deck{height:auto;overflow:visible;scroll-snap-type:none}
  .slide{min-height:auto;page-break-after:always;border:none;padding:24px 30px}
  .dots,.toolbar,.table-actions,.hint,.card::after{display:none!important}
  .modal,.dblzoom{display:none!important}
  .keybox,.hlbox{margin-top:20px}
  h2{font-size:24px}ul.content>li{font-size:15px}.keybox,.hlbox{font-size:14px}
  .tile .big{font-size:26px}
}
</style>
</head>
<body>
<div class="deck" id="deck">
__SLIDES__
</div>
<div class="dots" id="dots"></div>
<div class="toolbar">
  <button onclick="window.print()">🖨 Print / PDF</button>
  <button id="presBtn">👁 Presenter mode</button>
</div>
<script>
(function(){
  const deck=document.getElementById('deck');
  const slides=[...document.querySelectorAll('.slide')];
  const N=slides.length;
  // counters
  slides.forEach((s,i)=>{const c=s.querySelector('.counter'); if(c)c.textContent=(i+1)+' / '+N;});
  // dots
  const dots=document.getElementById('dots');
  slides.forEach((s,i)=>{const b=document.createElement('button');b.title='Slide '+(i+1);
    b.onclick=()=>slides[i].scrollIntoView({behavior:'smooth'});dots.appendChild(b);});
  const dotEls=[...dots.children];
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){
    const i=slides.indexOf(e.target);dotEls.forEach((d,j)=>d.classList.toggle('active',j===i));}});},
    {root:deck,threshold:.55});
  slides.forEach(s=>io.observe(s));
  // keyboard nav
  let cur=0;
  const idx=()=>{let best=0,bd=1e9;slides.forEach((s,i)=>{const d=Math.abs(s.getBoundingClientRect().top);
    if(d<bd){bd=d;best=i;}});return best;};
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'){closeAll();return;}
    if(document.querySelector('.modal.open')||document.querySelector('.dblzoom.open'))return;
    if(['ArrowDown','ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();cur=Math.min(N-1,idx()+1);slides[cur].scrollIntoView({behavior:'smooth'});}
    if(['ArrowUp','ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();cur=Math.max(0,idx()-1);slides[cur].scrollIntoView({behavior:'smooth'});}
    if(e.key==='Home'){slides[0].scrollIntoView({behavior:'smooth'});}
    if(e.key==='End'){slides[N-1].scrollIntoView({behavior:'smooth'});}
  });
  // modals
  function openModal(id){const m=document.getElementById(id);if(m)m.classList.add('open');}
  function closeAll(){document.querySelectorAll('.modal.open,.dblzoom.open').forEach(m=>m.classList.remove('open'));}
  document.querySelectorAll('[data-modal]').forEach(b=>b.addEventListener('click',()=>openModal(b.dataset.modal)));
  document.querySelectorAll('.modal').forEach(m=>{m.addEventListener('click',e=>{if(e.target===m)m.classList.remove('open');});});
  document.querySelectorAll('[data-close]').forEach(b=>b.addEventListener('click',closeAll));
  // source excerpt on double-click of any card / element with data-src
  const sm=document.createElement('div');sm.className='modal';sm.id='__srcModal';
  sm.innerHTML='<div class="modal-box narrow"><button class="modal-x" data-close>×</button>'+
    '<h3>Original text — source excerpt</h3><p class="excerpt" id="__srcTxt"></p>'+
    '<div class="exsrc">Source: Taylor G, et al. Clin Colorectal Cancer 2018;17(2):e183–e187</div></div>';
  document.body.appendChild(sm);
  sm.addEventListener('click',e=>{if(e.target===sm)sm.classList.remove('open');});
  sm.querySelector('[data-close]').addEventListener('click',closeAll);
  document.querySelectorAll('[data-src]').forEach(el=>{el.addEventListener('dblclick',()=>{
    document.getElementById('__srcTxt').textContent=el.dataset.src;sm.classList.add('open');});});
  // double-click zoom for table images
  document.querySelectorAll('.table-slide').forEach(sl=>{
    const img=sl.querySelector('.tableimg');const z=sl.querySelector('.dblzoom');
    if(img&&z){z.innerHTML='<img src="'+z.dataset.img+'">';
      const open=()=>z.classList.add('open');img.addEventListener('click',open);
      z.addEventListener('click',()=>z.classList.remove('open'));}
  });
  // presenter mode toggle
  document.getElementById('presBtn').addEventListener('click',function(){
    document.body.classList.toggle('presenter');
    this.textContent=document.body.classList.contains('presenter')?'👁 Exit presenter':'👁 Presenter mode';
  });
})();
</script>
</body>
</html>'''

os.makedirs(OUT, exist_ok=True)
with open(f"{OUT}/presentation.html","w") as f: f.write(build(False))
with open(f"{OUT}/presentation_portable.html","w") as f: f.write(build(True))
print("wrote", f"{OUT}/presentation.html", "and presentation_portable.html")
print("portable size:", round(os.path.getsize(f"{OUT}/presentation_portable.html")/1024), "KB")
