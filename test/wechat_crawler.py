#!/usr/bin/env python3
"""
WeChat Article Crawler
Crawls WeChat articles and converts them to markdown with images
"""

import os
import re
import requests
from bs4 import BeautifulSoup
import time
from urllib.parse import urljoin, urlparse
import pathlib
from datetime import datetime

def sanitize_filename(title):
    """Create a safe filename from the title"""
    # Remove or replace invalid characters
    title = re.sub(r'[<>:"/\\|?*]', '', title)
    title = title.replace('\n', ' ').strip()
    # Limit length
    if len(title) > 100:
        title = title[:100]
    return title

def download_image(img_url, save_dir, filename_prefix="img"):
    """Download an image and return the local path"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://mp.weixin.qq.com/'
        }

        response = requests.get(img_url, headers=headers, stream=True, timeout=10)
        response.raise_for_status()

        # Get file extension
        content_type = response.headers.get('content-type', '')
        if 'image/jpeg' in content_type or img_url.endswith('.jpg') or img_url.endswith('.jpeg'):
            ext = '.jpg'
        elif 'image/png' in content_type or img_url.endswith('.png'):
            ext = '.png'
        elif 'image/gif' in content_type or img_url.endswith('.gif'):
            ext = '.gif'
        else:
            ext = '.jpg'  # Default to jpg

        # Generate unique filename
        timestamp = int(time.time())
        filename = f"{filename_prefix}_{timestamp}{ext}"
        filepath = os.path.join(save_dir, filename)

        # Save the image
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        return filename
    except Exception as e:
        print(f"Failed to download image {img_url}: {str(e)}")
        return None

def crawl_wechat_article(url, save_dir):
    """Crawl a WeChat article and save as markdown"""

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'https://mp.weixin.qq.com/'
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
            # Fallback to page title
            title_elem = soup.find('title')
            title = title_elem.get_text().strip() if title_elem else "Untitled"

        # Extract author
        author_elem = soup.find('a', class_='rich_media_meta_link')
        author = author_elem.get_text().strip() if author_elem else ""

        # Extract publish time
        time_elem = soup.find('em', class_='rich_media_meta_text')
        publish_time = time_elem.get_text().strip() if time_elem else ""

        # Create image directory
        img_dir = os.path.join(save_dir, 'images')
        os.makedirs(img_dir, exist_ok=True)

        # Extract article content
        content_elem = soup.find('div', class_='rich_media_content')
        if not content_elem:
            content_elem = soup.find('div', id='js_content')

        markdown_content = []

        # Add header
        markdown_content.append(f"# {title}\n")
        if author:
            markdown_content.append(f"**作者**: {author}\n")
        if publish_time:
            markdown_content.append(f"**发布时间**: {publish_time}\n")
        markdown_content.append(f"**来源**: {url}\n")
        markdown_content.append("---\n")

        if content_elem:
            # Process each element in the content
            for element in content_elem.find_all(['p', 'section', 'img', 'strong', 'em', 'blockquote', 'ul', 'ol', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']):

                if element.name == 'img':
                    # Handle images
                    img_url = element.get('data-src') or element.get('src')
                    if img_url:
                        # Convert relative URLs to absolute
                        if img_url.startswith('//'):
                            img_url = 'https:' + img_url
                        elif img_url.startswith('/'):
                            img_url = urljoin('https://mp.weixin.qq.com', img_url)

                        # Download image
                        img_filename = download_image(img_url, img_dir)
                        if img_filename:
                            # Get alt text
                            alt_text = element.get('alt') or element.get('title') or ""
                            markdown_content.append(f"![{alt_text}](images/{img_filename})\n")

                elif element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                    # Handle headings
                    level = int(element.name[1])
                    text = element.get_text().strip()
                    if text:
                        markdown_content.append(f"{'#' * (level + 1)} {text}\n")

                elif element.name == 'blockquote':
                    # Handle blockquotes
                    text = element.get_text().strip()
                    if text:
                        for line in text.split('\n'):
                            markdown_content.append(f"> {line}\n")
                        markdown_content.append("\n")

                elif element.name in ['ul', 'ol']:
                    # Handle lists
                    list_items = element.find_all('li', recursive=False)
                    for i, li in enumerate(list_items):
                        text = li.get_text().strip()
                        if text:
                            if element.name == 'ul':
                                markdown_content.append(f"- {text}\n")
                            else:
                                markdown_content.append(f"{i+1}. {text}\n")
                    markdown_content.append("\n")

                elif element.name in ['p', 'section']:
                    # Handle paragraphs and sections
                    # Check if it contains only images
                    if element.find('img'):
                        continue  # Already handled above

                    # Process text with formatting
                    text_parts = []
                    for child in element.children:
                        if hasattr(child, 'name'):
                            if child.name == 'strong' or child.name == 'b':
                                text_parts.append(f"**{child.get_text()}**")
                            elif child.name == 'em' or child.name == 'i':
                                text_parts.append(f"*{child.get_text()}*")
                            elif child.name == 'a':
                                href = child.get('href', '#')
                                text = child.get_text()
                                text_parts.append(f"[{text}]({href})")
                            elif child.name == 'code':
                                text_parts.append(f"`{child.get_text()}`")
                            else:
                                text_parts.append(child.get_text())
                        else:
                            text_parts.append(str(child))

                    text = ''.join(text_parts).strip()
                    if text:
                        markdown_content.append(f"{text}\n\n")

        # Join all content
        markdown = ''.join(markdown_content)

        # Save to file
        safe_title = sanitize_filename(title)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{safe_title}.md"
        filepath = os.path.join(save_dir, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(markdown)

        print(f"Article saved to: {filepath}")
        print(f"Title: {title}")
        print(f"Images saved to: {img_dir}")

        return filepath

    except Exception as e:
        print(f"Error crawling article: {str(e)}")
        return None

if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("Usage: python wechat_crawler.py <url> <save_directory>")
        sys.exit(1)

    url = sys.argv[1]
    save_dir = sys.argv[2]

    # Create save directory if it doesn't exist
    os.makedirs(save_dir, exist_ok=True)

    # Crawl the article
    result = crawl_wechat_article(url, save_dir)

    if result:
        print(f"\nSuccess! Article saved to: {result}")
    else:
        print("\nFailed to crawl article")
        sys.exit(1)
