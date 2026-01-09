#!/usr/bin/env python3
"""
将爬取的微信文章批量解析，准备存储到 AI-Clone 知识库
使用 MCP Memory Service 进行实际存储
"""

import json
import re
from pathlib import Path
from datetime import datetime
import hashlib

# 项目目录
PROJECT_DIR = Path("/mnt/disk01/workspaces/worksummary/agents")
WECHAT_DIR = PROJECT_DIR / "10-微信批量爬取"


def parse_article(article_dir):
    """解析单篇文章目录"""
    article_dir = Path(article_dir)
    if not article_dir.is_dir():
        return None

    md_file = None
    metadata_file = None

    # 查找 .md 文件和 metadata.json
    for file in article_dir.iterdir():
        if file.suffix == '.md' and file.name != 'README.md':
            md_file = file
        elif file.name == 'metadata.json':
            metadata_file = file

    if not md_file:
        return None

    # 读取文章内容
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 读取 metadata（如果存在）
    metadata = {}
    if metadata_file:
        with open(metadata_file, 'r', encoding='utf-8') as f:
            metadata = json.load(f)

    # 提取标题和元数据
    lines = content.split('\n')
    title = lines[0].replace('#', '').strip() if lines else article_dir.parent.name

    # 解析头部元数据
    for line in lines[1:6]:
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

    # 找到正文开始位置
    body_start = content.find('---')
    if body_start != -1:
        body = content[body_start + 3:].strip()
    else:
        body = content

    return {
        'title': title,
        'content': body,
        'full_content': content,
        'metadata': metadata,
        'file_path': str(md_file),
        'dir_name': article_dir.name
    }


def generate_tags(metadata, title):
    """根据文章内容生成标签"""
    tags = ['wechat', 'article']

    title_lower = title.lower()
    content_lower = (metadata.get('content', '') + ' ' + title).lower()

    # 技术标签
    if any(kw in title_lower for kw in ['claude', 'anthropic']):
        tags.extend(['claude', 'llm'])
    if any(kw in title_lower for kw in ['agent', '智能体', 'agentsdk']):
        tags.append('agent')
    if any(kw in title_lower for kw in ['skill', 'workflow']):
        tags.append('workflow')
    if any(kw in title_lower for kw in ['cursor', 'ide', 'vscode']):
        tags.append('ide')
    if any(kw in title_lower for kw in ['llm', 'gpt', 'deepseek', '智谱', 'gemini']):
        tags.append('llm')
    if any(kw in title_lower for kw in ['论文', 'paper', '研究', 'aaai', 'nips']):
        tags.append('research')
    if any(kw in title_lower for kw in ['rag', '检索', '向量']):
        tags.append('rag')
    if any(kw in title_lower for kw in ['开源', 'open-source', 'github']):
        tags.append('opensource')
    if any(kw in title_lower for kw in ['多模态', 'multimodal', 'vision']):
        tags.append('multimodal')
    if any(kw in title_lower for kw in ['医疗', 'medical', '健康']):
        tags.append('medical')
    if any(kw in title_lower for kw in ['python', 'javascript', 'go', 'rust']):
        tags.append('programming')

    return list(set(tags))


def find_articles_by_date(date_str):
    """查找指定日期的所有文章"""
    date_dir = WECHAT_DIR / date_str
    if not date_dir.exists():
        return []

    articles = []
    for item in date_dir.iterdir():
        if item.is_dir():
            article = parse_article(item)
            if article:
                articles.append(article)

    return articles


def find_recent_articles(since_date=None):
    """查找最近的文章"""
    if since_date:
        # 查找指定日期之后的所有文章
        since_file = PROJECT_DIR / f"scrape_report_{since_date}.json"
        if not since_file.exists():
            return []

        articles = []
        for date_dir in sorted(WECHAT_DIR.iterdir(), reverse=True):
            if date_dir.is_dir() and re.match(r'\d{8}', date_dir.name):
                if date_dir.name >= since_date:
                    articles.extend(find_articles_by_date(date_dir.name))
        return articles
    else:
        # 查找最近一天的文章
        latest_date = max([d.name for d in WECHAT_DIR.iterdir()
                         if d.is_dir() and re.match(r'\d{8}', d.name)])
        return find_articles_by_date(latest_date)


def prepare_for_memory_service(articles):
    """将文章转换为 MCP Memory Service 可用的格式"""
    prepared = []

    for article in articles:
        # 生成唯一标识（基于标题的哈希）
        content_hash = hashlib.md5(
            article['title'].encode('utf-8')
        ).hexdigest()[:12]

        tags = generate_tags(article['metadata'], article['title'])

        # 构建存储内容
        memory_content = f"""# {article['title']}

**作者**: {article['metadata'].get('author', '未知')}
**发布时间**: {article['metadata'].get('publish_time', article['metadata'].get('time', ''))}
**来源**: {article['metadata'].get('source', article['metadata'].get('url', ''))}
**爬取时间**: {article['metadata'].get('crawl_time', '')}

---

{article['content']}
"""

        prepared.append({
            'content': memory_content,
            'tags': tags,
            'metadata': {
                'title': article['title'],
                'author': article['metadata'].get('author', ''),
                'publish_time': article['metadata'].get('publish_time', ''),
                'source': article['metadata'].get('source', ''),
                'url': article['metadata'].get('url', ''),
                'file_path': article['file_path'],
                'content_hash': content_hash
            },
            'memory_type': 'article'
        })

    return prepared


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='将微信文章存储到 AI-Clone 知识库')
    parser.add_argument('--date', help='指定日期 (YYYYMMDD)')
    parser.add_argument('--since', help='查找指定日期之后的文章 (YYYYMMDD)')
    parser.add_argument('--output', default='scripts/batch_articles/wechat_batch.jsonl',
                       help='输出文件路径')
    parser.add_argument('--list', action='store_true', help='仅列出文章，不生成文件')

    args = parser.parse_args()

    # 查找文章
    if args.date:
        articles = find_articles_by_date(args.date)
        print(f"📅 查找日期 {args.date} 的文章...")
    elif args.since:
        articles = find_recent_articles(args.since)
        print(f"📅 查找 {args.since} 之后的所有文章...")
    else:
        # 默认查找最近的文章
        articles = find_recent_articles()
        print(f"📅 查找最近的文章...")

    if not articles:
        print("❌ 没有找到文章")
        return

    print(f"✅ 找到 {len(articles)} 篇文章\n")

    # 准备数据
    prepared = prepare_for_memory_service(articles)

    # 列出文章
    print("📋 文章列表:")
    print("=" * 80)
    for i, article in enumerate(prepared, 1):
        print(f"{i}. {article['metadata']['title']}")
        print(f"   标签: {', '.join(article['tags'])}")
        print(f"   长度: {len(article['content'])} 字符")
        print()

    if args.list:
        return

    # 保存到文件
    output_file = PROJECT_DIR / args.output
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as f:
        for article in prepared:
            f.write(json.dumps(article, ensure_ascii=False) + '\n')

    print("=" * 80)
    print(f"📁 已保存到: {output_file}")
    print(f"\n📊 统计信息:")

    # 标签统计
    tag_counts = {}
    for article in prepared:
        for tag in article['tags']:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1

    print("\n🏷️  标签分布:")
    for tag, count in sorted(tag_counts.items(), key=lambda x: -x[1])[:15]:
        print(f"   {tag}: {count}")

    print(f"\n⏭️  下一步: 在 Claude 中使用 MCP Memory Service 存储这些文章")
    print(f"   文件位置: {output_file}")


if __name__ == '__main__':
    main()
