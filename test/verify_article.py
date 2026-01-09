#!/usr/bin/env python3
"""
验证爬取的文章内容是否完整
"""

import requests
from bs4 import BeautifulSoup
import os

def verify_article_completeness(original_url, md_file):
    """验证文章内容的完整性"""

    # 重新获取原始页面
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    }

    try:
        response = requests.get(original_url, headers=headers, timeout=10)
        response.raise_for_status()
        response.encoding = 'utf-8'

        soup = BeautifulSoup(response.text, 'html.parser')

        # 提取原始内容
        content_elem = soup.find('div', class_='rich_media_content')
        if not content_elem:
            content_elem = soup.find('div', id='js_content')

        if content_elem:
            # 统计原始内容
            original_text = content_elem.get_text()
            original_img_count = len(content_elem.find_all('img'))

            # 读取markdown文件
            with open(md_file, 'r', encoding='utf-8') as f:
                md_content = f.read()

            # 统计markdown内容
            md_img_count = md_content.count('![')

            print("=== 内容完整性验证 ===")
            print(f"原始文本长度: {len(original_text)} 字符")
            print(f"Markdown文本长度: {len(md_content)} 字符")
            print(f"原始图片数量: {original_img_count}")
            print(f"Markdown图片数量: {md_img_count}")

            # 检查是否包含关键内容
            key_phrases = [
                "Claude-monitor",
                "Token用量",
                "安装",
                "使用手册",
                "往期推荐"
            ]

            print("\n=== 关键内容检查 ===")
            for phrase in key_phrases:
                in_original = phrase in original_text
                in_md = phrase in md_content
                status = "✓" if in_md and in_original else "✗"
                print(f"{status} {phrase}: 原文={in_original}, Markdown={in_md}")

            # 检查原文完整性
            print(f"\n=== 原文保留情况 ===")
            text_ratio = len(md_content) / len(original_text) if len(original_text) > 0 else 0
            print(f"内容保留比例: {text_ratio:.2%}")

            if text_ratio > 0.8:  # 80%以上认为是完整的
                print("✓ 文章内容保留完整")
            else:
                print("✗ 文章内容可能不完整")

            return text_ratio > 0.8

    except Exception as e:
        print(f"验证失败: {e}")
        return False

# 执行验证
md_file = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/Ai  Claude必备监控程序——claude-monitor/article.md"
original_url = "https://mp.weixin.qq.com/s/zC5zDa39g_kNQXOvoh7Jmw"

verify_article_completeness(original_url, md_file)