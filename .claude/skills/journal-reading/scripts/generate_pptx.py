import collections
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt

def generate_presentation():
    prs = Presentation()

    # Define some helper layouts
    title_slide_layout = prs.slide_layouts[0]
    bullet_slide_layout = prs.slide_layouts[1]
    
    # SLIDE 1: Title
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "The Effect of Topical Tranexamic Acid on Postrhinoplasty Periorbital Ecchymosis and Eyelid Edema"
    subtitle.text = "Omer Vural, MD, Serhat Inan, MD, Adnan F. Buyuklu, MD\n10-Minute Presentation Summary"

    # SLIDE 2: Background - Rhinoplasty
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Background: Rhinoplasty Challenges"
    tf = body_shape.text_frame
    tf.text = "Rhinoplasty is widely performed, but aesthetic recovery is a major patient concern."
    p = tf.add_paragraph()
    p.text = "Periorbital ecchymosis and eyelid edema are common post-osteotomy complications."
    p = tf.add_paragraph()
    p.text = "These complications can:"
    p = tf.add_paragraph()
    p.text = "  - Prolong recovery time."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  - Decrease early patient satisfaction."
    p.level = 1

    # SLIDE 3: Background - Tranexamic Acid
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Background: Tranexamic Acid (TXA)"
    tf = body_shape.text_frame
    tf.text = "What is Tranexamic Acid (TXA)?"
    p = tf.add_paragraph()
    p.text = "  - An antifibrinolytic agent that prevents the breakdown of blood clots."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Used systematically and topically in various surgeries to reduce bleeding."
    p = tf.add_paragraph()
    p.text = "Goal of the Study: To evaluate if topical TXA application specifically reduces periorbital ecchymosis and eyelid edema after open-technique rhinoplasty."

    # SLIDE 4: Methodology - Study Design
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Methodology: Study Design"
    tf = body_shape.text_frame
    tf.text = "Participants: 50 patients undergoing open-technique rhinoplasty."
    p = tf.add_paragraph()
    p.text = "Divided into two groups:"
    p = tf.add_paragraph()
    p.text = "  - TXA Group: Pledgets soaked in topical tranexamic acid."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  - Control Group: Pledgets soaked in isotonic saline."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Level of Evidence: Therapeutic, II."

    # SLIDE 5: Methodology - Intervention
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Methodology: Procedure"
    tf = body_shape.text_frame
    tf.text = "Post-osteotomy, the respective soaked pledgets were placed under the skin flap."
    p = tf.add_paragraph()
    p.text = "Location: Positioned to reach the osteotomy area on both sides."
    p = tf.add_paragraph()
    p.text = "Duration: Left in place for exactly 5 minutes."
    p = tf.add_paragraph()
    p.text = "Evaluation: Digital photographs taken on postoperative Days 1, 3, and 7."

    # SLIDE 6: Results - Eyelid Edema
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Results: Eyelid Edema"
    tf = body_shape.text_frame
    tf.text = "Scored by two different examiners; scores averaged for comparison."
    p = tf.add_paragraph()
    p.text = "Postoperative Day 1:"
    p = tf.add_paragraph()
    p.text = "  - Edema was significantly less in the TXA group compared to controls."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Postoperative Days 3 and 7:"
    p = tf.add_paragraph()
    p.text = "  - No statistically significant difference in edema between the two groups."
    p.level = 1

    # SLIDE 7: Results - Periorbital Ecchymosis
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Results: Periorbital Ecchymosis"
    tf = body_shape.text_frame
    tf.text = "Ecchymosis is a primary factor in post-operative visual recovery."
    p = tf.add_paragraph()
    p.text = "Findings:"
    p = tf.add_paragraph()
    p.text = "  - Patients who had topical TXA applied developed significantly less periorbital ecchymosis."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  - This significant reduction was observed across all measured days (Days 1, 3, and 7)."
    p.level = 1

    # SLIDE 8: Discussion & Implications
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Discussion & Implications"
    tf = body_shape.text_frame
    tf.text = "Topical TXA is an effective, simple, and rapid (5-minute) intervention."
    p = tf.add_paragraph()
    p.text = "Key benefits:"
    p = tf.add_paragraph()
    p.text = "  - Reduces visible bruising throughout the first critical week."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  - Decreases swelling immediately post-operation (Day 1)."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Improves early aesthetic outcomes and potentially patient satisfaction."

    # SLIDE 9: Conclusion
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Conclusion"
    tf = body_shape.text_frame
    tf.text = "Topical tranexamic acid applied immediately after osteotomy in rhinoplasty:"
    p = tf.add_paragraph()
    p.text = "1. Significantly reduces the development of postoperative periorbital ecchymosis."
    p = tf.add_paragraph()
    p.text = "2. Significantly reduces eyelid edema in the early postoperative period (Day 1)."
    p = tf.add_paragraph()
    p.text = "Recommendation: A valuable addition to the surgical field for aesthetic recovery."

    # SLIDE 10: Q&A
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Thank You"
    subtitle.text = "Questions?"

    prs.save('Tranexamic_Acid_Presentation.pptx')

if __name__ == '__main__':
    generate_presentation()
    print("Presentation saved to Tranexamic_Acid_Presentation.pptx")
