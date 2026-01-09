#!/usr/bin/env python3
"""
批量将 2026 年微信文章存入 AI-Clone 知识库
通过生成 MCP 指令文件进行批量存储
"""

import os
import re
import json
from pathlib import Path
from datetime import datetime

# 配置
PROJECT_DIR = Path("/mnt/disk01/workspaces/worksummary/agents")
WECHAT_DIR = PROJECT_DIR / "10-微信批量爬取"
OUTPUT_DIR = PROJECT_DIR / "scripts" / "batch_articles"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def parse_article(filepath):
    """解析文章元数据和内容"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 提取元数据
    metadata = {}
    lines = content.split('\n')

    # 读取头部元数据
    for i, line in enumerate(lines[1:6]):  # 前5行可能是元数据
        if '---' in line:
            break
        if '**发布时间**' in line:
            metadata['publish_time'] = line.split(':', 1)[1].strip() if ':' in line else ''
        elif '**作者**' in line:
            metadata['author'] = line.split(':', 1)[1].strip() if ':' in line else ''
        elif '**来源**' in line:
            metadata['source'] = line.split(':', 1)[1].strip() if ':' in line else ''
        elif '**爬取时间**' in line:
            metadata['crawl_time'] = line.split(':', 1)[1].strip() if ':' in line else ''

    # 提取标题和正文
    title = lines[0].replace('#', '').strip()

    # 找到分隔线后的正文
    body_start = content.find('---')
    if body_start != -1:
        body = content[body_start + 3:].strip()
    else:
        body = content

    # 生成摘要（前300字）
    body_clean = re.sub(r'[#*`_\[\]]', '', body)
    summary = body_clean[:300] + '...' if len(body_clean) > 300 else body_clean

    return {
        'title': title,
        'metadata': metadata,
        'body': body,
        'summary': summary,
        'file_path': str(filepath.relative_to(PROJECT_DIR))
    }


def generate_tags(metadata, title):
    """生成文章标签"""
    tags = ['wechat', 'article', '2026']

    # 从标题提取主题标签
    title_lower = title.lower()
    if any(kw in title_lower for kw in ['claude', 'anthropic']):
        tags.append('claude')
    if any(kw in title_lower for kw in ['agent', '智能体']):
        tags.append('agent')
    if any(kw in title_lower for kw in ['llm', '模型', 'gpt', 'deepseek']):
        tags.append('llm')
    if any(kw in title_lower for kw in ['skill', 'workflow']):
        tags.append('workflow')
    if any(kw in title_lower for kw in ['论文', 'paper', '研究']):
        tags.append('research')

    return tags


def main():
    """主函数"""
    # 获取所有 2026 年的文章
    article_files = []
    for pattern in ['202601*', '202602*', '202603*', '202604*', '202605*',
                    '202606*', '202607*', '202608*', '202609*', '202610*',
                    '202611*', '202612*']:
        article_files.extend(WECHAT_DIR.glob(f'{pattern}/**/*.md'))

    article_files = sorted([f for f in article_files if f.is_file()])

    print(f"找到 {len(article_files)} 篇 2026 年文章")
    print("=" * 60)

    # 解析所有文章
    articles = []
    for filepath in article_files:
        try:
            article = parse_article(filepath)
            article['tags'] = generate_tags(article['metadata'], article['title'])
            articles.append(article)
        except Exception as e:
            print(f"解析失败: {filepath.name} - {e}")

    print(f"成功解析 {len(articles)} 篇文章")

    # 生成批量存储文件
    batch_file = OUTPUT_DIR / "batch_store_2026.jsonl"
    with open(batch_file, 'w', encoding='utf-8') as f:
        for article in articles:
            # 构建存储内容
            content = f"""# {article['title']}

**作者**: {article['metadata'].get('author', '未知')}
**发布时间**: {article['metadata'].get('publish_time', '')}
**来源**: {article['metadata'].get('source', '')}
**爬取时间**: {article['metadata'].get('crawl_time', '')}
**文件路径**: {article['file_path']}

---

{article['body']}
"""

            storage_data = {
                'content': content,
                'tags': article['tags'],
                'metadata': {
                    'title': article['title'],
                    'author': article['metadata'].get('author', ''),
                    'publish_time': article['metadata'].get('publish_time', ''),
                    'source': article['metadata'].get('source', ''),
                    'file_path': article['file_path'],
                    'year': '2026'
                }
            }
            f.write(json.dumps(storage_data, ensure_ascii=False) + '\n')

    print(f"已生成批量存储文件: {batch_file}")
    print(f"共 {len(articles)} 篇文章待存储")
    print("\n下一步：使用 MCP Memory Service 批量存储")
    print("或运行: claude -p -- '将 scripts/batch_articles/batch_store_2026.jsonl 中的文章存入知识库'")


if __name__ == '__main__':
    main()
