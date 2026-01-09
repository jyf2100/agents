#!/usr/bin/env python3
"""
Reformat the WeChat article to match original format
"""

import os
import re
import requests
from bs4 import BeautifulSoup

def reformat_wechat_article(url, md_file_path):
    """Reformat the WeChat article properly"""

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8'
    }

    try:
        # Fetch the article
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        response.encoding = 'utf-8'

        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract title
        title_elem = soup.find('h1', class_='rich_media_title') or soup.find('h2', class_='rich_media_title')
        if title_elem:
            title = title_elem.get_text().strip()
        else:
            title = "Untitled"

        # Extract author
        author_elem = soup.find('a', class_='rich_media_meta_link')
        author = author_elem.get_text().strip() if author_elem else ""

        # Extract publish time
        time_elem = soup.find('em', class_='rich_media_meta_text')
        publish_time = time_elem.get_text().strip() if time_elem else ""

        # Extract article content
        content_elem = soup.find('div', class_='rich_media_content')
        if not content_elem:
            content_elem = soup.find('div', id='js_content')

        # Build markdown content
        markdown_lines = []

        # Header
        markdown_lines.append(f"# {title}\n")
        if author:
            markdown_lines.append(f"**作者**: {author}\n")
        if publish_time:
            markdown_lines.append(f"**发布时间**: {publish_time}\n")
        markdown_lines.append(f"**来源**: {url}\n")
        markdown_lines.append("---\n")

        if content_elem:
            # Process content more carefully
            current_section = []

            # Get all elements
            elements = content_elem.find_all(['p', 'section', 'img', 'strong', 'em', 'blockquote', 'ul', 'ol', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6'])

            prev_text = ""
            for element in elements:
                if element.name == 'img':
                    # Handle images
                    img_url = element.get('data-src') or element.get('src')
                    if img_url:
                        if img_url.startswith('//'):
                            img_url = 'https:' + img_url
                        alt_text = element.get('alt') or ""
                        markdown_lines.append(f"![{alt_text}]({img_url})\n")
                elif element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                    # Handle headings
                    level = int(element.name[1])
                    text = element.get_text().strip()
                    if text and text != prev_text:  # Avoid duplicates
                        markdown_lines.append(f"{'#' * (level + 1)} {text}\n\n")
                        prev_text = text
                elif element.name in ['p', 'section']:
                    # Handle paragraphs
                    text = element.get_text().strip()
                    if text and text != prev_text and len(text) > 10:  # Skip duplicates and short fragments
                        # Check for special formatting
                        if text.startswith('💡') or text.startswith('🔥') or text.startswith('❌') or text.startswith('✅'):
                            # These are likely special highlight points
                            markdown_lines.append(f"{text}\n\n")
                        else:
                            # Regular paragraph
                            markdown_lines.append(f"{text}\n\n")
                        prev_text = text
                elif element.name == 'blockquote':
                    # Handle blockquotes
                    text = element.get_text().strip()
                    if text and text != prev_text:
                        lines = text.split('\n')
                        for line in lines:
                            markdown_lines.append(f"> {line}\n")
                        markdown_lines.append("\n")
                        prev_text = text
                elif element.name in ['ul', 'ol']:
                    # Handle lists
                    list_items = element.find_all('li', recursive=False)
                    for i, li in enumerate(list_items):
                        text = li.get_text().strip()
                        if text:
                            if element.name == 'ul':
                                markdown_lines.append(f"- {text}\n")
                            else:
                                markdown_lines.append(f"{i+1}. {text}\n")
                    markdown_lines.append("\n")
                elif element.name == 'strong':
                    # Inline strong
                    text = element.get_text().strip()
                    if text and len(text) > 5:  # Only process non-trivial text
                        parent = element.parent
                        if parent and parent.name not in ['p', 'section']:
                            markdown_lines.append(f"**{text}**\n\n")

        # Join all lines
        markdown_content = ''.join(markdown_lines)

        # Clean up common issues
        # Remove duplicate paragraphs
        lines = markdown_content.split('\n')
        unique_lines = []
        seen_lines = set()

        for line in lines:
            stripped = line.strip()
            if stripped and stripped not in seen_lines:
                unique_lines.append(line)
                seen_lines.add(stripped)
            elif not stripped:  # Keep empty lines
                unique_lines.append(line)

        markdown_content = '\n'.join(unique_lines)

        # Clean up excessive empty lines
        markdown_content = re.sub(r'\n{3,}', '\n\n', markdown_content)

        # Save to file
        with open(md_file_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

        print(f"Article reformatted and saved to: {md_file_path}")
        return True

    except Exception as e:
        print(f"Error reformatting article: {str(e)}")
        return False

if __name__ == "__main__":
    url = "https://mp.weixin.qq.com/s/6AjauGlIXTJW7gqo372z6A"
    md_file = "/mnt/disk01/workspaces/worksummary/agents/微信公众号/AI终于能看见浏览器了！Google黑科技让Claude秒变调试大师/article.md"

    reformat_wechat_article(url, md_file)