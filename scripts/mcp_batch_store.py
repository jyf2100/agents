#!/usr/bin/env python3
"""
通过 MCP Memory Service 批量存储文章到 AI-Clone 知识库
使用 JSONL 格式的输入文件
"""

import json
import sys
from pathlib import Path

# 输入文件
JSONL_FILE = Path("/mnt/disk01/workspaces/worksummary/agents/scripts/batch_articles/new_articles_20260107_08.jsonl")


def read_articles():
    """读取所有文章"""
    articles = []
    with open(JSONL_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            articles.append(json.loads(line))
    return articles


def main():
    if not JSONL_FILE.exists():
        print(f"错误: 文件不存在 {JSONL_FILE}")
        sys.exit(1)

    articles = read_articles()
    print(f"📚 准备存储 {len(articles)} 篇文章到 AI-Clone 知识库")
    print("=" * 60)

    # 输出文章列表供参考
    for i, article in enumerate(articles, 1):
        title = article['metadata']['title']
        tags = article['tags']
        content_len = len(article['content'])

        print(f"\n{i}. {title}")
        print(f"   标签: {', '.join(tags)}")
        print(f"   内容长度: {content_len} 字符")

    print("\n" + "=" * 60)
    print(f"\n⏭️  下一步: 使用 MCP Memory Service 存储这些文章")
    print(f"由于需要通过 Claude MCP 调用，建议使用以下命令:")
    print(f"  claude -p -- '将 {JSONL_FILE} 中的所有文章存入 AI-Clone 知识库'")


if __name__ == '__main__':
    main()
