"""
Build a 4-slide color-summary deck for an IBD meeting:
  1. Overview      2. Course (timeline)      3. Findings      4. Discussion (DDx: UC / IRAE / endometriosis)

De-identified: 47F only; no name, ID, DOB, chart number.
"""
import sys, os
sys.path.insert(0, "/home/user/Journal-presentation/.claude/skills/color-summary-slide/scripts")
from colorsummary import Deck, box, text, chip
from pptx.enum.text import PP_ALIGN

OUT = sys.argv[1] if len(sys.argv) > 1 else "ibd_meeting.pptx"
deck = Deck()

# ==================================================================
# SLIDE 1 — OVERVIEW
# ==================================================================
s = deck.header("IBD Meeting  —  Rectal Submucosal Lesion",
                "47 y/o female · 2-yr cyclical abdominal pain · FOBT (+) on screening · r/o endometriosis vs IBD",
                page="1 / 4")
deck.legend(s, ["clinical", "imaging", "lab", ("infection", "Against / neg"),
                ("tumor", "Path (+)"), "diagnosis"])

deck.banner(s, 0.5, 1.66, 12.33, 0.80, "clinical",
            [[("Presentation   ", 15, True, "clinical"),
              ("47F, 2-yr lower-abdominal pain worse with menses + difficult defecation; ", 13.5, False, "dark"),
              ("health-check FOBT (+)", 13.5, True, "infection"),
              (" → referred for suspected endometriosis with colonic involvement.", 13.5, False, "dark")]])

# Background profile panel (left)
deck.kv_panel(s, 0.5, 2.70, 6.05, 3.95, "Background", "clinical",
              key_w=2.25, val_w=2.35, flag_w=1.0, rows=[
    ("Obstetric", "P2, s/p C/S x2", "", ""),
    ("Gynecologic", "Adenomyosis, s/p Mirena", "", ""),
    ("", "Endometriosis, s/p OCP*", "", ""),
    ("IUD", "Dislocation, s/p lap removal", "", ""),
    ("Prior GI", "Bowel obstruction (r/o)", "", ""),
    ("Bleeding risk", "Hereditary hemophilia A", "F.VIII", "danger"),
    ("Family hx", "Hemophilia (father)", "", ""),
])

# Clinical question (right)
deck.card(s, 6.85, 2.70, 5.98, 1.72, "imaging", "Why the colorectal work-up?",
          [[("Gynecologic Dx assumed for years, but ", 13, False, "dark"),
            ("screening FOBT turned positive", 13, True, "infection"),
            (".", 13, False, "dark")],
           [("Colonoscopy found ", 13, False, "dark"),
            ("submucosal rectal lesions", 13, True, "imaging"),
            (" — not a simple mucosal disease.", 13, False, "dark")]])

deck.card(s, 6.85, 4.54, 5.98, 2.11, "diagnosis", "Clinical question",
          [[("Rectosigmoid submucosal lesion", 16, True, "white")],
           [("", 5, False, "white")],
           [("Deep infiltrating endometriosis", 13.5, True, "mint"),
            ("  vs", 13.5, False, "sub")],
           [("Inflammatory bowel disease (UC)", 13.5, True, "sub"),
            ("  vs", 13.5, False, "sub")],
           [("Immune-related / other colitis?", 13.5, True, "sub")]], solid=True)

deck.takeaway(s, [[("Set-up  ", 15, True, "sub"),
                   ("a reproductive-age woman with cyclical pain + FOBT(+) + a ", 13.5, False, "white"),
                   ("submucosal", 13.5, True, "mint"),
                   (" rectal lesion — the DDx spans gynecology and IBD.", 13.5, False, "white")]])

# ==================================================================
# SLIDE 2 — COURSE (timeline)
# ==================================================================
s = deck.header("Clinical Course  —  Imaging → Scope → Pathology",
                "From cross-sectional imaging to tissue diagnosis and surgical plan", page="2 / 4")
deck.legend(s, ["imaging", ("tumor", "Path (+)"), "diagnosis"])

