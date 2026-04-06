"""
generate_case_report_pptx.py — Case-report-specific helper functions.

Extends generate_aesthetic_pptx.py with timeline, fluid balance, lab trend,
vital signs, body region, Parkland formula, and image comparison helpers.

These functions are designed to be inlined into the generated script alongside
the base helpers from generate_aesthetic_pptx.py.
"""

import os
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Assumes all constants and base functions from generate_aesthetic_pptx.py
# are already available (DEEP_BLUE, MEDIUM_BLUE, DARK_TEXT, ACCENT_RED,
# SUCCESS_GREEN, WHITE, MUTED_GRAY, LIGHT_BG, CARD_BORDER, HIGHLIGHT_BG,
# KEY_POINT_BG, TABLE_ALT_ROW, set_run, _add_shape_with_fill, _add_card_bg,
# add_styled_table, add_highlight_box, add_key_point, add_caption, etc.)


def add_pbd_timeline_header(slide, days, current_idx, top=Inches(1.3),
                            past_color=None, current_color=None, future_color=None):
    """
    Mini-timeline indicator (Pattern L) for daily-course slides.

    Renders a horizontal PBD/post-event day timeline at the top of a content
    slide. The container is sized so the leftmost and rightmost day labels
    (e.g. "PBD0\\nFire", "PBD8\\nExpired") always stay inside the box.

    days: list of strings — one label per day, e.g. ["PBD0\\nFire", "PBD1\\nAdmit", ..., "PBD8\\nExpired"]
    current_idx: int — which day is the focus of the current slide (0-based)
    top: container top (Inches)

    Color rule:
      - past days   → MEDIUM_BLUE (default)
      - current day → DEEP_BLUE / accent (default)
      - future days → muted gray (default)
    """
    if past_color is None:
        past_color = MEDIUM_BLUE
    if current_color is None:
        current_color = DEEP_BLUE
    if future_color is None:
        future_color = RGBColor(0xC8, 0xCE, 0xD4)

    n = len(days)
    if n == 0:
        return

    # Container — wide enough for edge labels (12.33" of usable width)
    cont_left = Inches(0.5)
    cont_top = top
    cont_w = Inches(12.33)
    cont_h = Inches(0.7)
    cont = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, cont_left, cont_top, cont_w, cont_h)
    cont.fill.solid()
    cont.fill.fore_color.rgb = LIGHT_BG
    cont.line.color.rgb = RGBColor(0xDE, 0xE2, 0xE6)
    cont.line.width = Pt(0.5)

    # Inner timeline track
    track_left = Inches(1.1)
    track_right = Inches(11.65)
    track_y = cont_top + Inches(0.18)
    _add_shape_with_fill(slide, track_left, track_y, track_right - track_left,
                         Inches(0.03), past_color)

    oval_size = Inches(0.2)
    label_w = Inches(0.9)
    span = track_right - track_left

    for i, day_label in enumerate(days):
        if n == 1:
            cx = track_left + span // 2
        else:
            cx = track_left + int(span * i / (n - 1))

        if i == current_idx:
            color = current_color
        elif i < current_idx:
            color = past_color
        else:
            color = future_color

        oval = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            cx - oval_size // 2, track_y - oval_size // 2 + Inches(0.015),
            oval_size, oval_size,
        )
        oval.fill.solid()
        oval.fill.fore_color.rgb = color
        oval.line.fill.background()

        lbl = slide.shapes.add_textbox(
            cx - label_w // 2, track_y + Inches(0.18), label_w, Inches(0.34)
        )
        ltf = lbl.text_frame
        ltf.word_wrap = True
        ltf.margin_left = ltf.margin_right = ltf.margin_top = ltf.margin_bottom = 0
        for j, line in enumerate(day_label.split("\n")):
            lp = ltf.paragraphs[0] if j == 0 else ltf.add_paragraph()
            lp.alignment = PP_ALIGN.CENTER
            set_run(lp, line, Pt(10), color, bold=(i == current_idx))


# ── Normal Ranges for Vital Signs ────────────────────────────
VITAL_NORMAL = {
    "SBP": (90, 140), "DBP": (60, 90), "HR": (60, 100),
    "RR": (12, 20), "Temp": (36.0, 37.5), "SpO2": (95, 100),
}


