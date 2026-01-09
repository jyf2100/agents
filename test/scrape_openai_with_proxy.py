#!/usr/bin/env python3
"""
Scrape OpenAI article using proxy
"""

import requests
from bs4 import BeautifulSoup
import os
from datetime import datetime
import re
import urllib.parse

def scrape_openai_article_with_proxy():
    """Scrape OpenAI article using proxy"""

    url = "https://openai.com/index/how-confessions-can-keep-language-models-honest/"

    # Proxy configuration
    proxies = {
        'http': 'http://172.32.147.190:7890',
        'https': 'http://172.32.147.190:7890',
    }

    # Headers to simulate real browser
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Cache-Control': 'no-cache',
        'Pragma': 'no-cache',
        'Sec-Ch-Ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
        'Sec-Ch-Ua-Mobile': '?0',
        'Sec-Ch-Ua-Platform': '"Windows"',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Upgrade-Insecure-Requests': '1',
        'Connection': 'keep-alive'
    }

    try:
        print(f"Fetching article via proxy: {url}")
        print(f"Using proxy: {proxies['https']}")

        response = requests.get(
            url,
            headers=headers,
            proxies=proxies,
            timeout=30,
            verify=False  # In case proxy uses self-signed certificate
        )

        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            print("✅ Successfully fetched the article!")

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

            # Find the main content
            content_area = soup.find('main') or soup.find('article') or soup.find('div', class_='prose') or soup.find('div', id='main-content')

            if not content_area:
                content_area = soup.find('body')

            content_lines = []
            if content_area:
                for element in content_area.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'blockquote', 'pre', 'code', 'strong', 'em', 'ul', 'ol', 'li', 'a']):
                    if element.name.startswith('h'):
                        level = int(element.name[1])
                        text = element.get_text().strip()
                        if text and not (element.name == 'h1' and text == title):
                            prefix = '#' * (level + 1)
                            content_lines.append(f"\n{prefix} {text}\n")
                    elif element.name == 'p':
                        # Handle inline formatting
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
                                    text_content = child.get_text()
                                    if href:
                                        text = f"[{text_content}]({href})"
                                    else:
                                        text = text_content
                                else:
                                    text += str(child)
                            else:
                                text += str(child)

                        if not text:
                            text = element.get_text()

                        if text.strip():
                            content_lines.append(f"\n{text}\n")

                    elif element.name == 'blockquote':
                        text = element.get_text().strip()
                        if text:
                            content_lines.append(f"\n> {text}\n")

                    elif element.name == 'pre':
                        code_text = element.get_text()
                        if code_text:
                            content_lines.append(f"\n```\n{code_text}\n```\n")

                    elif element.name in ['ul', 'ol']:
                        items = element.find_all('li')
                        if items:
                            content_lines.append("\n")
                            for li in items:
                                text = li.get_text().strip()
                                if text:
                                    prefix = "-" if element.name == 'ul' else f"{i}."
                                    content_lines.append(f"{prefix} {text}")
                            content_lines.append("\n")

            # Remove duplicate empty lines
            final_content = []
            prev_empty = False
            for line in content_lines:
                if line.strip() == '':
                    if not prev_empty:
                        final_content.append(line)
                    prev_empty = True
                else:
                    final_content.append(line)
                    prev_empty = False

            markdown_content = ''.join(final_content)

            # Save to file
            output_dir = "/mnt/disk01/workspaces/worksummary/agents/articles"
            os.makedirs(output_dir, exist_ok=True)

            filename = "How-Confessions-Can-Keep-Language-Models-Honest.md"
            filepath = os.path.join(output_dir, filename)

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(markdown_content)

            print(f"\n✅ Article successfully saved to: {filepath}")
            print(f"Content length: {len(markdown_content)} characters")

            return filepath

        else:
            print(f"❌ Failed to fetch article. Status code: {response.status_code}")
            print(f"Response: {response.text[:500]}")
            return None

    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    result = scrape_openai_article_with_proxy()