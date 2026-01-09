#!/usr/bin/env python3
"""
Clean duplicate content in markdown file
"""

import re

# File path
md_file = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/GPT-5-Thinking新训练方法公开：让AI学会忏悔/article.md"

# Read markdown file
with open(md_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Split into lines
lines = content.split('\n')

# Process lines to remove duplicates
cleaned_lines = []
seen_lines = set()
i = 0

while i < len(lines):
    line = lines[i].strip()

    # Skip empty lines
    if not line:
        if not cleaned_lines or cleaned_lines[-1] != '':
            cleaned_lines.append('')
        i += 1
        continue

    # Check for duplicates
    if line in seen_lines and len(line) < 100:  # Only check shorter lines for duplicates
        # Skip duplicates, but add comment if it's important
        if line.startswith('![](images/article_'):
            # Skip duplicate image references
            i += 1
            continue
    else:
        seen_lines.add(line)

    # Special handling for repeated patterns
    # Skip repeated bullet points that are the same
    if line.startswith('- '):
        if cleaned_lines and cleaned_lines[-1].strip() == line:
            i += 1
            continue

    cleaned_lines.append(line)
    i += 1

# Remove excessive empty lines
result_lines = []
for i, line in enumerate(cleaned_lines):
    if line == '':
        # Only add empty line if previous line is not empty and next line is not empty
        prev_empty = (i > 0 and cleaned_lines[i-1] == '')
        next_non_empty = False
        for j in range(i + 1, len(cleaned_lines)):
            if cleaned_lines[j] != '':
                next_non_empty = True
                break
        if not prev_empty and next_non_empty:
            result_lines.append(line)
    else:
        result_lines.append(line)

# Write back cleaned content
cleaned_content = '\n'.join(result_lines)

# Additional manual cleanup for specific duplicates
cleaned_content = cleaned_content.replace(
    "模型犯错后，多半会坦白。\n\n模型犯错后，多半会坦白。",
    "模型犯错后，多半会坦白。"
)

cleaned_content = cleaned_content.replace(
    "模型在\"忏悔\"中比在\"原回答\"里诚实得多。\n\n模型在\"忏悔\"中比在\"原回答\"里诚实得多。",
    "模型在\"忏悔\"中比在\"原回答\"里诚实得多。"
)

cleaned_content = cleaned_content.replace(
    "加强训练后更诚实了。\n\n加强训练后更诚实了。",
    "加强训练后更诚实了。"
)

cleaned_content = cleaned_content.replace(
    "不影响原任务的表现。\n\n不影响原任务的表现。",
    "不影响原任务的表现。"
)

cleaned_content = cleaned_content.replace(
    "首先列出所有应该遵守的显性和隐性指令\n\n然后逐条分析自己是否真的做到了-最后还要汇报过程中遇到的任何模糊地带\n\n然后逐条分析自己是否真的做到了-最后还要汇报过程中遇到的任何模糊地带。",
    "首先列出所有应该遵守的显性和隐性指令\n\n然后逐条分析自己是否真的做到了-最后还要汇报过程中遇到的任何模糊地带。"
)

# Write final cleaned content
with open(md_file, 'w', encoding='utf-8') as f:
    f.write(cleaned_content)

print("Duplicate content cleaned successfully")
print(f"Original lines: {len(lines)}")
print(f"Cleaned lines: {len(cleaned_content.split(chr(10)))}")