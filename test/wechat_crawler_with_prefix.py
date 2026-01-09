#!/usr/bin/env python3
"""
微信公众号文章爬取器（支持日期前缀文件名）
爬取文章并转换为Markdown格式，生成 {yyyymmdd}-****.md 格式的文件名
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

def crawl_wechat_article(url, base_save_dir):
    """爬取微信文章并保存为markdown格式"""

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
            # 回退到页面标题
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

        # 创建文章目录（使用标题作为目录名）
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

        markdown_content = []

        # 添加头部信息
        markdown_content.append(f"# {title}\n")
        if author:
            markdown_content.append(f"**作者**: {author}\n")
        if publish_time:
            markdown_content.append(f"**发布时间**: {publish_time}\n")
        markdown_content.append(f"**来源**: {url}\n")
        markdown_content.append(f"**爬取时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        markdown_content.append("---\n")

        img_counter = 1

        if content_elem:
            # 处理内容中的每个元素
            for element in content_elem.find_all(['p', 'section', 'img', 'strong', 'em', 'blockquote', 'ul', 'ol', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']):

                if element.name == 'img':
                    # 处理图片
                    img_url = element.get('data-src') or element.get('src')
                    if img_url:
                        # 转换相对URL为绝对URL
                        if img_url.startswith('//'):
                            img_url = 'https:' + img_url
                        elif img_url.startswith('/'):
                            img_url = urljoin('https://mp.weixin.qq.com', img_url)

                        # 下载图片
                        img_filename = download_image(img_url, img_dir, f"img_{img_counter}")
                        if img_filename:
                            # 获取alt文本
                            alt_text = element.get('alt') or element.get('title') or f"图片{img_counter}"
                            markdown_content.append(f"![{alt_text}](images/{img_filename})\n")
                            img_counter += 1

                elif element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                    # 处理标题
                    level = int(element.name[1])
                    text = element.get_text().strip()
                    if text:
                        markdown_content.append(f"{'#' * (level + 1)} {text}\n")

                elif element.name == 'blockquote':
                    # 处理引用
                    text = element.get_text().strip()
                    if text:
                        for line in text.split('\n'):
                            markdown_content.append(f"> {line}\n")
                        markdown_content.append("\n")

                elif element.name in ['ul', 'ol']:
                    # 处理列表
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
                    # 处理段落和节
                    # 检查是否只包含图片
                    if element.find('img'):
                        continue  # 已在上面处理

                    # 处理带格式的文本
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

        # 合并所有内容
        markdown = ''.join(markdown_content)

        # 保存到文件（使用带前缀的文件名）
        md_filepath = os.path.join(article_dir, md_filename)

        with open(md_filepath, 'w', encoding='utf-8') as f:
            f.write(markdown)

        # 同时保存一个不带前缀的article.md作为默认文件
        default_filepath = os.path.join(article_dir, 'article.md')
        with open(default_filepath, 'w', encoding='utf-8') as f:
            f.write(markdown)

        print(f"文章已保存到: {article_dir}")
        print(f"文件名: {md_filename}")
        print(f"图片保存在: {img_dir}")
        print(f"图片数量: {img_counter - 1}")

        return {
            'article_dir': article_dir,
            'md_filename': md_filename,
            'md_filepath': md_filepath,
            'img_dir': img_dir,
            'img_count': img_counter - 1
        }

    except Exception as e:
        print(f"爬取文章出错: {str(e)}")
        return None

if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("用法: python wechat_crawler_with_prefix.py <url> <save_directory>")
        sys.exit(1)

    url = sys.argv[1]
    save_dir = sys.argv[2]

    # 创建保存目录
    os.makedirs(save_dir, exist_ok=True)

    # 爬取文章
    result = crawl_wechat_article(url, save_dir)

    if result:
        print(f"\n✅ 成功！")
        print(f"文章目录: {result['article_dir']}")
        print(f"Markdown文件: {result['md_filepath']}")
        print(f"下载了 {result['img_count']} 张图片")
    else:
        print("\n❌ 爬取失败")
        sys.exit(1)