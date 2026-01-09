#!/usr/bin/env python3
"""
Convert Markdown to PDF with images preserved
"""

import os
import re
import markdown
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration
import base64
from pathlib import Path

def embed_image_as_base64(image_path):
    """Convert image to base64 for embedding in PDF"""
    try:
        with open(image_path, 'rb') as img_file:
            img_data = img_file.read()
            img_type = Path(image_path).suffix.lower()[1:]  # Remove the dot
            if img_type == 'jpg':
                img_type = 'jpeg'
            base64_str = base64.b64encode(img_data).decode('utf-8')
            return f"data:image/{img_type};base64,{base64_str}"
    except Exception as e:
        print(f"Error embedding image {image_path}: {str(e)}")
        return None

def process_images_in_html(html_content, base_dir, images_dir):
    """Process image tags in HTML and embed them as base64"""
    img_pattern = re.compile(r'<img [^>]*src="([^"]+)"[^>]*>')

    def replace_img(match):
        img_tag = match.group(0)
        src = match.group(1)

        # If it's a relative path to an image
        if src.startswith('images/'):
            img_path = os.path.join(base_dir, src)
            if os.path.exists(img_path):
                base64_src = embed_image_as_base64(img_path)
                if base64_src:
                    # Replace the src attribute with base64 data
                    return img_tag.replace(f'src="{src}"', f'src="{base64_src}"')

        return img_tag

    return img_pattern.sub(replace_img, html_content)

def markdown_to_pdf(md_file_path, output_path=None):
    """Convert markdown file to PDF with images"""

    # Set default output path if not provided
    if output_path is None:
        output_path = md_file_path.replace('.md', '.pdf')

    # Read the markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Configure markdown with extensions
    md = markdown.Markdown(extensions=[
        'markdown.extensions.tables',
        'markdown.extensions.fenced_code',
        'markdown.extensions.codehilite',
        'markdown.extensions.toc',
        'markdown.extensions.attr_list',
        'markdown.extensions.def_list',
        'markdown.extensions.footnotes',
        'markdown.extensions.md_in_html'
    ], extension_configs={
        'codehilite': {
            'css_class': 'highlight',
            'use_pygments': True
        }
    })

    # Convert markdown to HTML
    html_content = md.convert(md_content)

    # Get the directory of the markdown file
    base_dir = os.path.dirname(md_file_path) or '.'
    images_dir = os.path.join(base_dir, 'images')

    # Process and embed images
    html_content = process_images_in_html(html_content, base_dir, images_dir)

    # Create full HTML document
    full_html = f"""
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Article</title>
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Helvetica Neue', Helvetica, Arial, sans-serif;
                line-height: 1.6;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
                color: #333;
            }}
            h1, h2, h3, h4, h5, h6 {{
                color: #2c3e50;
                margin-top: 30px;
                margin-bottom: 15px;
            }}
            h1 {{
                font-size: 28px;
                border-bottom: 2px solid #3498db;
                padding-bottom: 10px;
            }}
            h2 {{
                font-size: 22px;
            }}
            h3 {{
                font-size: 20px;
            }}
            p {{
                margin-bottom: 15px;
                text-align: justify;
            }}
            strong {{
                color: #2c3e50;
                font-weight: 600;
            }}
            em {{
                font-style: italic;
                color: #34495e;
            }}
            blockquote {{
                border-left: 4px solid #3498db;
                margin: 20px 0;
                padding: 10px 20px;
                background-color: #f8f9fa;
                font-style: italic;
            }}
            code {{
                background-color: #f1f2f6;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
                font-size: 0.9em;
            }}
            pre {{
                background-color: #2d3748;
                color: #e2e8f0;
                padding: 20px;
                border-radius: 5px;
                overflow-x: auto;
                margin: 20px 0;
            }}
            pre code {{
                background-color: transparent;
                padding: 0;
                color: inherit;
            }}
            ul, ol {{
                margin-bottom: 15px;
                padding-left: 30px;
            }}
            li {{
                margin-bottom: 5px;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
                margin: 20px 0;
            }}
            th, td {{
                border: 1px solid #ddd;
                padding: 12px;
                text-align: left;
            }}
            th {{
                background-color: #f8f9fa;
                font-weight: 600;
            }}
            img {{
                max-width: 100%;
                height: auto;
                display: block;
                margin: 20px auto;
                border-radius: 5px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }}
            a {{
                color: #3498db;
                text-decoration: none;
            }}
            a:hover {{
                text-decoration: underline;
            }}
            .highlight {{
                background-color: #f8f9fa;
                padding: 15px;
                border-radius: 5px;
                border-left: 4px solid #3498db;
            }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """

    # Configure fonts
    font_config = FontConfiguration()

    # Create CSS for better PDF rendering
    css = CSS(string='''
        @page {
            size: A4;
            margin: 2cm;
            @top-center {
                content: "";
                font-size: 10pt;
                color: #666;
            }
            @bottom-center {
                content: counter(page);
                font-size: 10pt;
                color: #666;
            }
        }
    ''', font_config=font_config)

    try:
        # Generate PDF
        HTML(string=full_html, base_url=base_dir).write_pdf(
            output_path,
            stylesheets=[css],
            font_config=font_config
        )

        print(f"PDF successfully generated: {output_path}")
        return True

    except Exception as e:
        print(f"Error generating PDF: {str(e)}")
        return False

if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python md_to_pdf.py <markdown_file> [output_pdf]")
        sys.exit(1)

    md_file = sys.argv[1]
    output_pdf = sys.argv[2] if len(sys.argv) > 2 else None

    if not os.path.exists(md_file):
        print(f"Error: File {md_file} not found")
        sys.exit(1)

    success = markdown_to_pdf(md_file, output_pdf)

    if not success:
        sys.exit(1)