def add_timeline_bar(slide, events, top=Inches(1.6), height=Inches(5.0)):
    """
    Draw a horizontal timeline with event markers and description cards.

    events: list of (time_label, event_text, is_critical) tuples.
      - time_label: str — e.g., "20:00", "Hour 4", "Day 2"
      - event_text: str — description of the event
      - is_critical: bool — True for critical events (red marker)

    Layout:
      - Horizontal line from left to right
      - Circular markers at evenly spaced positions
      - Time labels above markers
      - Event descriptions in card boxes below markers
    """
    n = len(events)
    if n == 0:
        return

    x_start = Inches(0.8)
    x_end = Inches(12.5)
    line_y = top + Inches(1.2)
    total_w = x_end - x_start

    # Horizontal timeline line
    _add_shape_with_fill(slide, x_start, line_y, total_w, Inches(0.04), MEDIUM_BLUE)

    for i, (time_label, event_text, is_critical) in enumerate(events):
        # Position each marker evenly
        if n == 1:
            x_pos = x_start + total_w // 2
        else:
            x_pos = x_start + int(total_w * i / (n - 1))

        marker_color = ACCENT_RED if is_critical else DEEP_BLUE
        marker_size = Inches(0.28)

        # Marker circle
        circle = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            x_pos - marker_size // 2, line_y - marker_size // 2 + Inches(0.02),
            marker_size, marker_size
        )
        circle.fill.solid()
        circle.fill.fore_color.rgb = marker_color
        circle.line.fill.background()

        # Time label above marker
        label_w = Inches(1.4)
        txBox = slide.shapes.add_textbox(
            x_pos - label_w // 2, line_y - Inches(1.0),
            label_w, Inches(0.7)
        )
        tf = txBox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        set_run(p, time_label, Pt(12), marker_color, bold=True)

        # Event card below marker
        card_w = Inches(1.6)
        card_h = Inches(1.2)
        card_left = x_pos - card_w // 2
        card_top = line_y + Inches(0.4)

        # Alternate card position (above/below) if events are close
        if n > 6 and i % 2 == 1:
            card_top = line_y - Inches(2.0)

        # Card background
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            card_left, card_top, card_w, card_h
        )
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = RGBColor(0xDE, 0xE2, 0xE6)
        card.line.width = Pt(0.75)

        tf2 = card.text_frame
        tf2.word_wrap = True
        tf2.margin_left = Inches(0.08)
        tf2.margin_right = Inches(0.08)
        tf2.margin_top = Inches(0.05)
        tf2.margin_bottom = Inches(0.05)
        p2 = tf2.paragraphs[0]
        set_run(p2, event_text, Pt(11), DARK_TEXT, bold=False)


