# Journal Reading Project

## Purpose

This project assists a plastic surgery resident (PGY2) in preparing journal reading presentations for morning conferences (晨會). It converts medical papers (PDF) into professional presentations (PPTX) and interactive HTML websites.

## Project Structure

```
Journal reading/
├── CLAUDE.md                  ← this file
├── HANDOFF.md                 ← session handoff notes
├── .claude/
│   └── skills/
│       ├── journal-reading/           ← PDF → PPTX conversion
│       │   ├── skill.md
│       │   └── scripts/               ← python-pptx helper scripts
│       ├── presentation-website/      ← PDF/PPTX → HTML website
│       │   ├── skill.md
│       │   └── templates/             ← HTML template reference
│       ├── case-report/               ← Clinical records → PPTX + HTML
│       │   ├── skill.md
│       │   └── scripts/               ← case-report-specific helpers
│       ├── notebooklm-to-editable-pptx/  ← NotebookLM image PPTX → editable PPTX
│       │   ├── skill.md
│       │   └── scripts/
│       └── color-summary-slide/          ← Color-coded summary slides (PPTX)
│           ├── skill.md
│           └── scripts/               ← reusable Deck helper library
└── {date} JR/                 ← per-session folders (e.g., "0319 JR")
    ├── {Paper}.pdf            ← main paper
    ├── *.pdf                  ← supplement PDFs
    ├── {short}_journal_reading/       ← PPTX output folder
    │   ├── figures/
    │   └── presentation.pptx
    └── {short}_website/               ← HTML website output folder
        ├── presentation_images/
        ├── presentation.html
        └── presentation_portable.html
```

## Skills Overview

### `/journal-reading` — PDF → PPTX
- Reads a medical paper PDF (+ supplements) and generates an editable PowerPoint
- Extracts figures/tables via PyMuPDF three-tier approach
- Mirrors the paper's own section structure
- **Required slides:** Title, Outline (TOC), content slides, Ending (Thank you / Q&A)
- **Page numbers:** every slide must show `"X / N"` at bottom-right

### `/presentation-website` — PDF/PPTX → HTML
- Generates a scrollable, slide-based HTML presentation website
- **Paper-first strategy:** the PDF paper is the primary content source; if a PPTX draft exists, it serves as a structural reference and source of supplementary info (presenter, logos, awards)
- Includes: dot navigation, keyboard nav, scroll-snap, fade-in animations, inline editing, PDF/PPTX download
- **Source text popup:** double-click any content card to view the original paper excerpt in a modal popup (for Q&A fact-checking); hidden in print/presenter mode
- **Required slides:** Title, Outline (TOC), content slides, Ending (Thank you / Q&A)
- **Page numbers:** every slide must show `.slide-counter` with `"X / N"`
- Outputs both `presentation.html` (external images) and `presentation_portable.html` (self-contained base64)

### `/case-report` — Clinical Records → PPTX + HTML
- Reads clinical case data (markdown records, IO sheets, lab images, CXR, PDFs) and generates timeline-based PowerPoint + HTML website
- Supports 3 presentation types: M&M Conference, Case Report, Morning Conference
- **Special elements:** timeline visualization, fluid resuscitation tables, lab trend tables, body region assessment, serial image comparison
- **Required slides:** Title, Outline, Patient Profile, Assessment, Timeline content, Learning Points/Discussion, Ending
- **Page numbers:** every slide must show `"X / N"` at bottom-right

### `/notebooklm-to-editable-pptx` — Image PPTX → Editable PPTX
- Converts NotebookLM-generated image-based slides into fully editable PowerPoint
- Uses macOS native Vision OCR (Swift)

### `/color-summary-slide` — Color-Coded Summary Slides
- Builds compact 1–4 slide PPTX summaries where **color encodes information type** (clinical / imaging / lab-CSF / infection-negative / tumor-positive / diagnosis)
- Components: legend, step-card **timeline**, key-value **data panel** with flag chips (e.g. CSF analysis), interpretation **cards**, navy **takeaway** bar, de-identified **image panel** with annotations
- **Reusable library:** `scripts/colorsummary.py` (`Deck` class); worked example in `scripts/example_diagnostic_process.py`
- **De-identification required** before placing any PACS/EMR screenshot (crop out PHI, don't just cover)

## Dependencies

```bash
pip3 install pymupdf python-pptx
```

## Key Conventions

- **Language:** English by default; Chinese/bilingual if user requests
- **Presenter info:** always include presenter name and supervisor from the PPTX draft or user input
- **Figures:** extract from original paper — do NOT recreate charts
- **Statistical reporting:** always show p-values and effect sizes; use red/bold for significant values
- **Style:** professional and clean; no fixed color theme required
