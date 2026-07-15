# Handoff Notes — 2026-07-15 Session

## What was done — 0716 JR: Leptomeningeal Metastasis (519 cases)

- **Paper:** Hyun JW, et al. Leptomeningeal metastasis: Clinical experience of 519 cases. *Eur J Cancer* 2016;56:107–114. Retrospective single-center cohort (National Cancer Center, Korea), N=519, LOE III.
- **Presenter:** Y2 趙毅 | Supervisor: VS 藍苑慈 | English | ~10 min, condensed, large font.
- **Deliverables (both generated):**
  - `0716 JR/LM_519cases_journal_reading/presentation.pptx` — editable PPTX, **19 slides**
  - `0716 JR/LM_519cases_website/presentation_portable.html` — self-contained portable HTML (~2.2 MB, images base64-embedded)
  - `0716 JR/LM_519cases_website/presentation.html` — dev version (external images)

## Special design (per user request)

- **Title slide:** uses the paper's own title screenshot (`title_banner.png`, cropped from p.1) on a white card over blue gradient — no online search needed.
- **Tables/figures shown standalone, explained separately:**
  - **PPTX:** each key figure/table gets a *clean* slide, then a *close-up* slide where the full image becomes a dimmed background with a red **特寫框框** source frame + a bright zoom crop + explanation box.
  - **HTML:** the figure/table sits on one slide with a **"🔍 View Interpretation"** button that opens a **popup box (跳出式框框)** showing the close-up crop + interpretation bullets + takeaway.
  - Applied to: Fig 1 (overall survival), Fig 2 (by treatment), Fig 3 (NSCLC vs SCLC), Table 6 (Cox prognostic factors).
- **Source-excerpt popups:** every HTML content block has a hidden `.source-text`; double-click opens the original paper quote for Q&A fact-checking.

## Slide structure

PPTX 19 slides: Title · Outline · Background · Objective&Methods · Demographics(T1) · Symptoms&Dx(T2) · CSF&Treatment(T3,T4) · Fig1 clean+zoom · Fig2 clean+zoom · Fig3 clean+zoom · Table6 clean+zoom · Discussion(findings) · Discussion(limitations) · Conclusion · Ending.

HTML 15 slides: same content, but each figure/table clean+zoom pair merged into ONE slide (zoom = popup). Outline lists 9 sections.

## Key facts (for Q&A)

- Median OS **3 mo** (95% CI 2.7–3.3); 97% died; 6-mo 28%, 1-yr 10%.
- Lung 64% (92% NSCLC), breast 18%, GI 8%. Solid:hematopoietic ≈ 26:1.
- Active Tx vs supportive: **4 vs 1 mo (p<0.001)**; chemoradiation 5 mo (best).
- NSCLC 3 mo vs SCLC 1 mo (p<0.001) — only significant tumor subgroup.
- 3 independent favorable factors (multivariable Cox, Table 6): CSF protein ≤50 mg/dl (HR 0.7, p=0.002), KPS ≥70 (HR 0.6, p<0.001), active treatment (HR 0.5, p<0.001).

## Regeneration

- PPTX script: `/tmp/create_pptx.py` (self-contained; edit `OUTDIR`/`FIG` if paths move).
- Figures/tables cropped with PyMuPDF block-analysis into `LM_519cases_journal_reading/figures/`.
- Portable HTML: re-run the base64 inline step on `presentation.html`.

## Environment notes

- LibreOffice in this container cannot load any .pptx (env issue) — PPTX could not be rendered here; verified structurally (0 shape overflows). HTML verified visually via Chromium/Playwright.
- Output files (`*.pptx`, `*_portable.html`, `presentation_images/`) are gitignored by the repo; they were **force-added** to this branch so the deliverables are preserved.
