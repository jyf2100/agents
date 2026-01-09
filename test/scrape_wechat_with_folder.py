#!/usr/bin/env python3
"""
微信公众号文章爬取器 - 带目录结构版本
"""

import requests
from bs4 import BeautifulSoup
import os
import re
from datetime import datetime
import time

def sanitize_filename(filename):
    """清理文件名中的非法字符"""
    # 移除或替换无效字符
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    filename = filename.replace('\n', ' ').strip()
    # 限制长度
    if len(filename) > 80:
        filename = filename[:80]
    return filename

def scrape_wechat_article_with_folder(url, base_save_dir):
    """爬取微信公众号文章并保存到指定目录结构"""

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'https://mp.weixin.qq.com/'
    }

    try:
        print(f"正在爬取: {url}")
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        response.encoding = 'utf-8'

        # 解析HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # 提取标题
        title_elem = soup.find('h1', class_='rich_media_title') or soup.find('h2', class_='rich_media_title')
        if not title_elem:
            # 尝试其他可能的标题选择器
            title_elem = soup.find('title')
        title = title_elem.get_text().strip() if title_elem else "未命名文章"
        print(f"文章标题: {title}")

        # 生成文件名
        safe_title = sanitize_filename(title)
        date_prefix = datetime.now().strftime('%Y%m%d')

        # 创建以文件名命名的目录
        article_dir = os.path.join(base_save_dir, safe_title)
        os.makedirs(article_dir, exist_ok=True)

        # 创建图片目录
        img_dir = os.path.join(article_dir, 'images')
        os.makedirs(img_dir, exist_ok=True)

        # 生成MD文件名
        md_filename = f"{date_prefix}-{safe_title}.md"
        md_filepath = os.path.join(article_dir, md_filename)

        # 提取作者
        author_elem = soup.find('span', class_='rich_media_meta rich_media_meta_nickname')
        if not author_elem:
            author_elem = soup.find('a', class_='rich_media_meta_link')
        author = author_elem.get_text().strip() if author_elem else ""

        # 提取发布时间
        time_elem = soup.find('em', class_='rich_media_meta_text')
        publish_time = time_elem.get_text().strip() if time_elem else ""

        # 提取内容
        content_elem = soup.find('div', class_='rich_media_content')
        if not content_elem:
            content_elem = soup.find('div', id='js_content')

        if not content_elem:
            print("未找到文章内容")
            return None

        # 处理图片
        img_counter = 1
        img_mapping = {}

        # 下载所有图片
        imgs = content_elem.find_all('img')
        for img in imgs:
            img_url = img.get('data-src') or img.get('src')
            if img_url:
                # 转换URL
                if img_url.startswith('//'):
                    img_url = 'https:' + img_url

                # 记录图片映射
                img_filename = f"image_{img_counter}.jpg"
                img_mapping[img_url] = f"images/{img_filename}"
                img_counter += 1

        # 转换内容为Markdown
        markdown_lines = []

        # 添加头部信息
        markdown_lines.append(f"# {title}")
        markdown_lines.append("")
        if author:
            markdown_lines.append(f"**作者**: {author}")
        if publish_time:
            markdown_lines.append(f"**发布时间**: {publish_time}")
        markdown_lines.append(f"**来源**: {url}")
        markdown_lines.append(f"**爬取时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        markdown_lines.append("")
        markdown_lines.append("---")
        markdown_lines.append("")

        # 处理文章内容
        sections = content_elem.find_all(['section', 'p'])

        for section in sections:
            # 处理图片
            imgs = section.find_all('img')
            for img in imgs:
                img_url = img.get('data-src') or img.get('src')
                if img_url in img_mapping:
                    markdown_lines.append(f"![图片]({img_mapping[img_url]})")
                    markdown_lines.append("")

            # 处理文本
            text = section.get_text().strip()
            if text:
                # 检查是否是标题
                if section.find('strong') and len(text) < 100:
                    # 可能是小标题
                    markdown_lines.append(f"### {text}")
                    markdown_lines.append("")
                else:
                    # 普通段落
                    markdown_lines.append(text)
                    markdown_lines.append("")

        # 清理空行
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

        markdown_content = '\n'.join(final_lines)

        # 保存到文件
        with open(md_filepath, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

        print(f"\n✅ 成功保存到: {article_dir}")
        print(f"MD文件: {md_filename}")
        print(f"图片保存在: {img_dir}")
        print(f"包含 {len(img_mapping)} 张图片")

        return {
            'article_dir': article_dir,
            'md_filename': md_filename,
            'md_filepath': md_filepath,
            'img_count': len(img_mapping)
        }

    except Exception as e:
        print(f"错误: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("用法: python scrape_wechat_with_folder.py <url> <save_directory>")
        sys.exit(1)

    url = sys.argv[1]
    save_dir = sys.argv[2]

    # 爬取文章
    result = scrape_wechat_article_with_folder(url, save_dir)

    if result:
        print(f"\n成功爬取并保存文章")
    else:
        print(f"\n爬取失败")
        sys.exit(1)