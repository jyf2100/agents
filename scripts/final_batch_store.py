#!/usr/bin/env python3
"""
批量存储 2026 年微信文章到 AI-Clone 知识库
使用 MCP Memory Service 进行存储
"""

import json
import subprocess
import sys
from pathlib import Path

# 输入文件
JSONL_FILE = Path("/mnt/disk01/workspaces/worksummary/agents/scripts/batch_articles/batch_store_2026.jsonl")

# MCP Memory Service 命令
MCP_STORE_CMD = "mcp__memory-service__store_memory"


def read_articles(limit=None):
    """读取文章数据"""
    articles = []
    with open(JSONL_FILE, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f):
            if limit and i >= limit:
                break
            articles.append(json.loads(line))
    return articles


def store_article(article):
    """存储单篇文章（生成存储指令）"""
    content = article['content']
    tags = article['tags']
    metadata = article['metadata']

    # 为了避免内容过大，截取摘要
    if len(content) > 5000:
        content = content[:5000] + "\n\n...(内容已截断，完整内容见原文文件)"

    # 返回存储数据
    return {
        'content': content,
        'tags': tags,
        'metadata': metadata
    }


def generate_batch_script(articles, output_file, batch_size=10):
    """生成批量存储脚本"""
    with open(output_file, 'w') as f:
        f.write("#!/bin/bash\n")
        f.write("# 批量存储文章到 AI-Clone 知识库\n\n")
        f.write(f"# 共 {len(articles)} 篇文章\n\n")

        for i, article in enumerate(articles, 1):
            data = store_article(article)
            title = article['metadata'].get('title', '无标题')
            tags_str = ','.join(data['tags'])

            f.write(f"# [{i}/{len(articles)}] {title}\n")
            f.write(f"# Tags: {tags_str}\n")
            f.write(f"# 由于 MCP 需要通过 Claude 调用，这里记录存储信息\n")
            f.write(f"echo '存储 [{i}/{len(articles)}]: {title}'\n\n")

    print(f"已生成批量脚本: {output_file}")


def main():
    if not JSONL_FILE.exists():
        print(f"错误: 找不到文件 {JSONL_FILE}")
        sys.exit(1)

    # 读取所有文章
    articles = read_articles()
    print(f"读取到 {len(articles)} 篇文章")

    # 生成批量脚本
    script_file = Path("/mnt/disk01/workspaces/worksummary/agents/scripts/batch_articles/store_all.sh")
    generate_batch_script(articles, script_file)

    # 统计标签
    tag_counts = {}
    for article in articles:
        for tag in article['tags']:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1

    print("\n标签统计:")
    for tag, count in sorted(tag_counts.items(), key=lambda x: -x[1])[:10]:
        print(f"  {tag}: {count}")

    print(f"\n由于 MCP Memory Service 需要通过 Claude 调用，")
    print("建议使用 Claude CLI 批量存储：")
    print(f"  claude -p -- '将 {JSONL_FILE} 中的所有文章存入 AI-Clone 知识库'")


if __name__ == '__main__':
    main()
