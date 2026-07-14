"""Render clean, large-font table images and simple stat charts as PNGs.
Used both for the 'presented alone' slide and the dimmed spotlight background."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

plt.rcParams["font.family"] = "DejaVu Sans"

NAVY   = "#1B365D"
BLUE   = "#2E5B9A"
LBLUE  = "#E8F0FA"
ALT    = "#EEF3F9"
RED    = "#C02A2A"
GREEN  = "#1E7D4F"
GOLD   = "#D9A406"
GRAY   = "#64748B"
TEXT   = "#1E293B"


def table_png(out, headers, rows, col_widths=None, highlight=None,
              fontsize=20, header_fs=20, title=None, figw=13, rowh=0.62):
    """rows: list of list[str]. highlight: dict {(r,c): 'red'/'green'/'gold'} 0-based data rows."""
    nrows = len(rows) + 1
    ncols = len(headers)
    figh = rowh * nrows + (0.55 if title else 0.1)
    fig, ax = plt.subplots(figsize=(figw, figh), dpi=170)
    ax.axis("off")
    if title:
        ax.set_title(title, fontsize=header_fs+3, fontweight="bold", color=NAVY, pad=12)
    tbl = ax.table(cellText=[[str(c) for c in r] for r in rows],
                   colLabels=headers, cellLoc="center",
                   colWidths=col_widths, bbox=[0, 0, 1, 1])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(fontsize)
    hl = highlight or {}
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor("#FFFFFF")
        cell.set_linewidth(1.4)
        if r == 0:
            cell.set_facecolor(NAVY)
            cell.set_text_props(color="white", fontweight="bold", fontsize=header_fs)
        else:
            dr = r - 1
            key = hl.get((dr, c))
            if key:
                fc = {"red": "#FBE6E6", "green": "#E4F3EC", "gold": "#FCF3D8"}[key]
                tc = {"red": RED, "green": GREEN, "gold": "#8A6A00"}[key]
                cell.set_facecolor(fc)
                cell.set_text_props(color=tc, fontweight="bold")
            else:
                cell.set_facecolor(ALT if dr % 2 else "white")
                cell.set_text_props(color=TEXT)
        if c == 0 and r > 0:
            cell.set_text_props(ha="left")
            cell._loc = "left"
    plt.tight_layout(pad=0.6)
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("table_png", out)


def barh_png(out, labels, values, value_labels=None, colors=None, title=None,
             xlabel=None, fontsize=20, figw=12, figh=None, highlight_idx=None):
    n = len(labels)
    figh = figh or (1.2 + 0.85 * n)
    fig, ax = plt.subplots(figsize=(figw, figh), dpi=170)
    base = BLUE
    cols = colors or [GOLD if (highlight_idx is not None and i == highlight_idx) else base
                      for i in range(n)]
    y = range(n)
    bars = ax.barh(y, values, color=cols, height=0.62, zorder=3)
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=fontsize, color=TEXT)
    ax.invert_yaxis()
    ax.set_xlim(0, max(values) * 1.18)
    ax.tick_params(axis="x", labelsize=fontsize-4, colors=GRAY)
    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.grid(axis="x", color="#E2E8F0", zorder=0)
    vlabels = value_labels or [str(v) for v in values]
    for i, (b, vl) in enumerate(zip(bars, vlabels)):
        ax.text(b.get_width() + max(values)*0.015, b.get_y()+b.get_height()/2,
                vl, va="center", ha="left", fontsize=fontsize-1,
                fontweight="bold", color=NAVY)
    if title:
        ax.set_title(title, fontsize=fontsize+3, fontweight="bold", color=NAVY, pad=12, loc="left")
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=fontsize-3, color=GRAY)
    plt.tight_layout(pad=0.8)
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("barh_png", out)


def bignum_png(out, items, title=None, figw=12, figh=4.2):
    """items: list of (number, label, color) big stat tiles in a row."""
    n = len(items)
    fig, axes = plt.subplots(1, n, figsize=(figw, figh), dpi=170)
    if n == 1:
        axes = [axes]
    cmap = {"navy": NAVY, "blue": BLUE, "red": RED, "green": GREEN, "gold": "#B4870A"}
    for ax, (num, lab, col) in zip(axes, items):
        ax.axis("off")
        c = cmap.get(col, NAVY)
        ax.text(0.5, 0.62, num, ha="center", va="center", fontsize=64,
                fontweight="bold", color=c, transform=ax.transAxes)
        ax.text(0.5, 0.22, lab, ha="center", va="center", fontsize=19,
                color=TEXT, transform=ax.transAxes, wrap=True)
    if title:
        fig.suptitle(title, fontsize=24, fontweight="bold", color=NAVY, y=0.98)
    plt.tight_layout(pad=1.2)
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("bignum_png", out)
