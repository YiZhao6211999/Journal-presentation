import sys
import os
from pptx import Presentation

def extract_images(filepath, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    prs = Presentation(filepath)
    count = 0
    for i, slide in enumerate(prs.slides):
        for shape in slide.shapes:
            if shape.shape_type == 13: # PICTURE
                image = shape.image
                ext = image.ext
                output_path = os.path.join(out_dir, f"slide_{i+1}.{ext}")
                with open(output_path, "wb") as f:
                    f.write(image.blob)
                print(f"Extracted {output_path}")
                count += 1
    
    if count == 0:
        print(f"Warning: No images found in {filepath}. This tool is specifically for image-based PPTXs like NotebookLM exports.")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python extract_images.py <input.pptx> <output_dir>")
        sys.exit(1)
    extract_images(sys.argv[1], sys.argv[2])