deck.timeline(s, [
    {"tag": "2025/03", "title": "Abd CT (outside)", "type": "imaging",
     "lines": [("No transitional zone", 13, True, "dark"),
               ("No mechanical obstruction", 12, False, "grey"),
               ("Later CT: no bowel", 12, False, "grey"),
               ("dilatation", 12, False, "grey")]},
    {"tag": "2026/01", "title": "Pelvic MRI", "type": "imaging",
     "lines": [("2.6 x 1.9 cm cystic", 13, True, "imaging"),
               ("lesion, rectouterine", 12.5, False, "dark"),
               ("pouch + rectal adhesion", 12.5, False, "dark"),
               ("→ endometriosis +", 12.5, True, "tumor"),
               ("adenomyosis", 12.5, False, "grey")]},
    {"tag": "2026/06", "title": "Colonoscopy", "type": "imaging",
     "lines": [("2 submucosal", 13, True, "imaging"),
               ("indurations, hyperemic", 12.5, False, "dark"),
               ("mucosa; RS jct + upper", 12.5, False, "dark"),
               ("rectum, lowest 8 cm", 12.5, False, "dark"),
               ("s/p biopsy", 12, False, "grey")]},
    {"tag": "2026/06", "title": "Pathology (PAX8)", "type": "tumor",
     "lines": [("PAX8(+) endometrial", 13, True, "tumor"),
               ("glands → endometriosis", 12.5, True, "tumor"),
               ("Adenomatous", 12.5, False, "dark"),
               ("hyperplasia + inflamm.", 12.5, False, "dark"),
               ("PAX8(–) block", 12, False, "grey")]},
    {"tag": "Plan", "title": "Surgery", "type": "diagnosis",
     "lines": [("LAR planned", 13, True, "navy"),
               ("Hema consult for", 12.5, False, "dark"),
               ("hemophilia A", 12.5, False, "dark"),
               ("→ Factor VIII cover", 12.5, True, "danger"),
               ("peri-op", 12, False, "grey")]},
], top=2.30, height=3.55)

deck.takeaway(s, [[("Course  ", 15, True, "sub"),
                   ("imaging suggested endometriosis, colonoscopy showed a ", 13.5, False, "white"),
                   ("submucosal", 13.5, True, "mint"),
                   (" pattern, and ", 13.5, False, "white"),
                   ("PAX8 immunostain", 13.5, True, "mint"),
                   (" secured the tissue diagnosis.", 13.5, False, "white")]])

# ==================================================================
# SLIDE 3 — FINDINGS
# ==================================================================
s = deck.header("Key Findings  —  Imaging · Endoscopy · Pathology · Labs",
                "The evidence that separates endometriosis from mucosal IBD", page="3 / 4")
deck.legend(s, ["imaging", ("tumor", "Path (+)"), "lab", ("infection", "Neg")])

deck.card(s, 0.5, 1.35, 6.05, 2.55, "imaging", "Pelvic MRI (2026/01)",
          [[("• ", 13, True, "imaging"), ("2.6 x 1.9 cm ", 13, True, "imaging"),
            ("T2-hyperintense cystic lesion, internal T1-hyper foci", 12.5, False, "dark")],
           [("• ", 13, True, "imaging"), ("Left rectouterine pouch with ", 12.5, False, "dark"),
            ("rectal adhesion", 12.5, True, "dark")],
           [("• ", 13, True, "imaging"), ("Posterior uterine wall thickening → ", 12.5, False, "dark"),
            ("adenomyosis", 12.5, True, "tumor")],
           [("→ ", 13, True, "tumor"), ("endometriosis with fibrosis considered", 13, True, "tumor")]])

deck.card(s, 0.5, 4.05, 6.05, 2.60, "imaging", "Colonoscopy (2026/06)",
          [[("• ", 13, True, "imaging"), ("Two ", 12.5, False, "dark"),
            ("submucosal indurations", 13, True, "imaging"),
            (" with hyperemic mucosa", 12.5, False, "dark")],
           [("• ", 13, True, "imaging"), ("RS junction + upper rectum, lowest at ", 12.5, False, "dark"),
            ("8 cm", 13, True, "dark")],
           [("• ", 13, True, "imaging"), ("Overlying mucosa intact — ", 12.5, False, "dark"),
            ("NOT continuous mucosal disease", 12.5, True, "infection")],
           [("• ", 13, True, "imaging"), ("Incidental polyp (adenomatous hyperplasia)", 12.5, False, "grey")]])

deck.card(s, 6.85, 1.35, 5.98, 3.30, "tumor", "Pathology (biopsy + PAX8)",
          [[("Block B  ", 13.5, True, "tumor"),
            ("endometrial-type glands highlighted by ", 12.5, False, "dark"),
            ("PAX8 → endometriosis", 13, True, "tumor")],
           [("", 4, False, "dark")],
           [("Block A  ", 13.5, True, "grey"),
            ("adenomatous hyperplasia + acute & chronic", 12.5, False, "dark")],
           [("inflammation; ", 12.5, False, "dark"),
            ("PAX8 negative", 12.5, True, "infection")],
           [("", 4, False, "dark")],
           [("→ Tissue confirms ", 13, True, "dark"),
            ("colorectal endometriosis", 13.5, True, "tumor"),
            (", not neoplasia.", 12.5, False, "dark")]])

deck.kv_panel(s, 6.85, 4.80, 5.98, 1.85, "Tumor marker", "lab",
              key_w=2.6, val_w=1.75, flag_w=1.3, rows=[
    ("CA-125", "20.3 U/mL", "normal", "tumor"),
    ("Reference", "< 35 U/mL", "", ""),
])

