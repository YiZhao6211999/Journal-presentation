"""
example_conference_intro.py — Worked example for the "conference intro" style
of the color-summary-slide skill.

Reproduces a SINGLE-slide multidisciplinary-conference / tumor-board *intro*:
  · two-line ID header  (masked name · demographics · chart # / full diagnosis)
  · a framed decision "question" as the subtitle
  · left  — Hospital Course  (住院大事記): a vertical dated milestone list
  · right — Imaging Excerpts (影像摘錄): stacked outside-CT / in-house-MRI cards
  · a navy "Ask" bar stating exactly what the presenter wants from the panel

Use this style when the deliverable is the OPENING slide of an MDT / tumor board
whose purpose is to hand a case to another specialty (e.g. radiology) with a
sharp question — not a full teaching walkthrough.

All names, dates and numbers below are FICTIONAL and illustrative only. Replace
every content value with your own case data. `name` must be de-identified (mask
the middle character, e.g. "王O明"); only include a real chart number for an
internal conference where local convention allows it, and never commit a filled
slide that contains patient data (see skill.md "Output").

Run:  python3 example_conference_intro.py [out.pptx]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from colorsummary import Deck

OUT = sys.argv[1] if len(sys.argv) > 1 else "conference_intro.pptx"

deck = Deck()

# ---- two-line patient-identifier header (FICTIONAL) ----
s = deck.id_header(
    name="王O明",
    demo="62 y/o F",
    chart="Chart # 0000000",
    diagnosis="Locally advanced rectosigmoid adenocarcinoma, cT4bN2M0, Stage IIIc "
              "— urinary bladder / left-ureter invasion",
    page="1 / 1")

# ---- colour legend ----
deck.legend(s, [("clinical", "Hospital course"), ("imaging", "Imaging"),
                ("diagnosis", "Decision / ask")], y=1.46)

# ---- subtitle = the decision question ----
deck.question(s,
    "Surgical resection  vs  neoadjuvant first ?   ",
    "Can neoadjuvant chemotherapy downstage the T4b bladder invasion enough to preserve the bladder ?",
    y=1.86)

# ---- LEFT: Hospital Course (住院大事記) — vertical milestone list ----
deck.milestones(s, 0.5, 2.52, 6.1, 3.40, "Hospital Course · MM/DD–MM/DD", "clinical",
    rows=[
        ("Day 1",  "Admission; colonoscopy → adenocarcinoma (circumferential, ~50 mm)"),
        ("Day 3",  "Cystoscopy: bladder-neck bulging; retrograde stent failed"),
        ("Day 5",  "Port-A implantation"),
        ("Day 6",  "Percutaneous nephrostomy;  chemo cycle #1 (Day 6–8)"),
        ("Day 8",  "MRI pelvis"),
        ("Day 10", "Antegrade double-J (tumor stent) + PCN revision"),
        ("Day 12", "Discharge, stable"),
    ],
    foot=("Molecular", "MSS, BRAF(wt), RAS pending · CEA 0.0, CA19-9 0.00"))

# ---- RIGHT: Imaging Excerpts (影像摘錄) — outside CT + in-house MRI ----
deck.card(s, 6.85, 2.52, 5.98, 1.42, "imaging", "Outside CT · Abd CT (outside film)", [
    [("Sigmoid/rectal cancer, invasion of", 12, False, "dark")],
    [("urinary bladder + lower ureter", 12, True, "imaging")],
    [("Regional LAPs  ·  cT4bN2M0", 12, False, "dark")],
])

deck.card(s, 6.85, 4.04, 5.98, 1.88, "imaging", "In-house MRI · YYYY/MM/DD", [
    [("~9 cm tumor — direct invasion:", 12, True, "imaging")],
    [("bladder post-sup wall, seminal vesicles,", 11.5, False, "dark")],
    [("pelvic side wall; involves trigone", 11.5, False, "dark")],
    [("L / R ureteric orifice at tumor borders", 11.5, False, "dark")],
    [("+LAPs (IMA/IMV) · mild hydronephrosis", 11.5, False, "dark")],
])

# ---- navy "Ask" bar — the concrete request to the panel ----
deck.takeaway(s, [[("Ask Radiology  ", 14, True, "mint"),
    ("Compare outside CT & in-house MRI — is up-front bladder-preserving resection feasible, or does "
     "neoadjuvant chemo offer meaningful downstaging for bladder preservation?  Advise restaging modality & timing.",
     11.5, False, "white")]],
    y=6.04, h=0.88)

print("saved", deck.save(OUT))
