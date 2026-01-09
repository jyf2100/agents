#!/usr/bin/env python3
"""
批量存储文章到 AI-Clone 知识库
直接通过文件操作和 MCP 调用
"""

import json
import sys
from pathlib import Path

# JSONL 文件
JSONL_FILE = Path("/mnt/disk01/workspaces/worksummary/agents/scripts/batch_articles/batch_store_2026.jsonl")

# 输出统计
STATS_FILE = Path("/mnt/disk01/workspaces/worksummary/agents/scripts/batch_articles/storage_stats.json")


def main():
    # 读取所有文章
    with open(JSONL_FILE, 'r', encoding='utf-8') as f:
        articles = [json.loads(line) for line in f]

    print(f"已读取 {len(articles)} 篇文章")
    print("\n需要通过 MCP Memory Service 存储这些文章")
    print("=" * 60)

    # 统计信息
    tag_counts = {}
    for article in articles:
        for tag in article['tags']:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1

    print(f"\n标签统计 (前10):")
    for tag, count in sorted(tag_counts.items(), key=lambda x: -x[1])[:10]:
        print(f"  {tag}: {count}")

    # 生成 Python 脚本用于后续批处理
    script_content = '''#!/usr/bin/env python3
"""
实际执行批量存储 - 使用 Claude MCP
由于需要通过 Claude 调用 MCP 服务，这个脚本需要通过 Claude 执行
"""

import json

# 读取文章数据
with open("''' + str(JSONL_FILE) + '''", 'r') as f:
    articles = [json.loads(line) for line in f]

print(f"准备存储 {len(articles)} 篇文章...")
print("\\n由于需要通过 MCP Memory Service 调用，请使用 Claude 执行批量存储")

# 输出第一条示例
if articles:
    article = articles[0]
    print("\\n示例文章:")
    print(f"标题: {article['metadata']['title']}")
    print(f"标签: {article['tags']}")
    print(f"内容长度: {len(article['content'])} 字符")
'''

    script_path = Path("/mnt/disk01/workspaces/worksummary/agents/scripts/batch_articles/execute_store.py")
    with open(script_path, 'w') as f:
        f.write(script_content)

    print(f"\n已生成执行脚本: {script_path}")
    print("\n下一步: 通过 Claude 执行批量存储")
    print("命令: claude -p -- '将 scripts/batch_articles/batch_store_2026.jsonl 中的所有文章存入 AI-Clone 知识库'")

    # 保存统计信息
    stats = {
        'total_articles': len(articles),
        'tag_counts': tag_counts,
        'jsonl_file': str(JSONL_FILE)
    }
    with open(STATS_FILE, 'w') as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main()
