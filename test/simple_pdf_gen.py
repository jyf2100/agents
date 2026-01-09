#!/usr/bin/env python3
"""
Simple PDF generation using reportlab
"""

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import re
import textwrap

# Register a font that supports Chinese
# Using a commonly available font
try:
    pdfmetrics.registerFont(TTFont('SimSun', '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc'))
except:
    try:
        pdfmetrics.registerFont(TTFont('SimSun', '/System/Library/Fonts/PingFang.ttc'))
    except:
        pass

def parse_markdown_tables(text):
    """Parse markdown tables"""
    tables = []
    lines = text.split('\n')
    i = 0

    while i < len(lines):
        line = lines[i].strip()
        if line.startswith('|') and i + 1 < len(lines) and lines[i + 1].strip().startswith('|'):
            # Found a table
            table_data = []
            # Header
            header = [cell.strip() for cell in line.split('|')[1:-1]]
            if header:
                table_data.append(header)
                i += 2  # Skip separator line
                # Data rows
                while i < len(lines) and lines[i].strip().startswith('|'):
                    row = [cell.strip() for cell in lines[i].split('|')[1:-1]]
                    if row:
                        table_data.append(row)
                    i += 1
                tables.append(table_data)
        else:
            i += 1

    return tables

def create_pdf_from_markdown(md_file_path, pdf_path):
    """Create PDF from markdown file"""

    # Read markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Create PDF document
    doc = SimpleDocTemplate(pdf_path, pagesize=A4,
                          rightMargin=72, leftMargin=72,
                          topMargin=72, bottomMargin=18)

    # Get styles
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=30,
        alignment=1,  # Center
        textColor=colors.darkblue
    )

    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=12,
        spaceBefore=20,
        textColor=colors.darkgreen
    )

    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10,
        spaceBefore=15,
        textColor=colors.darkred
    )

    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6,
        leading=14
    )

    # Build story (content)
    story = []

    # Parse content
    sections = content.split('\n#')
    for section in sections:
        if not section.strip():
            continue

        # Extract heading and content
        lines = section.split('\n')
        heading = lines[0].strip() if lines else ''
        section_content = '\n'.join(lines[1:]) if len(lines) > 1 else ''

        # Add heading
        if heading:
            if sections.index(section) == 0:
                story.append(Paragraph(heading, title_style))
            else:
                story.append(Paragraph(heading, heading_style))

        # Process content
        if section_content:
            # Parse tables
            tables = parse_markdown_tables(section_content)

            # Add paragraphs and tables
            current_text = []
            table_index = 0

            for line in section_content.split('\n'):
                if line.strip().startswith('|'):
                    # Skip table lines (already parsed)
                    continue
                elif line.strip() == '':
                    if current_text:
                        para = ' '.join(current_text).strip()
                        if para:
                            story.append(Paragraph(para, body_style))
                            story.append(Spacer(1, 6))
                        current_text = []
                else:
                    # Handle subheadings
                    if line.strip().startswith('##'):
                        if current_text:
                            para = ' '.join(current_text).strip()
                            if para:
                                story.append(Paragraph(para, body_style))
                                story.append(Spacer(1, 6))
                            current_text = []
                        subheading = line.strip().replace('##', '').strip()
                        story.append(Paragraph(subheading, subheading_style))
                    elif line.strip().startswith('###'):
                        if current_text:
                            para = ' '.join(current_text).strip()
                            if para:
                                story.append(Paragraph(para, body_style))
                                story.append(Spacer(1, 6))
                            current_text = []
                        subheading = line.strip().replace('###', '').strip()
                        story.append(Paragraph(subheading, subheading_style))
                    else:
                        current_text.append(line.strip())

            # Add remaining text
            if current_text:
                para = ' '.join(current_text).strip()
                if para:
                    story.append(Paragraph(para, body_style))

            # Add tables
            for table_data in tables:
                if table_data:
                    # Create table
                    t = Table(table_data)

                    # Style the table
                    t.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, 0), 10),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                        ('GRID', (0, 0), (-1, -1), 1, colors.black),
                        ('FONTSIZE', (0, 1), (-1, -1), 9),
                    ]))

                    story.append(t)
                    story.append(Spacer(1, 12))

        story.append(Spacer(1, 20))

    # Build PDF
    doc.build(story)
    print(f"PDF created successfully: {pdf_path}")

if __name__ == "__main__":
    md_file = "/mnt/disk01/workspaces/worksummary/agents/06-技术对比/01.md"
    pdf_file = "/mnt/disk01/workspaces/worksummary/agents/06-技术对比/01.pdf"

    create_pdf_from_markdown(md_file, pdf_file)