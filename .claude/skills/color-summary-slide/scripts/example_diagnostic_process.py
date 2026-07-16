"""
example_diagnostic_process.py — Worked example for the color-summary-slide skill.

Reproduces a 3-slide, colour-coded "diagnostic process" summary:
  ① presentation -> imaging timeline
  ② key-value data panel (e.g. CSF analysis) + interpretation stack + diagnosis
  ③ de-identified image panel + annotations

All names, dates and numbers below are FICTIONAL and illustrative only — they
exist to demonstrate the layout and colour-encoding. Replace every content dict
with your own (de-identified) data.

Run:  python3 example_diagnostic_process.py [optional_image.png] [out.pptx]

If no image is given, slide ③ draws a placeholder box, so the example runs
stand-alone.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from colorsummary import Deck, box, text, chip
from pptx.util import Inches
from pptx.enum.text import PP_ALIGN

IMG = sys.argv[1] if len(sys.argv) > 1 else None
OUT = sys.argv[2] if len(sys.argv) > 2 else "diagnostic_process.pptx"

deck = Deck()

# ---------------- SLIDE 1 : presentation -> imaging ----------------
# --- FICTIONAL illustrative case ---
s = deck.header("Diagnostic Process ①  —  Presentation → Imaging",
                "Example case · sample workup · (fictional data for layout demo)",
                page="1 / 3")
deck.legend(s, ["clinical", "imaging", "csf", "infection", "tumor"])
deck.banner(s, 0.5, 1.66, 12.33, 0.72, "clinical",
            [[("Day 1 Trigger  ", 15, True, "clinical"),
              ("New symptom X  +  marker A rising ", 14, False, "dark"),
              ("(high)", 15, True, "infection"),
              ("   →  initial hypothesis", 14, True, "dark")]])
deck.timeline(s, [
    {"tag": "Day 1", "title": "First scan", "type": "imaging",
     "lines": [("Incidental finding only", 13.5, True, "dark"),
               ("No target lesion", 12.5, False, "grey")]},
    {"tag": "Day 1", "title": "Second scan +C", "type": "imaging",
     "lines": [("Primary DDx excluded", 13.5, True, "infection"),
               ("Alternative finding seen", 13.5, True, "tumor"),
               ("(site described)", 12, False, "grey"),
               ("+ secondary finding", 12.5, False, "dark")]},
    {"tag": "Day 3", "title": "Fluid tap", "type": "csf",
     "lines": [("Pressure high (↑)", 13.5, True, "csf"),
               ("Protein high (↑↑)", 13.5, True, "csf"),
               ("Cells 0  /  cyto (–)", 12.5, False, "dark"),
               ("panel/culture (–)", 12, False, "grey")]},
    {"tag": "Day 7", "title": "Re-read", "type": "imaging",
     "lines": [("Finding CONFIRMED", 13.5, True, "tumor"),
               ("+ secondary finding", 12.5, False, "dark"),
               ("→ diagnosis set", 13, True, "navy")]},
])
deck.takeaway(s, [[("Key shift  ", 15, True, "sub"),
                   ("imaging excluded the primary hypothesis and redirected to the ", 14, False, "white"),
                   ("true compartment", 14, True, "mint"),
                   (".", 14, False, "white")]])

# ---------------- SLIDE 2 : data panel + interpretation ----------------
s = deck.header("Diagnostic Process ②  —  Fluid Analysis & Differential",
                "The pivotal test separating the two competing diagnoses (fictional values)",
                page="2 / 3")
deck.kv_panel(s, 0.5, 1.30, 6.05, 5.55, "Fluid Analysis  (Day 3)", "csf", rows=[
    ("Opening pressure", "high", "↑", "infection"),
    ("Closing pressure", "normal", "", ""),
    ("Protein", "very high", "↑↑", "infection"),
    ("Albumin", "high", "↑", "infection"),
    ("Glucose", "normal", "normal", "tumor"),
    ("Cell count", "0 /µL", "—", "tumor"),
    ("RBC", "few", "", ""),
    ("Lactate / LDH", "n / n", "", ""),
    ("Cytology", "Negative", "path (–)", "clinical"),
    ("Panel / culture", "Negative", "", "tumor"),
])
rx, rw = 6.85, 5.98
deck.card(s, rx, 1.30, rw, 1.62, "tumor", "Pattern A (supports Dx X)",
          [[("High protein + high pressure with ", 13.5, False, "dark"),
            ("no cells", 13.5, True, "tumor")],
           [("→ classic pattern of ", 13.5, False, "dark"),
            ("diagnosis X", 13.5, True, "tumor")]])
deck.card(s, rx, 3.04, rw, 1.62, "infection", "Against the alternative",
          [[("Normal glucose, ", 13.5, False, "dark"), ("no pleocytosis", 13.5, True, "infection"),
            (", panel/cultures negative.", 13.5, False, "dark")],
           [("Caveat: ", 13, True, "clinical"),
            ("a negative test does NOT fully exclude X.", 13, True, "dark")]])
deck.card(s, rx, 4.78, rw, 2.07, "diagnosis", "Diagnosis",
          [[("Diagnosis X", 16, True, "white")],
           [("from underlying condition Y", 14, True, "white")],
           [("", 6, False, "white")],
           [("Confirmed by imaging + fluid pattern +", 12.5, False, "sub")],
           [("negative alternative workup + trajectory.", 12.5, False, "sub")]], solid=True)

# ---------------- SLIDE 3 : image panel ----------------
s = deck.header("Diagnostic Process ③  —  Key Image",
                "Modality · sequence · view (fictional annotations)", page="3 / 3")
ix, iy, ih = 0.5, 1.35, 5.35
if IMG and os.path.exists(IMG):
    right = deck.image(s, IMG, x=ix, y=iy, height=ih, border="imaging",
                       caption="Image with patient identifiers removed")
else:
    box(s, ix, iy, 5.3, ih, fill="light", line="imaging", lw=1.5)
    text(s, ix, iy + ih / 2 - 0.3, 5.3, 0.6,
         [[("[ de-identified image here ]", 14, True, "grey")]], align=PP_ALIGN.CENTER)
    right = ix + 5.3
rx = right + 0.35; rw = deck.W - rx - 0.5
deck.card(s, rx, 1.35, rw, 2.75, "imaging", "Image findings",
          [[("• ", 13.5, True, "imaging"), ("Primary DDx not seen — ", 13.5, False, "dark"),
            ("excluded", 13.5, True, "infection")],
           [("• ", 13.5, True, "imaging"), ("Positive finding A", 13.5, True, "tumor"),
            (" — at described site", 13, False, "dark")],
           [("• ", 13.5, True, "imaging"), ("Secondary finding B", 13.5, True, "tumor"),
            (", to be confirmed", 13, False, "dark")],
           [("• ", 13.5, True, "imaging"), ("Incidental benign finding", 13, False, "dark")]])
deck.card(s, rx, 4.28, rw, 1.35, "diagnosis", "Conclusion",
          [[("Finding A consistent with diagnosis X", 13.5, True, "white")],
           [("Secondary finding B, correlate clinically", 13.5, True, "white")]], solid=True)
deck.card(s, rx, 5.78, rw, 0.92, "clinical", "Teaching point",
          [[("State the one lesson the reader should remember.", 12.5, False, "dark")]])

print("saved", deck.save(OUT))