def add_io_table(slide, shift_data, totals,
                 left=Inches(0.6), top=Inches(1.4), width=Inches(12.0),
                 uop_target_ml_hr=None):
    """
    Add an I/O balance table with shift-based data and UOP target highlighting.

    shift_data: list of dicts, each with keys:
      {
        "shift": "白班 07-15" or "Day" or "0-8h",
        "iv_fluids": "2147",
        "colloid": "360",
        "blood": "",
        "enteral": "140",
        "total_in": "2647",
        "uop": "125",
        "other_out": "",
        "total_out": "125",
        "balance": "+2522"
      }

    totals: dict with same keys for the 24h summary row.
    uop_target_ml_hr: optional int — if set, UOP values below target are highlighted red.
    """
    headers = ["Shift", "IV Fluids", "Colloid/Albumin", "Blood Products",
               "Enteral", "Total In", "UOP", "Other Out", "Total Out", "Balance"]

    data_rows = []
    for row in shift_data:
        data_rows.append([
            row.get("shift", ""),
            row.get("iv_fluids", ""),
            row.get("colloid", ""),
            row.get("blood", ""),
            row.get("enteral", ""),
            row.get("total_in", ""),
            row.get("uop", ""),
            row.get("other_out", ""),
            row.get("total_out", ""),
            row.get("balance", ""),
        ])

    # Add totals row
    if totals:
        total_row = [
            totals.get("shift", "24h Total"),
            totals.get("iv_fluids", ""),
            totals.get("colloid", ""),
            totals.get("blood", ""),
            totals.get("enteral", ""),
            totals.get("total_in", ""),
            totals.get("uop", ""),
            totals.get("other_out", ""),
            totals.get("total_out", ""),
            totals.get("balance", ""),
        ]
        data_rows.append(total_row)

    rows = len(data_rows) + 1  # +1 for header
    cols = len(headers)
    height = Inches(0.5 + 0.40 * rows)

    shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = shape.table

    # Header row
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = DEEP_BLUE
        tf = cell.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        set_run(p, h, Pt(12), WHITE, bold=True)

    # Data rows
    for r, row_data in enumerate(data_rows):
        is_total_row = (r == len(data_rows) - 1 and totals)
        for c, cell_val in enumerate(row_data):
            cell = table.cell(r + 1, c)
            tf = cell.text_frame
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if c > 0 else PP_ALIGN.LEFT

            # Determine text color and style
            text_color = DARK_TEXT
            bold = False

            if is_total_row:
                bold = True
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(0xD6, 0xE9, 0xF8)
            elif r % 2 == 1:
                cell.fill.solid()
                cell.fill.fore_color.rgb = TABLE_ALT_ROW

            # Highlight low UOP in red (column index 6)
            if c == 6 and cell_val and uop_target_ml_hr:
                try:
                    uop_val = float(cell_val)
                    # Each shift is ~8 hours, so target = uop_target_ml_hr * 8
                    if uop_val < uop_target_ml_hr * 8:
                        text_color = ACCENT_RED
                        bold = True
                except ValueError:
                    pass

            # Highlight strongly positive balance in red (column index 9)
            if c == 9 and cell_val:
                try:
                    bal_val = float(cell_val.replace("+", ""))
                    if bal_val > 2000:
                        text_color = ACCENT_RED
                except ValueError:
                    pass

            set_run(p, str(cell_val), Pt(13), text_color, bold=bold)

    return shape


def add_lab_trend_table(slide, lab_items, dates,
                        left=Inches(0.6), top=Inches(1.4), width=Inches(12.0)):
    """
    Display serial lab values across dates with abnormal highlighting.

    lab_items: list of dicts:
      {
        "name": "Creatinine",
        "unit": "mg/dL",
        "normal": (0.7, 1.2),  # (low, high) — values outside are flagged
        "values": ["1.37", "1.08", "1.62", "2.35", "3.28", "3.88", ""]
      }

    dates: list of date strings matching value positions — e.g., ["03/12", "03/13", ...]
    """
    headers = ["Lab Test"] + dates
    data_rows = []

    for item in lab_items:
        row = [f"{item['name']} ({item.get('unit', '')})"]
        normal = item.get("normal", None)

        for val_str in item["values"]:
            if not val_str or val_str == "-":
                row.append("-")
                continue
            try:
                val = float(val_str)
                if normal and (val < normal[0] or val > normal[1]):
                    row.append({"red": val_str})
                else:
                    row.append(val_str)
            except ValueError:
                row.append(val_str)

        data_rows.append(row)

    return add_styled_table(slide, headers, data_rows, left, top, width)


