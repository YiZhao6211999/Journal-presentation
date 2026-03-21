import sys
from pptx import Presentation

def inspect(filepath):
    print(f"Inspecting {filepath}")
    prs = Presentation(filepath)
    print(f"Total slides: {len(prs.slides)}")
    
    for i, slide in enumerate(prs.slides):
        print(f"\n--- Slide {i+1} ---")
        for j, shape in enumerate(slide.shapes):
            print(f"  Shape {j}: {shape.shape_type} - {shape.name}")
            if hasattr(shape, "text") and shape.text.strip():
                print(f"    Text: {shape.text.replace(chr(10), ' ')[:100]}")
            if shape.shape_type == 13: # PICTURE
                print(f"    Picture info: {shape.image.ext}, {shape.image.size}")

if __name__ == "__main__":
    inspect(sys.argv[1])
