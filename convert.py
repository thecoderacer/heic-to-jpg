#!/usr/bin/env python3
"""
HEIC to JPG Converter
Converts HEIC/HEIF images to JPG format
"""

import os
import sys
from pathlib import Path
from PIL import Image
from pillow_heif import register_heif_opener

# Register HEIF opener
register_heif_opener()


def convert_heic_to_jpg(input_path, output_path=None, quality=95):
    """
    Convert HEIC image to JPG format

    Args:
        input_path: Path to HEIC file
        output_path: Path for output JPG file (optional)
        quality: JPG quality (1-100, default 95)
    """
    try:
        # Open HEIC image
        img = Image.open(input_path)

        # Convert to RGB if necessary (HEIC might be in RGBA)
        if img.mode != 'RGB':
            img = img.convert('RGB')

        # Generate output path if not provided
        if output_path is None:
            input_path_obj = Path(input_path)
            output_path = input_path_obj.with_suffix('.jpg')

        # Save as JPG
        img.save(output_path, 'JPEG', quality=quality)
        print(f"✅ Converted: {input_path} → {output_path}")
        return True

    except Exception as e:
        print(f"❌ Error converting {input_path}: {e}")
        return False


def convert_directory(input_dir, output_dir=None, quality=95):
    """
    Convert all HEIC files in a directory

    Args:
        input_dir: Directory containing HEIC files
        output_dir: Directory for output JPG files (optional)
        quality: JPG quality (1-100, default 95)
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir) if output_dir else input_path

    # Create output directory if needed
    if output_dir and not output_path.exists():
        output_path.mkdir(parents=True, exist_ok=True)

    # Find all HEIC/HEIF files
    heic_files = list(input_path.glob('*.heic')) + list(input_path.glob('*.HEIC')) + \
                 list(input_path.glob('*.heif')) + list(input_path.glob('*.HEIF'))

    if not heic_files:
        print(f"⚠️  No HEIC files found in {input_dir}")
        return

    print(f"📁 Found {len(heic_files)} HEIC file(s) in {input_dir}")

    # Convert each file
    success_count = 0
    for heic_file in heic_files:
        if output_dir:
            jpg_file = output_path / heic_file.with_suffix('.jpg').name
        else:
            jpg_file = heic_file.with_suffix('.jpg')

        if convert_heic_to_jpg(heic_file, jpg_file, quality):
            success_count += 1

    print(f"\n📊 Summary: {success_count}/{len(heic_files)} files converted successfully")


def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Single file: python convert.py <input.heic> [output.jpg] [quality]")
        print("  Directory:   python convert.py <input_dir> [output_dir] [quality]")
        print("\nExamples:")
        print("  python convert.py image.heic")
        print("  python convert.py image.heic output.jpg 90")
        print("  python convert.py ./heic_images ./jpg_images")
        sys.exit(1)

    input_path = sys.argv[1]
    quality = 95

    # Parse arguments
    if len(sys.argv) >= 3:
        try:
            # Check if third arg is a number (quality) or path
            quality = int(sys.argv[-1])
            output_path = sys.argv[2] if len(sys.argv) > 3 else None
        except ValueError:
            output_path = sys.argv[2]

    # Check if input is directory or file
    if os.path.isdir(input_path):
        convert_directory(input_path, output_path, quality)
    else:
        convert_heic_to_jpg(input_path, output_path, quality)


if __name__ == '__main__':
    main()
