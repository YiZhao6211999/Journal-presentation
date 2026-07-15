# Handoff Notes — 2026-07-15 Session

## What was done

### Journal Reading — Leptomeningeal Carcinomatosis in Colorectal Cancer (Mayo Clinic)
- **Paper:** Taylor G, Karlin N, Halfdanarson TR, Coppola K, Grothey A. *Clin Colorectal Cancer* 2018;17(2):e183–e187. Retrospective case series, n=9 (10/17,095 CRC primaries), LOE IV.
- **Presenter:** PGY2 趙毅 | **Supervisor:** VS 藍苑慈 | English | ~10 min, concise, large fonts.
- **Session folder:** `0715 JR/`

### Deliverables
1. **Editable PPTX** — `0715 JR/lepto_CRC_journal_reading/presentation.pptx` (16 slides)
2. **Portable HTML** (self-contained, base64) — `0715 JR/lepto_CRC_website/presentation_portable.html`
   - also `presentation.html` (external images in `presentation_images/`)

### Key custom requirements implemented
- **Title slide:** uses a real **screenshot of the article title + authors** (cropped from p.1) on a white card.
- **Tables shown standalone, explanation separate:**
  - **PPTX:** each table gets its own image slide, then a following "spotlight" slide where the full table becomes a **dimmed background** with a bright **red-framed close-up (特寫框框)** of the key columns + explanation card.
  - **HTML:** each table slide has a **📖 Show explanation** button that opens a **pop-up modal (跳出式框框)** with the red-framed zoom + explanation, and a **📄 Original excerpt** button.
- **Original screenshot / excerpt retained:** table images ARE the original page screenshots; double-click any content card → **verbatim source excerpt** popup (Q&A fact-checking); double-click a table → full-screen zoom.
- Page counters ("X / N"), dot nav, keyboard nav, scroll-snap, print/PDF, presenter mode.

### Slide structure (PPTX, 16)
1 Title (screenshot) · 2 Outline · 3 Background · 4 Aim & Methods · 5 Results overview (stat tiles) ·
6 Table 1 image · 7 Table 1 spotlight · 8 Table 2 image · 9 Table 2 spotlight ·
10 Table 3 image · 11 Table 3 spotlight · 12 Survival (stat tiles) · 13 Discussion–Rarity ·
14 Discussion–Treatment · 15 Conclusions & Clinical Pearls · 16 Thank You.
(HTML merges each table image+explanation into one popup-enabled slide → 13 slides.)

## Files & regeneration
- `0715 JR/build_pptx.py` — regenerates the PPTX (imports `.claude/skills/journal-reading/scripts/generate_aesthetic_pptx.py`).
- `0715 JR/build_html.py` — regenerates both HTML files from `presentation_images/`.
- `0715 JR/figures/` — extracted screenshots: `title_header`, `table1/2/3`, `*_zoom` (close-ups), `*_dim` (dimmed backgrounds), `abstract`, page renders.
- Rebuild: `cd "0715 JR" && python3 build_pptx.py && python3 build_html.py`

## Notes / gotchas
- **Binary outputs are gitignored** (`*.pptx`, `*_portable.html`, `presentation_images/`) per repo convention — they were delivered to the user directly and are regenerable from the scripts + committed `figures/`.
- **Data caveat:** the paper's abstract and results text give slightly different OS-after-CRC ranges (4.7–74.8 vs 1–68 mo); flagged on the Survival slide.
- LibreOffice headless PDF conversion is broken in this environment (fails on any pptx) — verified PPTX via python-pptx geometry checks; verified HTML visually via Playwright.
- Key numbers: incidence 0.058%; median OS after CRC 25.7 mo; time CRC→LM 25.3 mo; **median OS after LM 7 weeks (2–39)**; 7/9 palliative RT; no intrathecal chemo.
