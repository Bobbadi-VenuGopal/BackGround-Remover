"""
Small helper script to remove background from an image file using rembg.
Usage:
    python background_remover/process_image.py "/workspaces/BackGround-Remover/shared image.jpg"

If rembg import fails or an error occurs, this script will save a copy of the original image with suffix `_nochange.png` and print the error.
"""
import sys
import os
from pathlib import Path
from PIL import Image

def main():
    if len(sys.argv) < 2:
        print("Usage: python process_image.py <input-image> [output-image]")
        sys.exit(2)

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        sys.exit(1)

    output_path = Path(sys.argv[2]) if len(sys.argv) >= 3 else input_path.with_name(input_path.stem + "_no_bg.png")

    try:
        # Import rembg lazily; this may perform model download and numba JIT on first import.
        from rembg import remove
        print("rembg imported. Removing background (this may take time on first run)...")

        with open(input_path, "rb") as f:
            input_bytes = f.read()

        result_bytes = remove(input_bytes)

        # Save result as PNG
        from io import BytesIO
        buf = BytesIO(result_bytes)
        img = Image.open(buf).convert("RGBA")
        img.save(output_path, format="PNG")

        print(f"Saved output: {output_path}")

    except Exception as exc:
        print("Error while running rembg:", exc)
        # Fallback: save original as a PNG copy so user still gets an output file
        try:
            img = Image.open(input_path).convert("RGBA")
            fallback_path = input_path.with_name(input_path.stem + "_nochange.png")
            img.save(fallback_path, format="PNG")
            print(f"Saved fallback copy (no bg removed): {fallback_path}")
        except Exception as e2:
            print("Also failed to save fallback copy:", e2)
        sys.exit(1)

if __name__ == '__main__':
    main()
