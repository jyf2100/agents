#!/usr/bin/env python3
"""
Convert markdown to HTML then to PDF using headless Chrome
"""

import markdown
import subprocess
import os
import tempfile

def markdown_to_html_pdf(md_file_path, output_dir):
    """Convert markdown to HTML, then use Chrome to print to PDF"""

    # Read markdown
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Convert to HTML
    md = markdown.Markdown(extensions=[
        'markdown.extensions.tables',
        'markdown.extensions.fenced_code',
        'markdown.extensions.toc',
    ])

    html_content = md.convert(md_content)

    # Create full HTML with styling
    full_html = f"""
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>技术对比报告</title>
        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji";
                line-height: 1.6;
                color: #333;
                max-width: 210mm;
                margin: 0 auto;
                padding: 20mm;
                background: white;
            }}

            h1 {{
                font-size: 28px;
                color: #2c3e50;
                margin-bottom: 24px;
                padding-bottom: 12px;
                border-bottom: 3px solid #3498db;
                text-align: center;
            }}

            h2 {{
                font-size: 22px;
                color: #2c3e50;
                margin-top: 32px;
                margin-bottom: 16px;
                border-left: 5px solid #3498db;
                padding-left: 12px;
                page-break-after: avoid;
            }}

            h3 {{
                font-size: 18px;
                color: #34495e;
                margin-top: 24px;
                margin-bottom: 12px;
                page-break-after: avoid;
            }}

            table {{
                border-collapse: collapse;
                width: 100%;
                margin: 20px 0;
                font-size: 14px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                page-break-inside: avoid;
            }}

            th, td {{
                border: 1px solid #ddd;
                padding: 10px 12px;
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

            ul, ol {{
                margin: 16px 0;
                padding-left: 24px;
            }}

            li {{
                margin-bottom: 8px;
            }}

            p {{
                margin: 16px 0;
                text-align: justify;
            }}

            strong {{
                color: #2c3e50;
                font-weight: 600;
            }}

            blockquote {{
                border-left: 4px solid #3498db;
                margin: 20px 0;
                padding: 16px 20px;
                background-color: #f8f9fa;
                color: #555;
            }}

            code {{
                background-color: #f1f2f6;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: "SF Mono", Monaco, Inconsolata, "Roboto Mono", Consolas, monospace;
                font-size: 0.9em;
            }}

            hr {{
                border: none;
                height: 1px;
                background: #e1e4e8;
                margin: 32px 0;
            }}

            @media print {{
                body {{
                    margin: 0;
                    padding: 15mm;
                    max-width: 100%;
                }}

                h1 {{
                    font-size: 24px;
                }}

                h2 {{
                    font-size: 20px;
                    margin-top: 24px;
                }}

                h3 {{
                    font-size: 16px;
                    margin-top: 20px;
                }}

                table {{
                    font-size: 12px;
                }}

                p {{
                    font-size: 12px;
                }}

                ul, ol {{
                    font-size: 12px;
                }}

                .no-print {{
                    display: none;
                }}
            }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """

    # Save HTML to temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(full_html)
        html_file = f.name

    # Output PDF path
    pdf_path = os.path.join(output_dir, "01.pdf")

    try:
        # Try different methods to convert to PDF

        # Method 1: Try wkhtmltopdf
        try:
            subprocess.run([
                'wkhtmltopdf',
                '--page-size', 'A4',
                '--margin-top', '15mm',
                '--margin-right', '15mm',
                '--margin-bottom', '15mm',
                '--margin-left', '15mm',
                '--encoding', 'UTF-8',
                '--enable-local-file-access',
                html_file,
                pdf_path
            ], check=True)
            print(f"PDF created using wkhtmltopdf: {pdf_path}")
            return pdf_path
        except:
            pass

        # Method 2: Try Chrome/Chromium headless
        try:
            subprocess.run([
                'google-chrome',
                '--headless',
                '--disable-gpu',
                '--print-to-pdf=' + pdf_path,
                '--print-to-pdf-no-header',
                '--virtual-time-budget=1000',
                'file://' + html_file
            ], check=True)
            print(f"PDF created using Chrome: {pdf_path}")
            return pdf_path
        except:
            pass

        # Method 3: Try chromium-browser
        try:
            subprocess.run([
                'chromium-browser',
                '--headless',
                '--disable-gpu',
                '--print-to-pdf=' + pdf_path,
                '--print-to-pdf-no-header',
                'file://' + html_file
            ], check=True)
            print(f"PDF created using Chromium: {pdf_path}")
            return pdf_path
        except:
            pass

        print("Could not create PDF. Please install wkhtmltopdf or Chrome/Chromium")
        return html_file

    finally:
        # Clean up temporary HTML file
        try:
            os.unlink(html_file)
        except:
            pass

if __name__ == "__main__":
    md_file = "/mnt/disk01/workspaces/worksummary/agents/06-技术对比/01.md"
    output_dir = "/mnt/disk01/workspaces/worksummary/agents/06-技术对比"

    result = markdown_to_html_pdf(md_file, output_dir)

    if result.endswith('.pdf'):
        print(f"\n✅ PDF generated successfully!")
    else:
        print(f"\n❌ PDF generation failed. HTML file saved at: {result}")
        print("\nTo convert to PDF manually:")
        print("1. Open the HTML file in a browser")
        print("2. Print to PDF using Ctrl+P (or Cmd+P on Mac)")