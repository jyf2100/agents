#!/usr/bin/env python3
"""
Scrape OpenAI article with improved proxy handling
"""

import requests
import os
from datetime import datetime
from bs4 import BeautifulSoup

def scrape_with_different_proxy():
    """Try different proxy configurations"""

    url = "https://openai.com/index/how-confessions-can-keep-language-models-honest/"

    # Multiple proxy configurations to try
    proxy_configs = [
        {
            'http': 'http://172.32.147.190:7890',
            'https': 'http://172.32.147.190:7890',
        },
        {
            'http': 'http://172.32.147.190:7890',
            'https': 'http://172.32.147.190:7890',
        }
    ]

    # Different user agents to try
    user_agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    ]

    # Try requests module with different configurations
    for proxy_config in proxy_configs:
        print(f"\nTrying proxy configuration: {proxy_config}")

        for user_agent in user_agents:
            headers = {
                'User-Agent': user_agent,
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
            }

            try:
                response = requests.get(
                    url,
                    headers=headers,
                    proxies=proxy_config,
                    timeout=15,
                    verify=False
                )

                print(f"Status: {response.status_code}")

                if response.status_code == 200:
                    print("✅ Success! Got the article.")

                    # Parse and save the content
                    save_article_content(response.text, url)
                    return True

            except Exception as e:
                print(f"Error with this configuration: {str(e)[:100]}")

    return False

def save_article_content(html_content, url):
    """Parse and save the article content"""

    soup = BeautifulSoup(html_content, 'html.parser')

    # Try to find the article title
    title_selectors = [
        'h1',
        'title',
        'meta[property="og:title"]',
        '.article h1',
        'h1.title'
    ]

    title = "OpenAI Article - Confessions Training"
    for selector in title_selectors:
        elem = soup.select_one(selector)
        if elem:
            if selector.startswith('meta'):
                title = elem.get('content', '')
            else:
                title = elem.get_text().strip()
            break

    title = title.replace('\n', ' ').strip()

    # Try to find the main content
    content_selectors = [
        'article',
        'main',
        '.post-content',
        '.article-content',
        '[role="main"]',
        'div.content'
    ]

    content_text = ""

    for selector in content_selectors:
        elem = soup.select_one(selector)
        if elem:
            content_text = elem.get_text('\n')
            break

    # If no structured content found, try to extract from body
    if not content_text:
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        content_text = soup.get_text('\n')

    # Clean up the content
    lines = content_text.split('\n')
    cleaned_lines = []
    for line in lines:
        cleaned = line.strip()
        if cleaned and len(cleaned) > 3:
            # Skip very short lines that are likely formatting artifacts
            cleaned_lines.append(cleaned)

    # Create markdown content
    markdown_content = f"""# {title}

**来源**: {url}
**爬取时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

{chr(10).join(cleaned_lines[:200])}...

---

*注意：由于网络限制，此文档通过代理获取。内容可能不完整，建议访问原始链接查看完整内容。*
"""

    # Save to file
    output_dir = "/mnt/disk01/workspaces/worksummary/agents/articles"
    os.makedirs(output_dir, exist_ok=True)

    safe_title = ''.join(c if c.isalnum() or c in ' -_' else '_' for c in title)
    filename = f"OpenAI-{safe_title[:80]}.md"
    filepath = os.path.join(output_dir, filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(markdown_content)

    print(f"Content saved to: {filepath}")
    print(f"Content length: {len(markdown_content)} characters")

if __name__ == "__main__":
    print("Attempting to scrape OpenAI article with proxy...")

    success = scrape_with_different_proxy()

    if success:
        print("\n✅ Article successfully scraped!")
    else:
        print("\n❌ All proxy attempts failed.")