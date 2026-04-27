"""
extract_figures_by_caption.py — Caption-aware figure extraction for medical PDFs.

WHY THIS EXISTS
═══════════════
PyMuPDF's `page.get_images(full=True)` returns embedded images in **xref order**
(the order they appear in the PDF resource dictionary), NOT in **spatial / reading
order**. When a single page has multiple figures, naming files as
`embedded_p{N}_1`, `embedded_p{N}_2` based on the extraction index produces
WRONG figure-number-to-content mappings.

Real example (Kappenstein 2026, Thyroid):
  Page 5 has FIG 2 (KM curves, top) and FIG 3 (forest plot, bottom).
  page.get_images() returned xref 87 (bottom, FIG 3) FIRST, then xref 86 (top, FIG 2).
  → Naive naming swapped FIG 2 and FIG 3.
  Page 6 had the same issue with FIG 4 / FIG 5.

THE FIX
═══════
1. Use `page.get_image_info(xrefs=True)` which DOES include each image's bbox.
2. Sort by bbox.y0 to get true spatial (top-to-bottom) order.
3. For each image, find the nearest "FIG. N" / "Figure N" caption text block
   located DIRECTLY BELOW (small y-distance) and HORIZONTALLY OVERLAPPING
   the image. Use that figure number to name the file.
4. Fallback to spatial-order name if no caption is found (e.g. publisher logos).

USAGE
═════
    from extract_figures_by_caption import extract_figures_with_captions
    saved = extract_figures_with_captions(pdf_path, output_dir)
    # saved is a list of dicts with: filename, fig_num (or None),
    # page, xref, bbox, size

VERIFICATION (mandatory after every run)
════════════════════════════════════════
After extraction, ALWAYS open each `figN.{ext}` file with the Read tool and
visually confirm the content matches what FIG N is described as in the paper.
Caption-matching is robust on standard journal layouts but can fail on:
  - Multi-panel figures with sub-captions only ("a)", "b)" without "FIG N")
  - Captions placed above figures (rare; this script searches BELOW)
  - Vector-only figures that don't appear as raster images in get_image_info()
"""
import os
import re
import fitz  # PyMuPDF

# Match captions starting with: FIG. 1 / FIG 1 / Figure 1 / FIGURE 1 / 圖 1 / 图 1
CAPTION_RE = re.compile(
    r"^\s*(?:FIG(?:URE)?\.?|圖|图)\s*(\d+)",
    re.IGNORECASE,
)

# Search window: a caption must be within this many points BELOW the image bottom
MAX_CAPTION_DISTANCE_PT = 60
# Minimum horizontal overlap between image and caption (in points)
MIN_HORIZONTAL_OVERLAP_PT = 50


