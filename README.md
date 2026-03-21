# Journal Presentation

Claude Code skills for converting medical papers into professional presentations — designed for journal reading sessions at morning conferences (晨會).

## Workflow Overview

```mermaid
flowchart TB
    subgraph Input["Input Sources"]
        PDF["PDF Paper\n+ Supplements"]
        PPTX_in["Existing PPTX Draft\n(optional)"]
        NB["NotebookLM PPTX\n(image-based)"]
    end

    subgraph Skills["Claude Code Skills"]
        JR["/journal-reading\nPDF → Editable PPTX"]
        PW["/presentation-website\nPDF/PPTX → HTML"]
        NE["/notebooklm-to-editable-pptx\nImage PPTX → Editable PPTX"]
    end

    subgraph Output["Output"]
        PPTX_out["Editable PPTX\n(python-pptx)"]
        HTML["HTML Presentation\n(presentation.html)"]
        PORT["Portable HTML\n(single file, base64)"]
        DL_PDF["PDF Download\n(html2canvas + jsPDF)"]
        DL_PPTX["PPTX Download\n(html2canvas + PptxGenJS)"]
    end

    PDF --> JR --> PPTX_out
    PDF --> PW
    PPTX_in -.->|structural ref| PW
    PW --> HTML --> PORT
    HTML --> DL_PDF
    HTML --> DL_PPTX
    NB --> NE --> PPTX_out

    style Input fill:#e8f4fd,stroke:#2980b9
    style Skills fill:#fdf2e9,stroke:#e67e22
    style Output fill:#eafaf1,stroke:#27ae60
```

## Presentation Features

```mermaid
flowchart LR
    subgraph Navigate["Navigation"]
        KB["Keyboard\n← → ↑ ↓ Space\nPageUp/Down"]
        CK["Presentation Clicker\n(投影筆)"]
        DOT["Dot Nav\n+ Progress Bar"]
    end

    subgraph Edit["Inline Editing"]
        ED["Edit Mode\n(click text to modify)"]
        IMG["Replace Images\n(click or drag-drop)"]
        SV["Auto-Save\non Stop Editing"]
    end

    subgraph Present["Presentation"]
        PM["Presenter Mode\n(P key)"]
        SRC["Source Text Popup\n(double-click)"]
        DL["Download\nPDF / PPTX"]
    end

    style Navigate fill:#e8f4fd,stroke:#2980b9
    style Edit fill:#fff3cd,stroke:#f39c12
    style Present fill:#eafaf1,stroke:#27ae60
```

## System Requirements

