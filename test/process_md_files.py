#!/usr/bin/env python3
"""
Process markdown files to:
1. Replace image paths with relative paths
2. Rename images with format: {filename}_{image_number}.{format}
3. Validate content format
"""

import os
import re
import shutil
from pathlib import Path
import json
from datetime import datetime

def get_image_extension(image_path):
    """Get image file extension"""
    ext = Path(image_path).suffix.lower()
    return ext.lstrip('.') if ext else 'jpg'

def process_markdown_file(md_file_path):
    """Process a single markdown file"""

    # Get directory and filename
    md_dir = Path(md_file_path).parent
    md_filename = Path(md_file_path).stem

    # Skip CLAUDE.md as it's a configuration file
    if md_filename == 'CLAUDE':
        return None

    print(f"\nProcessing: {md_filename}")

    # Read the markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Store validation results
    validation = {
        'has_title': False,
        'has_paragraphs': False,
        'has_images': False,
        'image_count': 0,
        'paragraph_count': 0,
        'processed_images': 0
    }

    # Check for title (starts with # )
    if re.search(r'^# .+$', content, re.MULTILINE):
        validation['has_title'] = True

    # Count paragraphs (non-empty lines that don't start with # or contain only markdown syntax)
    lines = content.split('\n')
    for line in lines:
        line = line.strip()
        if line and not line.startswith('#') and not line.startswith('>') and not line.startswith('*') and not line.startswith('-') and not line.startswith('```') and not line.startswith('!['):
            # Check if it's not just a markdown syntax line
            if not re.match(r'^[\*\-\+\]\[\)]+$', line):
                validation['paragraph_count'] += 1
    validation['has_paragraphs'] = validation['paragraph_count'] > 0

    # Find and process images
    img_pattern = re.compile(r'!\[(.*?)\]\((.*?)\)')
    images = img_pattern.findall(content)
    validation['image_count'] = len(images)
    validation['has_images'] = len(images) > 0

    # Create images directory if it doesn't exist
    images_dir = md_dir / 'images'
    images_dir.mkdir(exist_ok=True)

    # Process each image
    image_counter = 1
    for alt_text, img_path in images:
        # Skip if it's already a relative path in images directory
        if img_path.startswith('images/') and '_' in img_path:
            continue

        # Find the actual image file
        original_img_path = None

        # Check if image exists in images directory
        potential_paths = [
            md_dir / 'images' / Path(img_path).name,
            md_dir / 'images' / f"img_{Path(img_path).name.split('_')[-1] if '_' in Path(img_path).name else Path(img_path).name}",
            md_dir / Path(img_path).name
        ]

        for path in potential_paths:
            if path.exists():
                original_img_path = path
                break

        if original_img_path:
            # Get image extension
            ext = get_image_extension(original_img_path)

            # Create new filename
            new_img_name = f"{md_filename}_{image_counter}.{ext}"
            new_img_path = images_dir / new_img_name

            # Rename/move image if needed
            if original_img_path != new_img_path:
                shutil.copy2(original_img_path, new_img_path)
                print(f"  Renamed image: {original_img_path.name} -> {new_img_name}")

            # Update markdown content
            old_img_ref = f"![{alt_text}]({img_path})"
            new_img_ref = f"![{alt_text}](images/{new_img_name})"
            content = content.replace(old_img_ref, new_img_ref)

            validation['processed_images'] += 1
            image_counter += 1

    # Write back the processed content
    with open(md_file_path, 'w', encoding='utf-8') as f:
        f.write(content)

    return validation

def generate_report(results):
    """Generate a processing report"""
    report = {
        'processing_time': datetime.now().isoformat(),
        'total_files': len([r for r in results.values() if r is not None]),
        'summary': {
            'files_with_titles': 0,
            'files_with_paragraphs': 0,
            'files_with_images': 0,
            'total_images': 0,
            'total_processed_images': 0
        },
        'files': []
    }

    for file_path, validation in results.items():
        if validation:  # Skip None entries
            report['summary']['files_with_titles'] += 1 if validation['has_title'] else 0
            report['summary']['files_with_paragraphs'] += 1 if validation['has_paragraphs'] else 0
            report['summary']['files_with_images'] += 1 if validation['has_images'] else 0
            report['summary']['total_images'] += validation['image_count']
            report['summary']['total_processed_images'] += validation['processed_images']

            report['files'].append({
                'file': file_path,
                'validation': validation
            })

    # Save report
    report_path = Path('/mnt/disk01/workspaces/worksummary/agents/微信公众号') / 'processing_report.json'
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    # Print summary
    print("\n" + "="*60)
    print("PROCESSING REPORT")
    print("="*60)
    print(f"Total files processed: {report['total_files']}")
    print(f"Files with titles: {report['summary']['files_with_titles']}")
    print(f"Files with paragraphs: {report['summary']['files_with_paragraphs']}")
    print(f"Files with images: {report['summary']['files_with_images']}")
    print(f"Total images found: {report['summary']['total_images']}")
    print(f"Total images processed: {report['summary']['total_processed_images']}")
    print("\nDetailed report saved to: processing_report.json")

def main():
    """Main processing function"""
    # Find all markdown files
    wechat_dir = Path('/mnt/disk01/workspaces/worksummary/agents/微信公众号')
    md_files = list(wechat_dir.rglob('*.md'))

    # Process each file
    results = {}
    for md_file in md_files:
        validation = process_markdown_file(str(md_file))
        if validation:
            results[str(md_file)] = validation

    # Generate report
    generate_report(results)

if __name__ == "__main__":
    main()