def add_vital_signs_cards(slide, vitals, top=Inches(1.6)):
    """
    Display key vital signs in card-like boxes across the slide.

    vitals: list of (label, value, unit) tuples.
      e.g., [("BP", "203/125", "mmHg"), ("HR", "91", "bpm"), ...]

    Cards are arranged horizontally with abnormal values in red.
    """
    n = len(vitals)
    if n == 0:
        return

    card_w = Inches(1.8)
    card_h = Inches(1.6)
    gap = Inches(0.2)
    total_w = n * card_w + (n - 1) * gap
    x_start = (Inches(13.333) - total_w) // 2  # center horizontally

    for i, (label, value, unit) in enumerate(vitals):
        x = x_start + i * (card_w + gap)

        # Determine if abnormal
        is_abnormal = False
        try:
            # Handle BP specially
            if label in ("BP", "SBP"):
                sbp = float(value.split("/")[0])
                is_abnormal = sbp < 90 or sbp > 140
            elif label == "Temp":
                temp = float(value.replace("°C", "").strip())
                is_abnormal = temp < 36.0 or temp > 37.5
            elif label == "HR":
                is_abnormal = float(value) < 60 or float(value) > 100
            elif label == "RR":
                is_abnormal = float(value) < 12 or float(value) > 20
            elif label == "SpO2":
                is_abnormal = float(value.replace("%", "")) < 95
        except (ValueError, IndexError):
            pass

        # Card background
        accent_color = ACCENT_RED if is_abnormal else CARD_BORDER
        _add_card_bg(slide, x, top, card_w, card_h, accent_color=accent_color)

        # Label (small, muted)
        label_box = slide.shapes.add_textbox(x + Inches(0.15), top + Inches(0.15),
                                              card_w - Inches(0.3), Inches(0.3))
        tf = label_box.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        set_run(p, label, Pt(13), MUTED_GRAY, bold=False)

        # Value (large, bold)
        val_color = ACCENT_RED if is_abnormal else DARK_TEXT
        val_box = slide.shapes.add_textbox(x + Inches(0.1), top + Inches(0.45),
                                            card_w - Inches(0.2), Inches(0.8))
        tf2 = val_box.text_frame
        tf2.word_wrap = True
        p2 = tf2.paragraphs[0]
        p2.alignment = PP_ALIGN.CENTER
        set_run(p2, value, Pt(26), val_color, bold=True)

        # Unit (small, muted)
        unit_box = slide.shapes.add_textbox(x + Inches(0.15), top + Inches(1.2),
                                             card_w - Inches(0.3), Inches(0.3))
        tf3 = unit_box.text_frame
        p3 = tf3.paragraphs[0]
        p3.alignment = PP_ALIGN.CENTER
        set_run(p3, unit, Pt(11), MUTED_GRAY, bold=False)


def add_body_region_table(slide, regions, total_tbsa,
                          left=Inches(0.6), top=Inches(1.4), width=Inches(12.0)):
    """
    TBSA assessment table by body region with burn degree breakdown.

    regions: list of (region_name, second_degree_pct, third_degree_pct, total_pct) tuples.
    total_tbsa: str — grand total TBSA percentage.
    """
    headers = ["Body Region", "2nd Degree (%)", "3rd Degree (%)", "Total TBSA (%)"]

    data = []
    for region, d2, d3, total in regions:
        d3_cell = {"red": str(d3)} if d3 and float(d3) > 0 else str(d3) if d3 else "0"
        data.append([region, str(d2) if d2 else "0", d3_cell, str(total)])

    # Add total row
    data.append([{"red": "TOTAL"}, "", "", {"red": total_tbsa}])

    return add_styled_table(slide, headers, data, left, top, width)


def add_parkland_box(slide, weight_kg, tbsa_pct, actual_first_8h, actual_next_16h,
                     left=Inches(0.6), top=Inches(1.4)):
    """
    Display Parkland formula calculation with expected vs actual comparison.

    Creates two elements:
    1. Formula highlight box showing the calculation
    2. Comparison table: Expected vs Actual with deviation

    weight_kg: float — patient weight in kg
    tbsa_pct: float — total burn surface area percentage
    actual_first_8h: float — actual fluid given in first 8 hours (mL)
    actual_next_16h: float — actual fluid given in next 16 hours (mL)
    """
    total_expected = 4 * weight_kg * tbsa_pct
    first_8h_expected = total_expected / 2
    next_16h_expected = total_expected / 2

    # Formula box
    formula_lines = [
        ("Parkland Formula:", f"4 mL x {weight_kg} kg x {tbsa_pct}% TBSA"),
        ("Total 24h Volume:", f"{total_expected:.0f} mL"),
        ("First 8h (50%):", f"{first_8h_expected:.0f} mL"),
        ("Next 16h (50%):", f"{next_16h_expected:.0f} mL"),
    ]
    add_highlight_box(slide, formula_lines, left, top, width=Inches(5.5),
                      font_size=Pt(18))

    # Comparison table
    headers = ["Period", "Expected (mL)", "Actual (mL)", "Deviation"]
    dev_8h = ((actual_first_8h - first_8h_expected) / first_8h_expected * 100) if first_8h_expected > 0 else 0
    dev_16h = ((actual_next_16h - next_16h_expected) / next_16h_expected * 100) if next_16h_expected > 0 else 0
    dev_total = (((actual_first_8h + actual_next_16h) - total_expected) / total_expected * 100) if total_expected > 0 else 0

    def _dev_cell(pct):
        s = f"{pct:+.0f}%"
        if abs(pct) > 30:
            return {"red": s}
        return s

    data = [
        ["First 8h", f"{first_8h_expected:.0f}", f"{actual_first_8h:.0f}", _dev_cell(dev_8h)],
        ["Next 16h", f"{next_16h_expected:.0f}", f"{actual_next_16h:.0f}", _dev_cell(dev_16h)],
        ["24h Total", f"{total_expected:.0f}", f"{actual_first_8h + actual_next_16h:.0f}", _dev_cell(dev_total)],
    ]

    add_styled_table(slide, headers, data,
                     left=Inches(6.5), top=top, width=Inches(6.0))