def extract_figures_with_captions(pdf_path, out_dir, verbose=True):
    """
    Extract embedded raster images from a PDF and name them by their FIG N caption.

    Args:
        pdf_path: path to the PDF file.
        out_dir: directory to save extracted images.
        verbose: print progress to stdout.

    Returns:
        List of dicts, one per extracted image:
          {
            "filename": "fig2.jpeg",
            "fig_num": 2,                # int, or None for unmapped images
            "label": "FIG 2",            # human-readable
            "page": 5,                   # 1-indexed
            "xref": 86,
            "bbox": (x0, y0, x1, y1),
            "size": (width, height),
            "ext": "jpeg",
          }
    """
    os.makedirs(out_dir, exist_ok=True)
    doc = fitz.open(pdf_path)
    saved = []
    seen_xrefs = set()

    for page_idx in range(len(doc)):
        page = doc[page_idx]

        # ─── 1. Image info with bboxes (modern API, NOT xref order) ───
        try:
            img_infos = page.get_image_info(xrefs=True)
        except Exception:
            img_infos = []
        if not img_infos:
            continue

        # ─── 2. Sort by spatial position (top-to-bottom) ───
        img_infos.sort(key=lambda i: i["bbox"][1])

        # ─── 3. Collect candidate captions on this page ───
        captions = []
        for b in page.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            text = ""
            for line in b.get("lines", []):
                for span in line.get("spans", []):
                    text += span["text"]
            m = CAPTION_RE.match(text)
            if m:
                captions.append({
                    "fig_num": int(m.group(1)),
                    "y_top": b["bbox"][1],
                    "y_bottom": b["bbox"][3],
                    "x_left": b["bbox"][0],
                    "x_right": b["bbox"][2],
                    "preview": text[:60],
                })

        # ─── 4. Match each image to its caption & save ───
        for spatial_idx, info in enumerate(img_infos):
            xref = info.get("xref", 0)
            if xref in seen_xrefs:
                continue  # avoid duplicate extraction across pages
            seen_xrefs.add(xref)

            ix0, iy0, ix1, iy1 = info["bbox"]

            # Find nearest caption BELOW the image with horizontal overlap
            best = None
            best_dist = float("inf")
            for cap in captions:
                if cap["y_top"] < iy1:
                    continue
                # horizontal overlap (in points)
                h_overlap = min(ix1, cap["x_right"]) - max(ix0, cap["x_left"])
                if h_overlap < MIN_HORIZONTAL_OVERLAP_PT:
                    continue
                dist = cap["y_top"] - iy1
                if dist < best_dist and dist < MAX_CAPTION_DISTANCE_PT:
                    best_dist = dist
                    best = cap

            # Extract image bytes
            try:
                base = doc.extract_image(xref)
            except Exception as e:
                if verbose:
                    print(f"  ! could not extract xref {xref} on page {page_idx+1}: {e}")
                continue
            ext = base["ext"]

            # Build filename
            if best is not None:
                fig_num = best["fig_num"]
                # Avoid collisions if duplicate FIG numbers on different pages
                fname = f"fig{fig_num}.{ext}"
                if os.path.exists(os.path.join(out_dir, fname)):
                    fname = f"fig{fig_num}_p{page_idx+1}.{ext}"
                label = f"FIG {fig_num}"
            else:
                fig_num = None
                # Fallback: spatial position name
                fname = f"img_p{page_idx+1}_pos{spatial_idx+1}.{ext}"
                label = f"page {page_idx+1} pos {spatial_idx+1} (no caption)"

            fpath = os.path.join(out_dir, fname)
            with open(fpath, "wb") as f:
                f.write(base["image"])

            saved.append({
                "filename": fname,
                "fig_num": fig_num,
                "label": label,
                "page": page_idx + 1,
                "xref": xref,
                "bbox": info["bbox"],
                "size": (base["width"], base["height"]),
                "ext": ext,
            })

            if verbose:
                print(f"  Page {page_idx+1}  [{label}]  -> {fname}  "
                      f"({base['width']}x{base['height']}, xref={xref})")

    doc.close()
    return saved


def render_full_pages(pdf_path, out_dir, scale=2.5, verbose=True):
    """
    Tier-3 backup: render every page as PNG. Useful for tables (not embedded
    as raster images) or vector figures that don't appear in get_image_info().
    """
    os.makedirs(out_dir, exist_ok=True)
    doc = fitz.open(pdf_path)
    mat = fitz.Matrix(scale, scale)
    saved = []
    for i, page in enumerate(doc):
        pix = page.get_pixmap(matrix=mat)
        fname = f"page_{i+1}.png"
        fpath = os.path.join(out_dir, fname)
        pix.save(fpath)
        saved.append(fpath)
        if verbose:
            print(f"  Rendered: {fname}")
    doc.close()
    return saved


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Usage: python3 extract_figures_by_caption.py <pdf> <out_dir>")
        sys.exit(1)
    pdf, out = sys.argv[1], sys.argv[2]
    print(f"Extracting from: {pdf}\n")
    results = extract_figures_with_captions(pdf, out)
    print(f"\n✓ Saved {len(results)} files to {out}")
    n_with_caption = sum(1 for r in results if r["fig_num"] is not None)
    print(f"  ({n_with_caption} matched to FIG N captions, "
          f"{len(results) - n_with_caption} unmapped)")
