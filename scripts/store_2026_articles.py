#!/usr/bin/env python3
"""
将 2026 年爬取的微信文章批量存入 AI-Clone 知识库
使用 MCP Memory Service 进行存储
"""

import os
import sys
import re
from pathlib import Path
from datetime import datetime
import hashlib

# 项目根目录
PROJECT_DIR = Path("/mnt/disk01/workspaces/worksummary/agents")
WECHAT_DIR = PROJECT_DIR / "10-微信批量爬取"


def extract_article_content(filepath):
    """从 Markdown 文件中提取文章内容和元数据"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 提取元数据（文件头部的 --- 块）
    metadata = {}
    body = content

    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            metadata_section = parts[1]
            body = parts[2].strip()

            # 解析元数据
            for line in metadata_section.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    metadata[key.strip()] = value.strip()

    return metadata, body


def generate_summary(body, max_length=300):
    """生成文章摘要"""
    # 移除 Markdown 标记
    text = re.sub(r'[#*`_\[\]]', '', body)
    # 移除多余空行
    text = re.sub(r'\n\s*\n', '\n\n', text)
    # 截取前面部分作为摘要
    if len(text) > max_length:
        return text[:max_length] + '...'
    return text


def get_content_hash(content):
    """生成内容哈希，用于去重"""
    return hashlib.md5(content.encode('utf-8')).hexdigest()


def store_article(filepath, metadata, body):
    """存储单篇文章到 AI-Clone 知识库"""
    # 使用 MCP Memory Service
    # 这里需要通过 Claude 的 MCP 服务来调用
    # 暂时返回存储指令，由主程序处理
    title = metadata.get('title', Path(filepath).parent.name)
    author = metadata.get('author', '未知作者')
    date = metadata.get('date', '')
    source = metadata.get('source', '微信公众号')

    # 生成标签
    tags = ['wechat', 'article']
    if date:
        tags.append(f'date:{date[:4]}')  # 年份标签

    # 构建存储内容
    summary = generate_summary(body)

    storage_content = f"""# {title}

**作者**: {author}
**来源**: {source}
**发布日期**: {date}
**原文链接**: {metadata.get('url', '无')}
**爬取时间**: {metadata.get('crawl_time', '')}

---

{body}
"""

    return {
        'content': storage_content,
        'tags': tags,
        'metadata': {
            'title': title,
            'author': author,
            'source': source,
            'date': date,
            'url': metadata.get('url', ''),
            'file_path': str(filepath.relative_to(PROJECT_DIR)),
            'content_hash': get_content_hash(body)
        }
    }


def main():
    """主函数：批量处理 2026 年文章"""
    # 查找所有 2026 年的文章
    article_files = []
    for pattern in ['202601*', '202602*', '202603*', '202604*', '202605*',
                    '202606*', '202607*', '202608*', '202609*', '202610*',
                    '202611*', '202612*']:
        article_files.extend(WECHAT_DIR.glob(f'{pattern}/**/*.md'))

    article_files = [f for f in article_files if f.is_file()]

    print(f"找到 {len(article_files)} 篇 2026 年的文章")
    print("=" * 50)

    # 批量处理
    articles_to_store = []
    for filepath in article_files:
        try:
            metadata, body = extract_article_content(filepath)
            article_data = store_article(filepath, metadata, body)
            articles_to_store.append(article_data)
        except Exception as e:
            print(f"处理文件失败: {filepath.relative_to(PROJECT_DIR)} - {e}")

    print(f"\n成功解析 {len(articles_to_store)} 篇文章")
    print("=" * 50)

    # 输出存储脚本（供后续批处理）
    print("\n生成批量存储脚本...")

    with open(PROJECT_DIR / 'scripts' / 'batch_store_commands.sh', 'w') as f:
        f.write("#!/bin/bash\n")
        f.write("# 批量存储 2026 年文章到 AI-Clone 知识库\n\n")
        f.write(f"# 共 {len(articles_to_store)} 篇文章\n\n")

        for i, article in enumerate(articles_to_store, 1):
            # 将文章内容写入临时文件
            temp_file = f"/tmp/article_{i}.md"
            f.write(f"# {article['metadata']['title']}\n")
            f.write(f'echo "{article["metadata"]["title"]}"\n')
            # 这里需要通过 Claude MCP 调用存储
            # 由于 shell 无法直接传递复杂内容，这里生成指令供参考
            f.write(f"# TODO: Store with tags: {','.join(article["tags"])}\n")
            f.write("\n")

    print(f"存储命令已生成: {PROJECT_DIR}/scripts/batch_store_commands.sh")
    print("\n下一步：使用 Claude MCP Memory Service 批量存储")


if __name__ == '__main__':
    main()