deck.takeaway(s, [[("Discriminator  ", 15, True, "sub"),
                   ("a ", 13.5, False, "white"),
                   ("submucosal", 13.5, True, "mint"),
                   (" lesion with intact mucosa + ", 13.5, False, "white"),
                   ("PAX8(+) glands", 13.5, True, "mint"),
                   (" points to endometriosis, away from mucosal IBD.", 13.5, False, "white")]])

# ==================================================================
# SLIDE 4 — DISCUSSION (DDx)
# ==================================================================
s = deck.header("Discussion  —  Differential of a Rectal Submucosal Lesion",
                "Endometriosis vs ulcerative colitis vs immune-related colitis", page="4 / 4")
deck.legend(s, [("tumor", "Favored"), ("infection", "Against"), "clinical"])

deck.card(s, 0.5, 1.35, 6.05, 2.55, "tumor", "Colorectal endometriosis  ✓ favored",
          [[("• ", 13, True, "tumor"), ("Reproductive-age woman, ", 12.5, False, "dark"),
            ("cyclical pain", 12.5, True, "clinical"), (" with menses", 12.5, False, "dark")],
           [("• ", 13, True, "tumor"), ("MRI: rectouterine-pouch lesion + rectal adhesion", 12.5, False, "dark")],
           [("• ", 13, True, "tumor"), ("Scope: ", 12.5, False, "dark"),
            ("submucosal", 12.5, True, "imaging"), (" induration, mucosa intact", 12.5, False, "dark")],
           [("• ", 13, True, "tumor"), ("Path: ", 12.5, False, "dark"),
            ("PAX8(+) endometrial glands", 12.5, True, "tumor"), (" — confirmatory", 12.5, False, "dark")]])

deck.card(s, 0.5, 4.05, 6.05, 2.60, "infection", "Ulcerative colitis (UC)  ✗ against",
          [[("• ", 13, True, "infection"), ("UC = ", 12.5, False, "dark"),
            ("continuous mucosal", 12.5, True, "infection"),
            (" inflammation from rectum up", 12.5, False, "dark")],
           [("• ", 13, True, "infection"), ("Here: ", 12.5, False, "dark"),
            ("focal, submucosal", 12.5, True, "imaging"),
            (" indurations; mucosa only hyperemic", 12.5, False, "dark")],
           [("• ", 13, True, "infection"), ("No chronic diarrhea / bloody stool pattern of UC", 12.5, False, "dark")],
           [("→ ", 13, True, "dark"), ("morphology & histology not consistent with IBD", 12.5, True, "dark")]])

deck.card(s, 6.85, 1.35, 5.98, 2.55, "infection", "Immune-related (IRAE) colitis  ✗ against",
          [[("• ", 13, True, "infection"), ("IRAE colitis follows ", 12.5, False, "dark"),
            ("immune-checkpoint inhibitor", 12.5, True, "infection"), (" therapy", 12.5, False, "dark")],
           [("• ", 13, True, "infection"), ("No oncologic / immunotherapy exposure here", 12.5, False, "dark")],
           [("• ", 13, True, "infection"), ("Typically diffuse mucosal colitis, not a ", 12.5, False, "dark"),
            ("discrete submucosal mass", 12.5, True, "imaging")],
           [("→ ", 13, True, "dark"), ("excluded by history & pattern", 12.5, True, "dark")]])

deck.card(s, 6.85, 4.05, 5.98, 2.60, "clinical", "Teaching points",
          [[("1. ", 13, True, "clinical"),
            ("Cyclical pain + submucosal rectal lesion in a woman → think ", 12.5, False, "dark"),
            ("deep infiltrating endometriosis", 12.5, True, "tumor"), (".", 12.5, False, "dark")],
           [("2. ", 13, True, "clinical"),
            ("Submucosal + intact mucosa argues ", 12.5, False, "dark"),
            ("against primary mucosal IBD", 12.5, True, "infection"), (".", 12.5, False, "dark")],
           [("3. ", 13, True, "clinical"),
            ("PAX8 IHC", 12.5, True, "tumor"),
            (" distinguishes endometrial glands from adenoma / inflammation.", 12.5, False, "dark")],
           [("4. ", 13, True, "clinical"),
            ("Comorbid ", 12.5, False, "dark"), ("hemophilia A", 12.5, True, "danger"),
            (" → peri-op Factor VIII planning before LAR.", 12.5, False, "dark")]])

deck.takeaway(s, [[("Final Dx  ", 15, True, "mint"),
                   ("rectosigmoid deep infiltrating endometriosis (PAX8+) — ", 13.5, True, "white"),
                   ("plan low anterior resection with Factor VIII cover.", 13.5, False, "sub")]])

print("saved", deck.save(OUT))
