#!/usr/bin/env python3
"""
Convert markdown to Word document (simplified version)
"""

import re
from docx import Document
from docx.shared import Pt, RGBColor

def convert_md_to_docx(md_file, docx_file):
    """Convert markdown file to Word document"""

    # Create a new Word document
    doc = Document()

    # Set default font to support Chinese
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Microsoft YaHei'
    font.size = Pt(11)

    # Read the markdown file
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split content into lines
    lines = content.split('\n')

    for line in lines:
        # Skip empty lines
        if not line.strip():
            doc.add_paragraph()
            continue

        # Headers
        if line.startswith('# '):
            p = doc.add_paragraph(line[2:].strip())
            p.style = 'Heading 1'
            if p.runs:
                p.runs[0].font.size = Pt(20)

        elif line.startswith('## '):
            p = doc.add_paragraph(line[3:].strip())
            p.style = 'Heading 2'

        elif line.startswith('### '):
            p = doc.add_paragraph(line[4:].strip())
            p.style = 'Heading 3'

        # Code blocks
        elif line.strip().startswith('```'):
            # Just add as a paragraph with different formatting
            p = doc.add_paragraph(line.strip())
            if p.runs:
                p.runs[0].font.name = 'Consolas'
                p.runs[0].font.size = Pt(10)

        # Lists
        elif re.match(r'^[\s]*[-*+]\s', line):
            p = doc.add_paragraph(line.strip(), style='List Bullet')

        elif re.match(r'^[\s]*\d+\.\s', line):
            p = doc.add_paragraph(line.strip(), style='List Number')

        # Tables (simplified)
        elif '|' in line and line.count('|') >= 2:
            p = doc.add_paragraph(line.strip())

        # Regular paragraph
        else:
            # Process inline formatting
            p = doc.add_paragraph()

            # Handle bold text
            parts = re.split(r'(\*\*.*?\*\*)', line)
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    run = p.add_run(part[2:-2])
                    run.bold = True
                elif part.startswith('`') and part.endswith('`'):
                    run = p.add_run(part[1:-1])
                    run.font.name = 'Consolas'
                    run.font.size = Pt(10)
                else:
                    run = p.add_run(part)

    # Save the document
    doc.save(docx_file)
    print(f"Successfully converted to: {docx_file}")
    return docx_file

if __name__ == "__main__":
    # File paths
    md_file = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/Claude Code开始失忆了？两大记忆神器帮你选/Claude-mem 安装与使用手册.md"
    docx_file = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/Claude Code开始失忆了？两大记忆神器帮你选/Claude-mem 安装与使用手册.docx"

    # Convert the file
    try:
        convert_md_to_docx(md_file, docx_file)
    except Exception as e:
        print(f"Error: {e}")