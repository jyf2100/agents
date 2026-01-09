#!/usr/bin/env python3
"""
Process images for the specific article
"""

import os
import re
import shutil

# File paths
md_file = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/GPT-5-Thinking新训练方法公开：让AI学会忏悔/article.md"
images_dir = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/GPT-5-Thinking新训练方法公开：让AI学会忏悔/images"

# Read markdown file
with open(md_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Find all image references
img_pattern = re.compile(r'!\[(.*?)\]\((.*?)\)')
images = img_pattern.findall(content)

print(f"Found {len(images)} images in markdown")

# Process each image
image_counter = 1
processed_images = {}

# Get all image files in directory
image_files = [f for f in os.listdir(images_dir) if os.path.isfile(os.path.join(images_dir, f)) and f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]

# Sort files to maintain consistent order
image_files.sort()

# Rename images and update content
for img_file in image_files:
    old_path = os.path.join(images_dir, img_file)

    # Get file extension
    ext = os.path.splitext(img_file)[1].lower()
    if not ext:
        ext = '.png'

    # Create new filename
    new_filename = f"article_{image_counter}{ext}"
    new_path = os.path.join(images_dir, new_filename)

    # Rename file
    shutil.move(old_path, new_path)
    print(f"Renamed: {img_file} -> {new_filename}")

    # Store mapping
    old_name = img_file
    new_name = new_filename
    processed_images[old_name] = new_name

    # Update markdown content
    content = content.replace(f"images/{old_name}", f"images/{new_name}")

    image_counter += 1

# Write back updated content
with open(md_file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\nProcessed {len(processed_images)} images")
print("Markdown file updated with new image paths")

# Validate content
print("\n=== Content Validation ===")

# Check for title
has_title = bool(re.search(r'^# .+$', content, re.MULTILINE))
print(f"Has title: {has_title}")

# Count paragraphs
lines = content.split('\n')
paragraph_count = 0
for line in lines:
    stripped = line.strip()
    if stripped and not stripped.startswith('#') and not stripped.startswith('>') and not stripped.startswith('*') and not stripped.startswith('-'):
        paragraph_count += 1
print(f"Number of paragraphs: {paragraph_count}")

# Count images
image_count = len(img_pattern.findall(content))
print(f"Number of images: {image_count}")

print("\n=== Validation Summary ===")
print(f"✅ Has title: {has_title}")
print(f"✅ Has paragraphs: {paragraph_count > 0}")
print(f"✅ Has images: {image_count > 0}")
print(f"✅ Images renamed: {len(processed_images)}")
print(f"✅ Image paths updated: {len(processed_images)}")