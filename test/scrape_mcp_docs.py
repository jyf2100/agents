#!/usr/bin/env python3
"""
Claude MCP 文档爬取器
爬取 https://code.claude.com/docs/en/mcp 并转换为中文 Markdown
"""

import requests
from bs4 import BeautifulSoup
import os
import time
import re
from pathlib import Path
from urllib.parse import urljoin, urlparse
import json

def scrape_mcp_docs():
    """爬取 MCP 文档"""

    # 配置
    base_url = "https://code.claude.com"
    start_url = "https://code.claude.com/docs/en/mcp"
    output_dir = Path("09-mcp")
    proxy_url = "http://172.32.147.190:7890"

    # 创建会话
    session = requests.Session()
    session.proxies = {
        'http': proxy_url,
        'https': proxy_url
    }

    # 设置请求头
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9,zh-CN;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Cache-Control': 'max-age=0'
    })

    print("开始爬取 MCP 文档...")

    # 1. 获取主页面
    print(f"\n1. 获取主页面: {start_url}")
    try:
        response = session.get(start_url, timeout=30)
        response.raise_for_status()
        print(f"✅ 主页面获取成功，大小: {len(response.text)} 字符")
    except Exception as e:
        print(f"❌ 获取主页面失败: {e}")
        return

    # 2. 解析主页面
    soup = BeautifulSoup(response.text, 'html.parser')

    # 查找文档内容
    main_content = soup.find('main') or soup.find('div', class_='content') or soup.find('div', id='content')

    if not main_content:
        # 尝试其他可能的内容容器
        content_selectors = [
            'article',
            '.documentation',
            '.docs-content',
            '.page-content',
            '#main-content',
            '.prose',
            '[class*="markdown"]'
        ]

        for selector in content_selectors:
            main_content = soup.select_one(selector)
            if main_content:
                break

    if main_content:
        print(f"✅ 找到主内容区域")

        # 3. 查找侧边栏导航链接
        nav_links = []

        # 常见的导航选择器
        nav_selectors = [
            'nav a',
            '.sidebar a',
            '.navigation a',
            '.docs-sidebar a',
            '.toc a',
            '.table-of-contents a',
            '[class*="nav"] a',
            '[class*="sidebar"] a'
        ]

        for selector in nav_selectors:
            links = soup.select(selector)
            for link in links:
                href = link.get('href', '')
                if href and href.startswith('/'):
                    full_url = urljoin(base_url, href)
                    title = link.get_text().strip()
                    if title and 'mcp' in href.lower():
                        nav_links.append({
                            'url': full_url,
                            'title': title,
                            'filename': re.sub(r'[^\w\s-]', '', title).strip()
                        })

        print(f"✅ 找到 {len(nav_links)} 个相关链接")

        # 4. 转换主页面为 Markdown
        print("\n2. 转换主页面为 Markdown...")
        main_md = html_to_markdown(main_content)

        # 5. 翻译为中文
        print("3. 翻译为中文...")
        # 这里先保存英文版本，稍后可以用翻译工具处理
        main_md_cn = translate_content(main_md) if len(main_md) < 5000 else main_md  # 限制长度

        # 6. 保存主文档
        main_file = output_dir / "MCP_文档_主页.md"
        with open(main_file, 'w', encoding='utf-8') as f:
            f.write("# MCP (Model Context Protocol) 文档\n\n")
            f.write(main_md_cn)

        print(f"✅ 主文档已保存: {main_file}")

        # 7. 处理子页面
        if nav_links:
            print(f"\n4. 处理 {min(len(nav_links), 10)} 个子页面...")

            for i, link in enumerate(nav_links[:10]):  # 限制处理数量
                print(f"\n处理页面 {i+1}: {link['title']}")

                try:
                    # 获取子页面
                    sub_response = session.get(link['url'], timeout=20)
                    sub_response.raise_for_status()

                    sub_soup = BeautifulSoup(sub_response.text, 'html.parser')
                    sub_content = sub_soup.find('main') or sub_soup.find('div', class_='content') or sub_soup.find('div', id='content')

                    if sub_content:
                        # 转换为 Markdown
                        sub_md = html_to_markdown(sub_content)

                        # 创建文件名
                        filename = re.sub(r'[^\w\s-]', '', link['title']).strip()
                        filename = re.sub(r'\s+', '-', filename) or f"page_{i+1}"
                        sub_file = output_dir / f"{filename}.md"

                        # 保存文件
                        with open(sub_file, 'w', encoding='utf-8') as f:
                            f.write(f"# {link['title']}\n\n")
                            f.write(translate_content(sub_md) if len(sub_md) < 3000 else sub_md)

                        print(f"  ✅ 已保存: {sub_file}")
                    else:
                        print(f"  ⚠️  未找到内容区域")

                    time.sleep(1)  # 避免请求过快

                except Exception as e:
                    print(f"  ❌ 处理失败: {e}")

        # 8. 创建索引文件
        print("\n5. 创建文档索引...")
        index_content = "# MCP (Model Context Protocol) 文档索引\n\n"
        index_content += "## 文档列表\n\n"

        index_content += f"1. [主页](MCP_文档_主页.md)\n"

        for i, link in enumerate(nav_links[:10]):
            filename = re.sub(r'[^\w\s-]', '', link['title']).strip()
            filename = re.sub(r'\s+', '-', filename) or f"page_{i+1}"
            index_content += f"{i+2}. [{link['title']}]({filename}.md)\n"

        index_content += "\n---\n\n"
        index_content += "*本文档自动生成于 Claude Code 官方网站*\n"
        index_content += "*网址: https://code.claude.com/docs/en/mcp*\n"

        index_file = output_dir / "README.md"
        with open(index_file, 'w', encoding='utf-8') as f:
            f.write(index_content)

        print(f"✅ 索引文件已创建: {index_file}")

    else:
        print("❌ 未找到主内容区域")

        # 保存原始页面供调试
        debug_file = output_dir / "debug_page.html"
        with open(debug_file, 'w', encoding='utf-8') as f:
            f.write(response.text)
        print(f"原始页面已保存到: {debug_file}")

