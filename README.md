# Journal Presentation

Claude Code skills for converting medical papers into professional presentations — designed for journal reading sessions at morning conferences.

## Skills

### `/journal-reading` — PDF to PPTX
Converts a medical paper PDF (+ supplements) into a fully editable PowerPoint presentation using `python-pptx`. Extracts figures/tables via PyMuPDF, mirrors the paper's section structure, and applies clean medical aesthetics.

### `/presentation-website` — PDF/PPTX to HTML
Generates a scrollable, slide-based HTML presentation website from a medical paper. Features include:
- Keyboard & presentation clicker navigation (Arrow keys, Space, PageUp/PageDown)
- Dot navigation with hover tooltips & progress bar
- Double-click source text popup for Q&A fact-checking
- Inline editing with auto-save on exit
- Screenshot-based PDF/PPTX download (html2canvas + jsPDF/PptxGenJS)
- Presenter mode (press P) for clean projection
- Self-contained portable HTML (base64-embedded images)

### `/notebooklm-to-editable-pptx` — Image PPTX to Editable PPTX
Converts NotebookLM-generated image-based slides into fully editable PowerPoint using native macOS Vision OCR (Swift).

## Project Structure

```
.claude/skills/
├── journal-reading/
│   ├── SKILL.md
│   └── scripts/           # python-pptx helper scripts
├── presentation-website/
│   ├── SKILL.md
│   └── templates/          # HTML template reference
└── notebooklm-to-editable-pptx/
    ├── SKILL.md
    └── scripts/            # OCR & extraction scripts
```

## Dependencies

```bash
pip3 install pymupdf python-pptx
```

macOS required for `/notebooklm-to-editable-pptx` (uses native Vision framework).

## Usage

These skills are designed to be used with [Claude Code](https://claude.com/claude-code). Place the `.claude/skills/` directory in your project root and invoke skills via slash commands.

## License

[MIT](LICENSE)
