#!/usr/bin/env python3
"""
通过 MCP Memory Service 批量存储文章到 AI-Clone 知识库
"""

import json
import subprocess
import sys
from pathlib import Path

# JSONL 文件路径
JSONL_FILE = Path("/mnt/disk01/workspaces/worksummary/agents/scripts/batch_articles/batch_store_2026.jsonl")


def store_memory(content, tags, metadata):
    """通过 MCP 存储单条记忆"""
    # 使用 mcp memory-service 命令
    # 这里使用 subprocess 调用 claude MCP 服务

    # 构建存储指令
    tags_str = " ".join([f"--tag {t}" for t in tags])
    metadata_json = json.dumps(metadata, ensure_ascii=False)

    # 实际存储 - 这里需要通过 Claude MCP 服务调用
    # 由于 Python 无法直接调用 MCP，我们生成可执行的 shell 脚本
    pass


def generate_shell_commands():
    """生成 shell 脚本进行批量存储"""
    output_file = Path("/mnt/disk01/workspaces/worksummary/agents/scripts/batch_store_articles.sh")

    with open(JSONL_FILE, 'r', encoding='utf-8') as f:
        articles = [json.loads(line) for line in f]

    with open(output_file, 'w') as out:
        out.write("#!/bin/bash\n")
        out.write("# 批量存储 2026 年文章到 AI-Clone 知识库\n\n")
        out.write(f"# 共 {len(articles)} 篇文章\n\n")

        out.write("echo '开始批量存储...'\n")
        out.write("echo '========================================'\n\n")

        for i, article in enumerate(articles, 1):
            title = article['metadata']['title']
            tags = article['tags']
            content = article['content'][:500] + '...'  # 截取前500字符作为预览

            out.write(f"# {i}. {title}\n")
            out.write(f"echo '存储 [{i}/{len(articles)}]: {title}'\n")
            out.write(f"# Tags: {', '.join(tags)}\n")
            out.write("# TODO: 通过 MCP Memory Service 存储\n")
            out.write("\n")

        out.write("\necho '========================================'\n")
        out.write("echo '批量存储完成!'\n")

    print(f"已生成 shell 脚本: {output_file}")
    return len(articles)


def main():
    if not JSONL_FILE.exists():
        print(f"错误: 找不到文件 {JSONL_FILE}")
        sys.exit(1)

    # 读取所有文章
    with open(JSONL_FILE, 'r', encoding='utf-8') as f:
        articles = [json.loads(line) for line in f]

    print(f"读取到 {len(articles)} 篇文章")
    print("\n前3篇文章预览:")
    print("=" * 60)

    for i, article in enumerate(articles[:3], 1):
        print(f"\n{i}. {article['metadata']['title']}")
        print(f"   标签: {', '.join(article['tags'])}")
        print(f"   内容长度: {len(article['content'])} 字符")

    print("\n" + "=" * 60)
    print(f"\n准备存储 {len(articles)} 篇文章到 AI-Clone 知识库...")

    # 这里需要通过 Claude MCP 服务进行实际存储
    # 生成统计信息
    tag_counts = {}
    for article in articles:
        for tag in article['tags']:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1

    print("\n标签统计:")
    for tag, count in sorted(tag_counts.items(), key=lambda x: -x[1])[:10]:
        print(f"  {tag}: {count}")

    print("\n由于 MCP Memory Service 需要通过 Claude 调用，")
    print("请使用以下方式之一进行存储：")
    print("1. 在 Claude 中运行: '将 scripts/batch_articles/batch_store_2026.jsonl 中的文章存入知识库'")
    print("2. 运行工作流脚本: bash .claude/hooks/daily_wechat_workflow.sh")


if __name__ == '__main__':
    main()
