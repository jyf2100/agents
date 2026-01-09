#!/usr/bin/env python3
"""
Convert markdown file to Word document
"""

import os
import re
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.shared import OxmlElement, qn
import markdown2
from bs4 import BeautifulSoup

def add_custom_styles(doc):
    """Add custom styles to the document"""

    # Title style
    title_style = doc.styles.add_style('CustomTitle', WD_STYLE_TYPE.PARAGRAPH)
    title_font = title_style.font
    title_font.name = 'Microsoft YaHei'
    title_font.size = Pt(20)
    title_font.bold = True
    title_font.color.rgb = RGBColor(31, 73, 125)
    title_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_style.paragraph_format.space_after = Pt(20)

    # Heading 1 style
    h1_style = doc.styles.add_style('CustomHeading1', WD_STYLE_TYPE.PARAGRAPH)
    h1_font = h1_style.font
    h1_font.name = 'Microsoft YaHei'
    h1_font.size = Pt(16)
    h1_font.bold = True
    h1_font.color.rgb = RGBColor(0, 112, 192)
    h1_style.paragraph_format.space_before = Pt(18)
    h1_style.paragraph_format.space_after = Pt(12)

    # Heading 2 style
    h2_style = doc.styles.add_style('CustomHeading2', WD_STYLE_TYPE.PARAGRAPH)
    h2_font = h2_style.font
    h2_font.name = 'Microsoft YaHei'
    h2_font.size = Pt(14)
    h2_font.bold = True
    h2_font.color.rgb = RGBColor(68, 114, 196)
    h2_style.paragraph_format.space_before = Pt(15)
    h2_style.paragraph_format.space_after = Pt(10)

    # Heading 3 style
    h3_style = doc.styles.add_style('CustomHeading3', WD_STYLE_TYPE.PARAGRAPH)
    h3_font = h3_style.font
    h3_font.name = 'Microsoft YaHei'
    h3_font.size = Pt(12)
    h3_font.bold = True
    h3_style.paragraph_format.space_before = Pt(12)
    h3_style.paragraph_format.space_after = Pt(8)

    # Code style
    code_style = doc.styles.add_style('CodeBlock', WD_STYLE_TYPE.PARAGRAPH)
    code_font = code_style.font
    code_font.name = 'Consolas'
    code_font.size = Pt(10)
    code_style.paragraph_format.left_indent = Inches(0.5)
    code_style.paragraph_format.space_before = Pt(6)
    code_style.paragraph_format.space_after = Pt(6)

def process_markdown_to_docx(md_file_path, docx_path):
    """Convert markdown file to Word document"""

    # Read markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Convert markdown to HTML
    html = markdown2.markdown(md_content, extras=['fenced-code-blocks', 'tables', 'header-ids'])

    # Parse HTML
    soup = BeautifulSoup(html, 'html.parser')

    # Create Word document
    doc = Document()

    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Microsoft YaHei'
    font.size = Pt(11)

    # Add custom styles
    add_custom_styles(doc)

    # Process each element
    for element in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'ul', 'ol', 'pre', 'table', 'blockquote']):

        if element.name == 'h1':
            p = doc.add_paragraph(element.get_text(), style='CustomHeading1')
        elif element.name == 'h2':
            p = doc.add_paragraph(element.get_text(), style='CustomHeading2')
        elif element.name == 'h3':
            p = doc.add_paragraph(element.get_text(), style='CustomHeading3')
        elif element.name in ['h4', 'h5', 'h6']:
            p = doc.add_paragraph(element.get_text())
            p.runs[0].bold = True
            p.style = 'Heading 4'
        elif element.name == 'p':
            # Handle inline formatting
            p = doc.add_paragraph()
            for child in element.children:
                if hasattr(child, 'name'):
                    if child.name == 'strong' or child.name == 'b':
                        p.add_run(child.get_text()).bold = True
                    elif child.name == 'em' or child.name == 'i':
                        p.add_run(child.get_text()).italic = True
                    elif child.name == 'code':
                        run = p.add_run(child.get_text())
                        run.font.name = 'Consolas'
                        run.font.size = Pt(10)
                        run.font.color.rgb = RGBColor(220, 50, 47)
                    elif child.name == 'a':
                        hyperlink = p.add_run(child.get_text())
                        hyperlink.underline = True
                        hyperlink.font.color.rgb = RGBColor(0, 112, 192)
                else:
                    p.add_run(str(child))
        elif element.name == 'pre':
            # Handle code blocks
            code_text = element.get_text()
            p = doc.add_paragraph(code_text, style='CodeBlock')
            # Add shaded background
            shading = OxmlElement('w:shd')
            shading.set(qn('w:val'), 'clear')
            shading.set(qn('w:color'), 'auto')
            shading.set(qn('w:fill'), 'F5F5F5')
            p._p.get_or_add_pPr().append(shading)
        elif element.name == 'ul':
            for li in element.find_all('li'):
                p = doc.add_paragraph(li.get_text(), style='List Bullet')
        elif element.name == 'ol':
            for i, li in enumerate(element.find_all('li'), 1):
                p = doc.add_paragraph(li.get_text(), style='List Number')
        elif element.name == 'blockquote':
            p = doc.add_paragraph()
            quote_text = element.get_text().strip()
            p.add_run(f'"{quote_text}"')
            p.style = 'Intense Quote'
        elif element.name == 'table':
            # Handle tables
            rows = element.find_all('tr')
            if rows:
                # Create table
                table = doc.add_table(rows=len(rows), cols=len(rows[0].find_all(['th', 'td'])))
                table.style = 'Table Grid'

                for i, row in enumerate(rows):
                    cells = row.find_all(['th', 'td'])
                    for j, cell in enumerate(cells):
                        if j < len(table.rows[i].cells):
                            table.rows[i].cells[j].text = cell.get_text()
                            # Make header bold
                            if cell.name == 'th':
                                table.rows[i].cells[j].paragraphs[0].runs[0].bold = True

    # Save document
    doc.save(docx_path)
    print(f"Word document saved to: {docx_path}")
    return docx_path

if __name__ == "__main__":
    import sys

    # Check if python-docx is installed
    try:
        import docx
    except ImportError:
        print("Installing python-docx...")
        os.system("pip install python-docx markdown2 beautifulsoup4")
        import docx

    # File paths
    md_file = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/Claude Code开始失忆了？两大记忆神器帮你选/Claude-mem 安装与使用手册.md"
    docx_file = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/Claude Code开始失忆了？两大记忆神器帮你选/Claude-mem 安装与使用手册.docx"

    # Convert markdown to Word
    if os.path.exists(md_file):
        process_markdown_to_docx(md_file, docx_file)
    else:
        print(f"Error: File not found - {md_file}")