def add_image_comparison(slide, images, top=Inches(1.4)):
    """
    Place 2–4 dated images side by side for serial comparison.

    images: list of (file_path, date_label) tuples.
    """
    n = len(images)
    if n == 0:
        return

    # Calculate widths
    total_w = Inches(12.0)
    gap = Inches(0.3)
    avail = total_w - gap * (n - 1)
    img_w = avail // n
    x_start = Inches(0.6)

    for i, (path, date_label) in enumerate(images):
        x = x_start + i * (img_w + gap)

        # Add image
        if os.path.exists(path):
            try:
                pic = slide.shapes.add_picture(path, x, top, width=img_w)
                # Calculate bottom of image for caption positioning
                img_bottom = pic.top + pic.height
            except Exception:
                img_bottom = top + Inches(4.0)
        else:
            img_bottom = top + Inches(4.0)
            # Placeholder rectangle
            placeholder = slide.shapes.add_shape(
                MSO_SHAPE.RECTANGLE, x, top, img_w, Inches(4.0)
            )
            placeholder.fill.solid()
            placeholder.fill.fore_color.rgb = RGBColor(0xEE, 0xEE, 0xEE)
            placeholder.line.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)

        # Date label below image
        label_box = slide.shapes.add_textbox(x, img_bottom + Inches(0.1),
                                              img_w, Inches(0.35))
        tf = label_box.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        set_run(p, date_label, Pt(14), DEEP_BLUE, bold=True)


def add_case_title_slide(prs, case_type, chief_complaint, demographics,
                          presenter="", supervisor="", date=""):
    """
    Case report title slide — shows case type label, chief complaint as title,
    and key demographics.

    case_type: str — "M&M Conference" / "Case Report" / "Morning Conference"
    chief_complaint: str — main presentation (used as title)
    demographics: str — e.g., "74 y/o Male | 60% TBSA Flame Burn"
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _set_slide_bg(slide, DEEP_BLUE)

    # Top accent line
    _add_shape_with_fill(slide, 0, 0, Inches(13.333), Inches(0.08), MEDIUM_BLUE)

    # Case type label (small, gold)
    txBox0 = slide.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.7), Inches(0.5))
    tf0 = txBox0.text_frame
    p0 = tf0.paragraphs[0]
    set_run(p0, case_type.upper(), Pt(18), RGBColor(0xFF, 0xD7, 0x00), bold=True)

    # Chief complaint as title
    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.7), Inches(2.2))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    set_run(p, chief_complaint, Pt(34), WHITE, bold=True)

    # Demographics
    txBox2 = slide.shapes.add_textbox(Inches(0.8), Inches(3.5), Inches(11.7), Inches(1.0))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    set_run(p2, demographics, Pt(20), RGBColor(0xCC, 0xDD, 0xEE), bold=False)

    # Presenter info
    if presenter or supervisor:
        _add_shape_with_fill(slide, Inches(0.8), Inches(5.5), Inches(11.7), Inches(0.02),
                             RGBColor(0x40, 0x60, 0x90))
        info_parts = []
        if presenter:
            info_parts.append(f"Presenter: {presenter}")
        if supervisor:
            info_parts.append(f"Supervisor: {supervisor}")
        if date:
            info_parts.append(date)
        txBox4 = slide.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(11.7), Inches(1.0))
        tf4 = txBox4.text_frame
        tf4.word_wrap = True
        for i, part in enumerate(info_parts):
            p5 = tf4.paragraphs[0] if i == 0 else tf4.add_paragraph()
            set_run(p5, part, Pt(16), RGBColor(0xCC, 0xCC, 0xCC), bold=False)

    return slide
