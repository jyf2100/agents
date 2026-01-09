#!/usr/bin/env python3
"""
Generate PDF from markdown file
"""

import markdown
from weasyprint import HTML, CSS
import os

def markdown_to_pdf_with_style(md_file_path, pdf_path):
    """Convert markdown to PDF with custom styling"""

    # Read the markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Configure markdown
    md = markdown.Markdown(extensions=[
        'markdown.extensions.tables',
        'markdown.extensions.fenced_code',
        'markdown.extensions.toc',
        'markdown.extensions.attr_list',
    ])

    # Convert to HTML
    html_content = md.convert(md_content)

    # Create full HTML document with Chinese font support
    full_html = f"""
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <title>技术对比报告</title>
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&display=swap');

            body {{
                font-family: 'Noto Sans SC', 'Microsoft YaHei', 'PingFang SC', 'Helvetica Neue', Arial, sans-serif;
                line-height: 1.6;
                max-width: 900px;
                margin: 0 auto;
                padding: 40px;
                color: #333;
                font-size: 14px;
            }}

            h1 {{
                font-size: 28px;
                color: #2c3e50;
                margin-bottom: 30px;
                padding-bottom: 15px;
                border-bottom: 3px solid #3498db;
                font-weight: 700;
            }}

            h2 {{
                font-size: 22px;
                color: #2c3e50;
                margin-top: 35px;
                margin-bottom: 20px;
                font-weight: 600;
                border-left: 5px solid #3498db;
                padding-left: 15px;
            }}

            h3 {{
                font-size: 18px;
                color: #34495e;
                margin-top: 25px;
                margin-bottom: 15px;
                font-weight: 500;
            }}

            table {{
                border-collapse: collapse;
                width: 100%;
                margin: 20px 0;
                font-size: 13px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            }}

            th, td {{
                border: 1px solid #ddd;
                padding: 12px 15px;
                text-align: left;
                vertical-align: top;
            }}

            th {{
                background-color: #f8f9fa;
                font-weight: 600;
                color: #2c3e50;
                border-bottom: 2px solid #3498db;
            }}

            tr:nth-child(even) {{
                background-color: #f8f9fa;
            }}

            blockquote {{
                border-left: 4px solid #3498db;
                margin: 20px 0;
                padding: 15px 20px;
                background-color: #f8f9fa;
                font-style: italic;
                color: #555;
            }}

            ul, ol {{
                margin-bottom: 15px;
                padding-left: 25px;
            }}

            li {{
                margin-bottom: 8px;
            }}

            strong {{
                color: #2c3e50;
                font-weight: 600;
            }}

            em {{
                font-style: italic;
                color: #555;
            }}

            code {{
                background-color: #f1f2f6;
                padding: 3px 6px;
                border-radius: 3px;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 0.9em;
            }}

            hr {{
                border: none;
                height: 2px;
                background-color: #ecf0f1;
                margin: 30px 0;
            }}

            .emoji {{
                font-size: 1.2em;
                vertical-align: middle;
            }}

            @page {{
                size: A4;
                margin: 2cm;
                @bottom-center {{
                    content: counter(page);
                    font-size: 10pt;
                    color: #666;
                }}
            }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """

    try:
        # Generate PDF
        HTML(string=full_html, base_url=os.path.dirname(md_file_path)).write_pdf(pdf_path)
        print(f"PDF generated successfully: {pdf_path}")
        return True
    except Exception as e:
        print(f"Error generating PDF: {str(e)}")
        return False

if __name__ == "__main__":
    md_file = "/mnt/disk01/workspaces/worksummary/agents/06-技术对比/01.md"
    pdf_file = "/mnt/disk01/workspaces/worksummary/agents/06-技术对比/01.pdf"

    markdown_to_pdf_with_style(md_file, pdf_file)