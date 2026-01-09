#!/usr/bin/env python3
"""
Simple markdown to Word converter
"""

import re
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.shared import OxmlElement, qn

def md_to_docx(md_file, docx_file):
    """Convert markdown to Word document"""

    # Read markdown file
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Create Word document
    doc = Document()

    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Microsoft YaHei'
    font.size = Pt(11)

    # Split into lines and process
    lines = content.split('\n')

    # Track if we're in a code block
    in_code_block = False
    code_block_lines = []

    for line in lines:
        # Handle code blocks
        if line.strip().startswith('```'):
            if in_code_block:
                # End of code block
                if code_block_lines:
                    p = doc.add_paragraph('\n'.join(code_block_lines))
                    p.style = 'Code'
                    run = p.runs[0] if p.runs else p.add_run()
                    run.font.name = 'Consolas'
                    run.font.size = Pt(10)

                    # Add light gray background
                    shading = OxmlElement('w:shd')
                    shading.set(qn('w:val'), 'clear')
                    shading.set(qn('w:fill'), 'F5F5F5')
                    p._p.get_or_add_pPr().append(shading)
                code_block_lines = []
                in_code_block = False
            else:
                in_code_block = True
            continue

        if in_code_block:
            code_block_lines.append(line)
            continue

        # Handle headers
        if line.startswith('# '):
            text = line[2:].strip()
            p = doc.add_paragraph(text)
            p.style = 'Heading 1'
            run = p.runs[0] if p.runs else p.add_run(text)
            run.font.size = Pt(18)
            run.font.bold = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Inches(0.3)

        elif line.startswith('## '):
            text = line[3:].strip()
            p = doc.add_paragraph(text)
            p.style = 'Heading 2'
            run = p.runs[0] if p.runs else p.add_run(text)
            run.font.size = Pt(14)
            run.font.bold = True
            p.paragraph_format.space_before = Inches(0.2)
            p.paragraph_format.space_after = Inches(0.1)

        elif line.startswith('### '):
            text = line[4:].strip()
            p = doc.add_paragraph(text)
            p.style = 'Heading 3'
            run = p.runs[0] if p.runs else p.add_run(text)
            run.font.size = Pt(12)
            run.font.bold = True

        # Handle tables (simplified)
        elif '|' in line and line.strip():
            if '---' not in line:  # Skip separator lines
                cells = [cell.strip() for cell in line.split('|') if cell.strip()]
                if len(cells) >= 2:
                    # Simple table row
                    p = doc.add_paragraph()
                    p.add_run(' | '.join(cells))
                    p.paragraph_format.left_indent = Inches(0.2)

        # Handle lists
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            text = line.strip()[2:]
            p = doc.add_paragraph(text, style='List Bullet')

        elif line.strip().startswith('1. '):
            text = line.strip()[3:]
            p = doc.add_paragraph(text, style='List Number')

        # Handle blockquotes
        elif line.strip().startswith('> '):
            text = line.strip()[2:]
            p = doc.add_paragraph(text)
            p.style = 'Intense Quote'

        # Handle regular paragraphs
        elif line.strip():
            # Handle inline formatting
            p = doc.add_paragraph()

            # Process inline markdown
            parts = re.split(r'(\*\*.*?\*\*|`.*?`)', line)

            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    # Bold text
                    text = part[2:-2]
                    run = p.add_run(text)
                    run.bold = True
                elif part.startswith('`') and part.endswith('`'):
                    # Inline code
                    text = part[1:-1]
                    run = p.add_run(text)
                    run.font.name = 'Consolas'
                    run.font.size = Pt(10)
                    run.font.color.rgb = RGBColor(220, 50, 47)
                else:
                    # Regular text
                    p.add_run(part)
        else:
            # Empty line - add paragraph break
            if lines.index(line) < len(lines) - 1:  # Not the last line
                doc.add_paragraph()

    # Save the document
    doc.save(docx_file)
    print(f"Successfully converted to: {docx_file}")
    return docx_file

if __name__ == "__main__":
    from docx.shared import RGBColor

    # File paths
    md_file = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/Claude Code开始失忆了？两大记忆神器帮你选/Claude-mem 安装与使用手册.md"
    docx_file = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/Claude Code开始失忆了？两大记忆神器帮你选/Claude-mem 安装与使用手册.docx"

    # Convert
    if md_file and docx_file:
        md_to_docx(md_file, docx_file)