| Requirement | Details |
|-------------|---------|
| **OS** | macOS (required for `/notebooklm-to-editable-pptx`; other skills work on any OS) |
| **Python** | 3.8+ |
| **Node.js** | Not required (CDN scripts used for browser-side PDF/PPTX export) |
| **Browser** | Chrome, Safari, or Edge (for viewing HTML presentations) |
| **Claude Code** | [Install guide](https://claude.com/claude-code) — required to invoke skills |
| **Disk Space** | ~50 MB per presentation (portable HTML with embedded images) |

### Python Dependencies

```bash
pip3 install pymupdf python-pptx
```

| Package | Version | Used By |
|---------|---------|---------|
| `PyMuPDF` (fitz) | >=1.23 | `/journal-reading`, `/presentation-website` — PDF reading & figure extraction |
| `python-pptx` | >=0.6 | `/journal-reading`, `/presentation-website` — PPTX reading & generation |

### macOS-Only Dependencies

| Component | Used By | Notes |
|-----------|---------|-------|
| Vision framework (Swift) | `/notebooklm-to-editable-pptx` | Built-in on macOS 10.15+, no install needed |
| Xcode Command Line Tools | `/notebooklm-to-editable-pptx` | `xcode-select --install` if not present |

### Browser-Side Libraries (loaded via CDN, no install)

| Library | Version | Purpose |
|---------|---------|---------|
| [html2canvas](https://html2canvas.hertzen.com/) | 1.4.1 | Screenshot capture for PDF/PPTX export |
| [jsPDF](https://github.com/parallax/jsPDF) | 2.5.1 | PDF generation from screenshots |
| [PptxGenJS](https://github.com/gitbrent/PptxGenJS) | 3.12.0 | PPTX generation from screenshots |

## Quick Start

### Step-by-Step Usage

#### 1. Prepare Your Paper

Create a session folder and place your files:

```
0401 JR/
├── main_paper.pdf              ← main paper
├── Figure, Supplemental Digital Content 1.pdf   ← supplements
├── Figure, Supplemental Digital Content 2.pdf
└── PRS logo.png                ← optional: logo/award images
```

#### 2. Generate Presentation

Open [Claude Code](https://claude.com/claude-code) in the project directory, then:

**Option A — Editable PPTX:**
```
/journal-reading 0401 JR/
```

**Option B — HTML Website (recommended):**
```
/presentation-website 0401 JR/
```

**Option C — If you have a NotebookLM PPTX:**
```
/notebooklm-to-editable-pptx 0401 JR/notebooklm_output.pptx
```

#### 3. Use the HTML Presentation

| Action | How |
|--------|-----|
| **Navigate slides** | Scroll, Arrow keys (↑↓←→), Space, PageUp/Down, or presentation clicker |
| **Presenter mode** | Press `P` or `F5` — hides UI for clean projection; press again or `Esc` to exit |
| **View source text** | Double-click any card — shows original paper excerpt for Q&A fact-checking |
| **Edit content** | Click "Edit" button → click any text to modify, click figures to replace images |
| **Save edits** | Click "Stop Editing" — auto-saves; reopening the file shows your changes |
| **Download PDF** | Click PDF button — screenshot-based 16:9 export |
| **Download PPTX** | Click PPTX button — image-based PowerPoint via PptxGenJS |
| **Share** | Copy the single `presentation_portable.html` file — works on any computer |

#### 4. Present at Morning Conference

```mermaid
sequenceDiagram
    participant R as Resident
    participant CC as Claude Code
    participant B as Browser
    participant P as Projector

    R->>CC: /presentation-website 0401 JR/
    CC->>CC: Read PDF + Extract Figures
    CC->>CC: Generate HTML + Portable HTML
    CC-->>R: presentation_portable.html

    R->>B: Open portable HTML
    R->>B: Edit content if needed
    R->>B: Press P (Presenter Mode)
    B->>P: Full-screen projection
    R->>B: Navigate with clicker
    Note over R,P: Double-click cards for<br/>source text during Q&A
```

## Project Structure

```
.claude/skills/
├── journal-reading/
│   ├── SKILL.md                 # Skill definition & workflow
│   └── scripts/                 # python-pptx helper scripts
│       ├── generate_pptx.py
│       ├── generate_aesthetic_pptx.py
│       └── inspect_pptx.py
├── presentation-website/
│   ├── SKILL.md                 # Skill definition & workflow
│   └── templates/
│       └── presentation_template.html  # HTML/CSS/JS reference
└── notebooklm-to-editable-pptx/
    ├── SKILL.md                 # Skill definition & workflow
    └── scripts/
        ├── extract_images.py    # PPTX image extractor
        └── ocr.swift            # macOS Vision OCR
```

## Skills

### `/journal-reading` — PDF to PPTX
- Extracts figures/tables via PyMuPDF three-tier approach (embedded → block-based → crop)
- Mirrors the paper's own section structure
- Required slides: Title, Outline (TOC), content slides, Ending
- Page numbers on every slide (`X / N`)

### `/presentation-website` — PDF/PPTX to HTML
- **Paper-first strategy:** PDF is the primary content source; PPTX draft serves as structural reference
- Scrollable full-screen slides with scroll-snap
- Source text popup on every content block (direct quotes + paraphrased)
- Inline editing with auto-save (File System Access API)
- Screenshot-based PDF/PPTX download
- Portable single-file HTML output

### `/notebooklm-to-editable-pptx` — Image PPTX to Editable PPTX
- Converts image-based slides to fully editable PowerPoint
- Uses macOS native Vision framework for OCR (Swift)

## License

[MIT](LICENSE)
