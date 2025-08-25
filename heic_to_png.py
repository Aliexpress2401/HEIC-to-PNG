#!/usr/bin/env python3

import os
import sys
import platform
import argparse
from pathlib import Path
try:
    from PIL import Image
    import pillow_heif
except ImportError as e:
    print(f"Error: Required packages not installed. Run: pip install Pillow pillow-heif")
    print(f"Details: {e}")
    sys.exit(1)

def convert_heic_to_png(input_path, output_path=None, quality=95):
    pillow_heif.register_heif_opener()
    
    input_file = Path(input_path)
    
    if not input_file.exists():
        raise FileNotFoundError(f"File not found: {input_path}")
    
    if not input_file.suffix.lower() in ['.heic', '.heif']:
        raise ValueError(f"File is not a HEIC/HEIF file: {input_path}")
    
    if output_path is None:
        output_path = input_file.with_suffix('.png')
    else:
        output_path = Path(output_path)
    
    try:
        with Image.open(input_file) as image:
            if image.mode in ('RGBA', 'LA', 'P'):
                image = image.convert('RGBA')
            else:
                image = image.convert('RGB')
            
            image.save(output_path, 'PNG', optimize=False)
            
        success_symbol = "✓" if platform.system() != "Windows" else "[OK]"
        print(f"{success_symbol} Converted: {input_file.name} → {output_path.name}")
        return True
        
    except Exception as e:
        error_symbol = "✗" if platform.system() != "Windows" else "[ERROR]"
        print(f"{error_symbol} Error converting {input_file.name}: {str(e)}")
        return False

def batch_convert(input_dir, output_dir=None):
    input_path = Path(input_dir)
    
    if not input_path.is_dir():
        raise ValueError(f"Input path is not a directory: {input_dir}")
    
    if output_dir is None:
        output_path = input_path
    else:
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
    
    heic_files = list(input_path.glob('*.heic')) + list(input_path.glob('*.HEIC')) + \
                 list(input_path.glob('*.heif')) + list(input_path.glob('*.HEIF'))
    
    if not heic_files:
        print(f"No HEIC/HEIF files found in {input_dir}")
        return
    
    print(f"Found {len(heic_files)} HEIC/HEIF files to convert...")
    
    successful = 0
    failed = 0
    
    for heic_file in heic_files:
        png_file = output_path / heic_file.with_suffix('.png').name
        
        if convert_heic_to_png(heic_file, png_file):
            successful += 1
        else:
            failed += 1
    
    print(f"\nConversion complete: {successful} successful, {failed} failed")

def main():
    parser = argparse.ArgumentParser(description="Convert HEIC images to PNG format")
    parser.add_argument('input', help='Input HEIC file or directory')
    parser.add_argument('-o', '--output', help='Output PNG file or directory')
    parser.add_argument('-b', '--batch', action='store_true', 
                       help='Batch convert all HEIC files in directory')
    
    args = parser.parse_args()
    
    try:
        if args.batch or Path(args.input).is_dir():
            batch_convert(args.input, args.output)
        else:
            convert_heic_to_png(args.input, args.output)
            
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()