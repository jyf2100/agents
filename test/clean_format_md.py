#!/usr/bin/env python3
"""
Clean and properly format markdown files
"""

import re
import os

def clean_markdown_file(md_file_path):
    """Clean markdown file to fix formatting issues"""

    with open(md_file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split into lines
    lines = content.split('\n')

    # Process lines
    processed_lines = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Skip empty lines at the beginning
        if not stripped and not processed_lines:
            i += 1
            continue

        # Handle headings
        if stripped.startswith('#'):
            processed_lines.append(line)
            # Add exactly one empty line after headings
            if i + 1 < n and lines[i + 1].strip() != '':
                processed_lines.append('')
                i += 1
            continue

        # Handle special bullet points and emojis
        if stripped and (stripped.startswith('💡') or stripped.startswith('🔥') or
                       stripped.startswith('❌') or stripped.startswith('✅') or
                       stripped.startswith('🚀') or stripped.startswith('🔍') or
                       stripped.startswith('🤖')):
            processed_lines.append(line)
            # Add exactly one empty line after these special points
            if i + 1 < n and lines[i + 1].strip() != '':
                processed_lines.append('')
                i += 1
            continue

        # Handle bullet lists with - or *
        if stripped.startswith('-') or stripped.startswith('*'):
            processed_lines.append(line)
            i += 1
            continue

        # Handle regular paragraphs
        if stripped:
            # Check if this is a duplicate of the previous non-empty line
            prev_non_empty = None
            for j in range(len(processed_lines) - 1, -1, -1):
                if processed_lines[j].strip():
                    prev_non_empty = processed_lines[j].strip()
                    break

            # Skip obvious duplicates
            if prev_non_empty and stripped == prev_non_empty:
                i += 1
                continue

            # Handle merged list items (like ❌ and ✅ items in the same line)
            if '❌' in stripped or '✅' in stripped:
                # Split into separate items
                items = re.split(r'(❌|✅)', stripped)
                for j in range(1, len(items), 2):
                    if j + 1 < len(items):
                        item = items[j] + items[j + 1].strip()
                        processed_lines.append(item)
                processed_lines.append('')
            else:
                processed_lines.append(line)
                # Add empty line after paragraph (unless next line is a heading or list)
                if i + 1 < n:
                    next_line = lines[i + 1].strip()
                    if next_line and not next_line.startswith('#') and not next_line.startswith('-') and not next_line.startswith('*'):
                        processed_lines.append('')
        elif processed_lines and processed_lines[-1] != '':
            # Keep one empty line
            processed_lines.append('')

        i += 1

    # Clean up excessive empty lines
    result_lines = []
    for i, line in enumerate(processed_lines):
        if line == '':
            # Only add empty line if previous line is not empty and next line is not empty
            prev_empty = (i > 0 and result_lines and result_lines[-1] == '')
            next_non_empty = False
            for j in range(i + 1, len(processed_lines)):
                if processed_lines[j] != '':
                    next_non_empty = True
                    break

            if not prev_empty and next_non_empty:
                result_lines.append(line)
        else:
            result_lines.append(line)

    # Write back
    cleaned_content = '\n'.join(result_lines)
    with open(md_file_path, 'w', encoding='utf-8') as f:
        f.write(cleaned_content)

    print(f"Cleaned: {md_file_path}")

if __name__ == "__main__":
    md_file = "/mnt/disk01/workspaces/worksummary/agents/微信公众号/AI终于能看见浏览器了！Google黑科技让Claude秒变调试大师/article.md"
    clean_markdown_file(md_file)