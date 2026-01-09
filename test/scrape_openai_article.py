#!/usr/bin/env python3
"""
Scrape OpenAI article and save as markdown
"""

import requests
from bs4 import BeautifulSoup
import os
from datetime import datetime
import re

def scrape_openai_article(url, output_dir):
    """Scrape OpenAI article"""

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9',
    }

    try:
        print(f"Fetching article from: {url}")
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        # Parse HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract title
        title_elem = soup.find('h1') or soup.find('title')
        title = title_elem.get_text().strip() if title_elem else "OpenAI Article"

        print(f"Article title: {title}")

        # Create markdown content
        markdown_lines = []
        markdown_lines.append(f"# {title}\n")
        markdown_lines.append(f"**来源**: {url}\n")
        markdown_lines.append(f"**爬取时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        markdown_lines.append("---\n")

        # Find the main content area
        # OpenAI articles typically have the content in specific containers
        content_area = None

        # Try different selectors for content area
        selectors = [
            'main article',
            'article',
            '.prose',
            '[data-testid="prose"]',
            '.sveltekit-prose',
            'div.content',
            'div.post-content'
        ]

        for selector in selectors:
            content_area = soup.select_one(selector)
            if content_area:
                break

        if not content_area:
            # Fallback to body
            content_area = soup.find('body')

        if content_area:
            # Process content elements
            for element in content_area.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'ul', 'ol', 'li', 'blockquote', 'pre', 'code', 'strong', 'em', 'a']):
                if element.name == 'h1':
                    text = element.get_text().strip()
                    if text and text != title:  # Skip if it's the main title
                        markdown_lines.append(f"\n# {text}\n")
                elif element.name == 'h2':
                    text = element.get_text().strip()
                    if text:
                        markdown_lines.append(f"\n## {text}\n")
                elif element.name == 'h3':
                    text = element.get_text().strip()
                    if text:
                        markdown_lines.append(f"\n### {text}\n")
                elif element.name == 'h4':
                    text = element.get_text().strip()
                    if text:
                        markdown_lines.append(f"\n#### {text}\n")
                elif element.name in ['h5', 'h6']:
                    text = element.get_text().strip()
                    if text:
                        markdown_lines.append(f"\n##### {text}\n")
                elif element.name == 'p':
                    # Process inline elements
                    text = ""
                    for child in element.children:
                        if hasattr(child, 'name'):
                            if child.name == 'strong':
                                text += f"**{child.get_text()}**"
                            elif child.name == 'em':
                                text += f"*{child.get_text()}*"
                            elif child.name == 'code':
                                text += f"`{child.get_text()}`"
                            elif child.name == 'a':
                                href = child.get('href', '')
                                text = child.get_text()
                                if href:
                                    text = f"[{text}]({href})"
                            else:
                                text += str(child)
                        else:
                            text += str(child)

                    if not text:
                        text = element.get_text()

                    if text.strip():
                        markdown_lines.append(f"\n{text}\n")
                elif element.name == 'blockquote':
                    text = element.get_text().strip()
                    if text:
                        markdown_lines.append(f"\n> {text}\n")
                elif element.name == 'pre':
                    code_text = element.get_text()
                    if code_text:
                        markdown_lines.append(f"\n```\n{code_text}\n```\n")
                elif element.name == 'ul':
                    items = element.find_all('li')
                    if items:
                        markdown_lines.append("\n")
                        for li in items:
                            text = li.get_text().strip()
                            if text:
                                markdown_lines.append(f"- {text}")
                        markdown_lines.append("\n")
                elif element.name == 'ol':
                    items = element.find_all('li')
                    if items:
                        markdown_lines.append("\n")
                        for i, li in enumerate(items, 1):
                            text = li.get_text().strip()
                            if text:
                                markdown_lines.append(f"{i}. {text}")
                        markdown_lines.append("\n")

        # Clean up multiple empty lines
        final_lines = []
        prev_empty = False
        for line in markdown_lines:
            if line.strip() == '':
                if not prev_empty:
                    final_lines.append(line)
                prev_empty = True
            else:
                final_lines.append(line)
                prev_empty = False

        # Join all content
        markdown_content = ''.join(final_lines)

        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)

        # Generate filename from title
        safe_title = re.sub(r'[^\w\s-]', '', title)
        safe_title = re.sub(r'\s+', '-', safe_title)
        filename = f"{safe_title[:100]}.md"
        filepath = os.path.join(output_dir, filename)

        # Save to file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

        print(f"\nArticle saved to: {filepath}")
        print(f"Content length: {len(markdown_content)} characters")

        return filepath

    except Exception as e:
        print(f"Error scraping article: {str(e)}")
        return None

if __name__ == "__main__":
    # URL and output directory
    url = "https://openai.com/index/how-confessions-can-keep-language-models-honest/"
    output_dir = "/mnt/disk01/workspaces/worksummary/agents/articles"

    # Scrape the article
    result = scrape_openai_article(url, output_dir)

    if result:
        print(f"\n✅ Success! Article saved")
    else:
        print(f"\n❌ Failed to scrape article")