def html_to_markdown(element):
    """将 HTML 元素转换为 Markdown"""
    if not element:
        return ""

    # 处理不同标签
    if element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
        level = int(element.name[1])
        text = element.get_text().strip()
        return f"\n{'#' * level} {text}\n\n"

    elif element.name == 'p':
        text = element.get_text().strip()
        if text:
            return f"{text}\n\n"

    elif element.name == 'a':
        href = element.get('href', '')
        text = element.get_text().strip()
        return f"[{text}]({href})"

    elif element.name == 'strong' or element.name == 'b':
        text = element.get_text().strip()
        return f"**{text}**"

    elif element.name == 'em' or element.name == 'i':
        text = element.get_text().strip()
        return f"*{text}*"

    elif element.name == 'code':
        text = element.get_text().strip()
        return f"`{text}`"

    elif element.name == 'pre':
        text = element.get_text().strip()
        return f"\n```\n{text}\n```\n\n"

    elif element.name in ['ul', 'ol']:
        items = []
        for li in element.find_all('li', recursive=False):
            item_text = html_to_markdown(li).strip()
            if element.name == 'ul':
                items.append(f"- {item_text}")
            else:
                items.append(f"1. {item_text}")
        return "\n" + "\n".join(items) + "\n\n"

    elif element.name == 'br':
        return "\n"

    elif element.name == 'hr':
        return "\n---\n\n"

    elif element.name == 'blockquote':
        text = element.get_text().strip()
        return f"\n> {text}\n\n"

    elif element.name == 'img':
        alt = element.get('alt', '')
        src = element.get('src', '')
        return f"![{alt}]({src})"

    elif element.name == 'table':
        # 简单处理表格
        rows = []
        for tr in element.find_all('tr'):
            cells = [td.get_text().strip() for td in tr.find_all(['td', 'th'])]
            rows.append(" | ".join(cells))

        if rows:
            header = rows[0]
            separator = " | ".join(["---"] * len(header.split(" | ")))
            table_md = "\n" + header + "\n" + separator + "\n" + "\n".join(rows[1:]) + "\n\n"
            return table_md

    # 递归处理子元素
    result = ""
    from bs4 import NavigableString
    for child in element.children:
        if isinstance(child, NavigableString):
            text = str(child).strip()
            if text:
                result += text
        elif hasattr(child, 'name'):
            result += html_to_markdown(child)
        else:
            result += str(child)

    return result

def translate_content(content, limit=1000):
    """简单的翻译处理（这里只做示例，实际应该使用翻译API）"""
    # 这里先返回原文，并添加翻译说明
    return content + "\n\n*注：此内容需要翻译为中文*\n"

def main():
    """主函数"""
    print("="*60)
    print("Claude MCP 文档爬取器")
    print("="*60)

    # 切换到正确的目录
    os.chdir('/mnt/disk01/workspaces/worksummary/agents')

    # 执行爬取
    scrape_mcp_docs()

    print("\n" + "="*60)
    print("爬取完成！")
    print("文档保存在: ./09-mcp/")
    print("="*60)

if __name__ == "__main__":
    main()