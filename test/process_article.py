#!/usr/bin/env python3
"""
处理微信文章的图片和markdown文件
1. 替换图片路径为相对路径
2. 重命名图片文件为{文件名}_{图片序号}.{格式}
3. 校验内容格式
"""

import os
import re
import shutil
from pathlib import Path

def process_article_images(article_dir, article_title):
    """处理文章图片"""

    # 获取图片目录
    img_dir = os.path.join(article_dir, 'images')
    if not os.path.exists(img_dir):
        print(f"图片目录不存在: {img_dir}")
        return

    # 获取markdown文件
    md_file = os.path.join(article_dir, 'article.md')
    if not os.path.exists(md_file):
        print(f"Markdown文件不存在: {md_file}")
        return

    # 读取markdown内容
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # 获取所有图片文件
    img_files = sorted([f for f in os.listdir(img_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))])

    # 创建文件名（去除特殊字符）
    safe_title = re.sub(r'[\\/:*?"<>|]', '_', article_title)

    # 重命名图片并更新markdown中的引用
    for idx, img_file in enumerate(img_files, 1):
        # 获取文件扩展名
        ext = os.path.splitext(img_file)[1]

        # 新文件名格式: {文件名}_{图片序号}.{格式}
        new_img_name = f"{safe_title}_{idx}{ext}"

        # 重命名文件
        old_path = os.path.join(img_dir, img_file)
        new_path = os.path.join(img_dir, new_img_name)

        if old_path != new_path:
            shutil.move(old_path, new_path)
            print(f"重命名图片: {img_file} -> {new_img_name}")

        # 更新markdown中的图片引用
        # 处理各种可能的图片引用格式
        patterns = [
            f"images/{img_file}",
            f"./images/{img_file}",
            img_file  # 处理直接使用文件名的情况
        ]

        for pattern in patterns:
            md_content = md_content.replace(pattern, f"images/{new_img_name}")

    # 保存更新后的markdown文件
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(md_content)

    print(f"已更新markdown文件: {md_file}")

def validate_markdown_content(md_file):
    """验证markdown文件内容格式"""

    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()

    print("\n=== Markdown内容验证 ===")

    # 检查是否有标题
    has_title = bool(re.search(r'^# ', content, re.MULTILINE))
    print(f"✓ 包含标题: {'是' if has_title else '否'}")

    # 检查是否有段落（非空行且不是标题）
    paragraphs = re.findall(r'^[^#\s\n].+', content, re.MULTILINE)
    print(f"✓ 包含段落数: {len(paragraphs)}")

    # 检查是否有图片
    images = re.findall(r'!\[.*?\]\(.*?\)', content)
    print(f"✓ 包含图片数: {len(images)}")

    # 检查是否有其他格式元素
    has_bold = '**' in content or '__' in content
    has_italic = '*' in content or '_' in content
    has_code = '`' in content
    has_link = '[' in content and '](' in content

    print(f"✓ 包含粗体: {'是' if has_bold else '否'}")
    print(f"✓ 包含斜体: {'是' if has_italic else '否'}")
    print(f"✓ 包含代码: {'是' if has_code else '否'}")
    print(f"✓ 包含链接: {'是' if has_link else '否'}")

    # 统计信息
    lines = content.split('\n')
    print(f"\n=== 统计信息 ===")
    print(f"总行数: {len(lines)}")
    print(f"字符数: {len(content)}")
    print(f"单词数: {len(content.split())}")

    return {
        'has_title': has_title,
        'paragraph_count': len(paragraphs),
        'image_count': len(images),
        'has_formatting': has_bold or has_italic or has_code
    }

def main():
    """主函数"""
    base_dir = "/mnt/disk01/workspaces/worksummary/agents/02-微信公众号"

    # 获取所有文章目录
    article_dirs = []
    for item in os.listdir(base_dir):
        item_path = os.path.join(base_dir, item)
        if os.path.isdir(item_path) and not item.startswith('.'):
            article_dirs.append((item_path, item))

    print(f"找到 {len(article_dirs)} 个文章目录")

    for article_dir, article_title in article_dirs:
        print(f"\n处理文章: {article_title}")
        print("=" * 50)

        # 处理图片
        process_article_images(article_dir, article_title)

        # 验证markdown内容
        md_file = os.path.join(article_dir, 'article.md')
        if os.path.exists(md_file):
            validate_markdown_content(md_file)

    print("\n✅ 所有文章处理完成！")

if __name__ == "__main__":
    main()