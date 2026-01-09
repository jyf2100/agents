#!/usr/bin/env python3
"""
增强版微信公众号文章爬取器
完整保留原文内容和格式，包括：
- 保留所有文本内容
- 保留所有格式（粗体、斜体、链接、代码块等）
- 保留所有图片并正确引用
- 生成带日期前缀的文件名
"""

import os
import re
import requests
from bs4 import BeautifulSoup
import time
from urllib.parse import urljoin, urlparse
import pathlib
from datetime import datetime
import random
import string

def sanitize_filename(title):
    """创建安全的文件名"""
    # 移除或替换无效字符
    title = re.sub(r'[<>:"/\\|?*]', '', title)
    title = title.replace('\n', ' ').strip()
    # 限制长度
    if len(title) > 50:
        title = title[:50]
    return title

def generate_filename_prefix(date=None):
    """生成文件名前缀 yyyymmdd-****"""
    if date is None:
        date = datetime.now()
    date_str = date.strftime('%Y%m%d')
    # 生成4位随机字符
    random_chars = ''.join(random.choices(string.digits, k=4))
    return f"{date_str}-{random_chars}"

def download_image(img_url, save_dir, filename_prefix="img"):
    """下载图片并返回本地路径"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://mp.weixin.qq.com/'
        }

        response = requests.get(img_url, headers=headers, stream=True, timeout=10)
        response.raise_for_status()

        # 获取文件扩展名
        content_type = response.headers.get('content-type', '')
        if 'image/jpeg' in content_type or img_url.endswith('.jpg') or img_url.endswith('.jpeg'):
            ext = '.jpg'
        elif 'image/png' in content_type or img_url.endswith('.png'):
            ext = '.png'
        elif 'image/gif' in content_type or img_url.endswith('.gif'):
            ext = '.gif'
        else:
            ext = '.jpg'  # 默认jpg

        # 生成唯一文件名
        timestamp = int(time.time())
        filename = f"{filename_prefix}_{timestamp}{ext}"
        filepath = os.path.join(save_dir, filename)

        # 保存图片
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        return filename
    except Exception as e:
        print(f"下载图片失败 {img_url}: {str(e)}")
        return None

def html_to_markdown_enhanced(html_content, img_dir, img_mapping):
    """将HTML内容转换为Markdown，完整保留格式"""

    # BeautifulSoup处理
    soup = BeautifulSoup(html_content, 'html.parser')

    markdown_lines = []

    # 处理所有子元素
    for element in soup.children:
        if not hasattr(element, 'name'):
            # 处理纯文本
            text = str(element).strip()
            if text:
                markdown_lines.append(text)
        elif element.name == 'p':
            # 处理段落
            paragraph_text = process_inline_elements(element)
            if paragraph_text.strip():
                markdown_lines.append(paragraph_text)
                markdown_lines.append("")
        elif element.name == 'section':
            # 处理section标签
            section_text = process_section(element, img_dir, img_mapping)
            if section_text:
                markdown_lines.append(section_text)
        elif element.name == 'img':
            # 处理图片
            img_url = element.get('data-src') or element.get('src')
            if img_url and img_url in img_mapping:
                alt_text = element.get('alt') or element.get('title') or ""
                markdown_lines.append(f"![{alt_text}]({img_mapping[img_url]})")
                markdown_lines.append("")
        elif element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            # 处理标题
            level = int(element.name[1])
            text = element.get_text().strip()
            if text:
                markdown_lines.append(f"{'#' * level} {text}")
                markdown_lines.append("")
        elif element.name == 'blockquote':
            # 处理引用
            text = element.get_text().strip()
            if text:
                for line in text.split('\n'):
                    if line.strip():
                        markdown_lines.append(f"> {line}")
                markdown_lines.append("")
        elif element.name in ['ul', 'ol']:
            # 处理列表
            list_items = element.find_all('li', recursive=False)
            for i, li in enumerate(list_items):
                text = process_inline_elements(li)
                if text.strip():
                    if element.name == 'ul':
                        markdown_lines.append(f"- {text}")
                    else:
                        markdown_lines.append(f"{i+1}. {text}")
            markdown_lines.append("")
        elif element.name == 'pre':
            # 处理代码块
            code_text = element.get_text()
            if code_text:
                # 判断是否是代码块
                if element.find('code'):
                    # 有code标签，说明是代码块
                    markdown_lines.append("```")
                    markdown_lines.append(code_text)
                    markdown_lines.append("```")
                else:
                    markdown_lines.append(code_text)
                markdown_lines.append("")
        elif element.name == 'hr':
            # 处理分割线
            markdown_lines.append("---")
            markdown_lines.append("")
        elif element.name in ['div', 'figure']:
            # 处理其他容器标签
            container_text = process_container(element, img_dir, img_mapping)
            if container_text:
                markdown_lines.append(container_text)

    return '\n'.join(markdown_lines)

def process_inline_elements(element):
    """处理行内元素（粗体、斜体、链接、代码等）"""
    result = []

    for child in element.children:
        if not hasattr(child, 'name'):
            # 纯文本
            text = str(child)
            result.append(text)
        elif child.name in ['strong', 'b']:
            # 粗体
            text = child.get_text()
            result.append(f"**{text}**")
        elif child.name in ['em', 'i']:
            # 斜体
            text = child.get_text()
            result.append(f"*{text}*")
        elif child.name == 'a':
            # 链接
            href = child.get('href', '')
            text = child.get_text()
            if href and text:
                result.append(f"[{text}]({href})")
            else:
                result.append(text)
        elif child.name == 'code':
            # 行内代码
            text = child.get_text()
            result.append(f"`{text}`")
        elif child.name == 'span':
            # 处理span标签
            style = child.get('style', '')
            text = child.get_text()

            # 检查是否是粗体
            if 'font-weight: bold' in style or 'font-weight:700' in style:
                result.append(f"**{text}**")
            # 检查是否是斜体
            elif 'font-style: italic' in style:
                result.append(f"*{text}*")
            else:
                result.append(text)
        elif child.name == 'br':
            # 换行
            result.append("\n")
        elif child.name in ['p', 'section']:
            # 嵌套的段落或section
            result.append(process_inline_elements(child))
        else:
            # 其他标签，直接取文本
            result.append(child.get_text())

    return ''.join(result)

def process_section(element, img_dir, img_mapping):
    """处理section标签"""
    # section可能包含图片和文本的组合
    content = []

    # 检查是否只包含图片
    imgs = element.find_all('img')
    if imgs and len(element.get_text().strip()) == 0:
        # 只包含图片的section
        for img in imgs:
            img_url = img.get('data-src') or img.get('src')
            if img_url and img_url in img_mapping:
                alt_text = img.get('alt') or img.get('title') or ""
                content.append(f"![{alt_text}]({img_mapping[img_url]})")
        return '\n\n'.join(content)
    else:
        # 包含文本的section，按普通元素处理
        return html_to_markdown_enhanced(str(element), img_dir, img_mapping)

def process_container(element, img_dir, img_mapping):
    """处理容器元素（div、figure等）"""
    # 如果容器只包含一张图片
    imgs = element.find_all('img')
    if len(imgs) == 1 and len(element.get_text().strip()) == 0:
        img = imgs[0]
        img_url = img.get('data-src') or img.get('src')
        if img_url and img_url in img_mapping:
            alt_text = img.get('alt') or img.get('title') or ""
            return f"![{alt_text}]({img_mapping[img_url]})"

    # 否则按普通元素处理
    return html_to_markdown_enhanced(str(element), img_dir, img_mapping)

def crawl_wechat_article_enhanced(url, base_save_dir):
    """爬取微信文章，完整保留内容和格式"""

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'https://mp.weixin.qq.com/'
    }

    try:
        # 获取文章
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        response.encoding = 'utf-8'

        soup = BeautifulSoup(response.text, 'html.parser')

        # 提取标题
        title_elem = soup.find('h1', class_='rich_media_title') or soup.find('h2', class_='rich_media_title')
        if title_elem:
            title = title_elem.get_text().strip()
        else:
            title_elem = soup.find('title')
            title = title_elem.get_text().strip() if title_elem else "Untitled"

        # 提取作者
        author_elem = soup.find('a', class_='rich_media_meta_link')
        author = author_elem.get_text().strip() if author_elem else ""

        # 提取发布时间
        time_elem = soup.find('em', class_='rich_media_meta_text')
        publish_time = time_elem.get_text().strip() if time_elem else ""

        # 生成带日期前缀的文件名
        filename_prefix = generate_filename_prefix()
        safe_title = sanitize_filename(title)
        md_filename = f"{filename_prefix}-{safe_title}.md"

        # 创建文章目录
        article_dir_name = safe_title
        article_dir = os.path.join(base_save_dir, article_dir_name)
        os.makedirs(article_dir, exist_ok=True)

        # 创建图片目录
        img_dir = os.path.join(article_dir, 'images')
        os.makedirs(img_dir, exist_ok=True)

        # 提取文章内容
        content_elem = soup.find('div', class_='rich_media_content')
        if not content_elem:
            content_elem = soup.find('div', id='js_content')

        img_mapping = {}
        img_counter = 1

        # 先下载所有图片
        if content_elem:
            imgs = content_elem.find_all('img')
            for img in imgs:
                img_url = img.get('data-src') or img.get('src')
                if img_url:
                    # 转换相对URL为绝对URL
                    if img_url.startswith('//'):
                        img_url = 'https:' + img_url
                    elif img_url.startswith('/'):
                        img_url = urljoin('https://mp.weixin.qq.com', img_url)

                    # 下载图片
                    img_filename = download_image(img_url, img_dir, f"img_{img_counter}")
                    if img_filename:
                        img_mapping[img_url] = f"images/{img_filename}"
                        img_counter += 1

        # 构建markdown内容
        markdown_content = []

        # 添加头部信息
        markdown_content.append(f"# {title}")
        markdown_content.append("")
        if author:
            markdown_content.append(f"**作者**: {author}")
        if publish_time:
            markdown_content.append(f"**发布时间**: {publish_time}")
        markdown_content.append(f"**来源**: {url}")
        markdown_content.append(f"**爬取时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        markdown_content.append("")
        markdown_content.append("---")
        markdown_content.append("")

        # 转换文章内容为markdown
        if content_elem:
            article_markdown = html_to_markdown_enhanced(str(content_elem), img_dir, img_mapping)
            markdown_content.append(article_markdown)

        # 合并所有内容
        final_markdown = '\n'.join(markdown_content)

        # 保存到文件
        md_filepath = os.path.join(article_dir, md_filename)
        with open(md_filepath, 'w', encoding='utf-8') as f:
            f.write(final_markdown)

        # 同时保存一个不带前缀的article.md
        default_filepath = os.path.join(article_dir, 'article.md')
        with open(default_filepath, 'w', encoding='utf-8') as f:
            f.write(final_markdown)

        print(f"文章已保存到: {article_dir}")
        print(f"文件名: {md_filename}")
        print(f"图片保存在: {img_dir}")
        print(f"下载了 {len(img_mapping)} 张图片")

        return {
            'article_dir': article_dir,
            'md_filename': md_filename,
            'md_filepath': md_filepath,
            'img_count': len(img_mapping)
        }

    except Exception as e:
        print(f"爬取文章出错: {str(e)}")
        return None

if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("用法: python wechat_crawler_enhanced.py <url> <save_directory>")
        sys.exit(1)

    url = sys.argv[1]
    save_dir = sys.argv[2]

    # 创建保存目录
    os.makedirs(save_dir, exist_ok=True)

    # 爬取文章
    result = crawl_wechat_article_enhanced(url, save_dir)

    if result:
        print(f"\n✅ 成功！")
        print(f"文章目录: {result['article_dir']}")
        print(f"Markdown文件: {result['md_filepath']}")
        print(f"下载了 {result['img_count']} 张图片")
    else:
        print("\n❌ 爬取失败")
        sys.exit(1)