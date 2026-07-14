# Handoff Notes — 2026-07-14 Session

## What was done

Produced **three journal-reading presentations** (PPTX + interactive HTML each) on
**leptomeningeal metastasis (LM) in colorectal cancer**, for a 10-minute morning-conference
slot each. Output lives in `0714 JR/`.

Presenter: **PGY2 趙毅 (Chao Yi)** · Supervisor: **VS 陳慶恩**

### User-requested style (applied to all 3)
- Big fonts, few words per slide, bilingual (English medical terms + concise Chinese).
- **Tables/charts presented on their own slide.**
- **"Spotlight" conclusion pattern:**
  - **PPTX** — the figure/table is shown alone, then the *next* slide turns it into a dimmed
    full-bleed background with a bright framed **zoom-in box + conclusion** (`spotlight_slide`).
  - **HTML** — a 🔍 **重點 Spotlight** button on every figure/key-table opens a **pop-up modal**
    (zoom crop + conclusion panel).
- HTML also keeps the required **double-click → original-paper source-text popup** (100% block
  coverage), inline editing, presenter mode (P), dot nav / clicker support, and in-browser
  **PDF + PPTX export** (html2canvas). Slide counters `X / N` on every slide.

### The three papers / output folders
| # | Paper | PPTX / HTML folders | Slides (pptx / html) |
|---|-------|--------------------|----------------------|
| 1 | Taylor et al., Mayo Clinic, *Clin Colorectal Cancer* 2018 — 10 LM in 17,095 CRC (0.058%), median survival 7 wks | `mayo_LM_CRC_journal_reading/`, `mayo_LM_CRC_website/` | 17 / 14 |
| 2 | Hayakawa et al., *J Nippon Med Sch* 2025 — case report (BRAF-mut, FOLFOX+bev, died 3 wks) + 17-case review | `case_LM_CRC_FOLFOX_journal_reading/`, `case_LM_CRC_FOLFOX_website/` | 20 / 16 |
| 3 | Hyun et al., *Eur J Cancer* 2016 — 519-case cohort, median OS 3 mo, prognostic factors KPS≥70 / CSF protein≤50 | `LM_519_cases_journal_reading/`, `LM_519_cases_website/` | 22 / 16 |

Each output folder contains `presentation.pptx` (editable) or `presentation.html` +
`presentation_portable.html` (single self-contained file) + `figures/` / `presentation_images/`.

### Figures / assets
- Paper 2 figures (CT, histology, CT before/after, brain imaging, CSF cytology) and Paper 3 KM
  survival curves were extracted from the original PDFs (verified visually).
- Summary tables and stat charts were rendered as clean large-font PNGs (matplotlib) so they can
  be presented alone and zoomed in the spotlight.

## Generation scripts — `0714 JR/_build/`
Re-runnable; edit these to regenerate any deck.
- `pptx_helpers.py` — PPTX helper lib incl. `figure_slide()` + `spotlight_slide()`.
- `render_assets.py` — table / bar / big-number PNG renderer (matplotlib).
- `html_gen.py` — HTML generator (template + source popup + spotlight modal + editing/export).
- `build_paper{1,2,3}.py` — PPTX content per paper.
- `build_paper{1,2,3}_html.py` — HTML content per paper.

```bash
pip3 install pymupdf python-pptx matplotlib
cd "0714 JR/_build" && python3 build_paper1.py && python3 build_paper1_html.py   # etc.
```

## Notes for next session
- **`.gitignore` excludes `*.pptx`, `*_portable.html`, `presentation_images/`.** The finished
  outputs were **force-added** (`git add -f`) this session so the ephemeral container's work is
  preserved on the branch — otherwise they'd be lost.
- LibreOffice in this container could not convert PPTX→PDF ("source file could not be loaded"),
  so PPTX decks were validated structurally (python-pptx) rather than rendered; the HTML decks
  were rendered & verified in headless Chromium (layout, both popups, no overflow, counters).
- CDN scripts (html2canvas / jsPDF / PptxGenJS) are blocked in the sandbox but load normally on
  the user's machine — the in-browser PDF/PPTX export works there.
