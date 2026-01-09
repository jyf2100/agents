#!/usr/bin/env python3
"""
Rename images in markdown files to follow the format: {filename}_{image_number}.{format}
"""

import os
import re
import shutil
from pathlib import Path

def process_markdown_images(md_file_path):
    """Process images in a markdown file"""

    md_dir = Path(md_file_path).parent
    md_filename = Path(md_file_path).stem

    # Skip CLAUDE.md
    if md_filename == 'CLAUDE':
        return

    print(f"\nProcessing: {md_filename}")

    # Read markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find all image references
    img_pattern = re.compile(r'!\[(.*?)\]\((.*?)\)')
    images = img_pattern.findall(content)

    if not images:
        print("  No images found")
        return

    # Ensure images directory exists
    images_dir = md_dir / 'images'
    images_dir.mkdir(exist_ok=True)

    # Process each image
    image_counter = 1
    for alt_text, img_path in images:
        # Skip if already in correct format
        if img_path.startswith('images/') and f"{md_filename}_" in img_path:
            print(f"  Image already in correct format: {img_path}")
            image_counter += 1
            continue

        # Get the actual image file path
        if img_path.startswith('images/'):
            img_file = md_dir / img_path
        else:
            img_file = md_dir / 'images' / Path(img_path).name

        # Find the actual image file if not found directly
        if not img_file.exists():
            # List all files in images directory
            for existing_img in images_dir.glob('*'):
                if existing_img.is_file():
                    img_file = existing_img
                    break

        if img_file.exists():
            # Get image extension
            ext = img_file.suffix.lstrip('.')
            if not ext:
                ext = 'jpg'

            # Create new filename
            new_img_name = f"{md_filename}_{image_counter}.{ext}"
            new_img_path = images_dir / new_img_name

            # Copy/rename image
            if img_file != new_img_path:
                shutil.copy2(img_file, new_img_path)
                print(f"  Copied: {img_file.name} -> {new_img_name}")

                # Optionally remove the old file if it has a different name
                if img_file.parent == new_img_path.parent and img_file.name != new_img_name:
                    try:
                        img_file.unlink()
                        print(f"  Removed old file: {img_file.name}")
                    except:
                        pass

            # Update markdown content
            old_img_ref = f"![{alt_text}]({img_path})"
            new_img_ref = f"![{alt_text}](images/{new_img_name})"
            content = content.replace(old_img_ref, new_img_ref)

            image_counter += 1
        else:
            print(f"  Warning: Image not found - {img_path}")

    # Write back the updated content
    with open(md_file_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"  Processed {image_counter - 1} images")

def main():
    """Main function"""
    # Find all markdown files
    wechat_dir = Path('/mnt/disk01/workspaces/worksummary/agents/微信公众号')

    # Process the specific file we just crawled
    md_file = wechat_dir / '20251209_193434_【译】Claude 深度实践 - 我如何使用 Claude Code 的每一项功能/20251209_193434_【译】Claude 深度实践 - 我如何使用 Claude Code 的每一项功能.md'

    if md_file.exists():
        process_markdown_images(str(md_file))

    # Also process other files if needed
    for md_file in wechat_dir.rglob('*.md'):
        if md_file.name not in ['CLAUDE.md', '20251209_193434_【译】Claude 深度实践 - 我如何使用 Claude Code 的每一项功能.md']:
            process_markdown_images(str(md_file))

if __name__ == "__main__":
    main()