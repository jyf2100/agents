#!/usr/bin/env python3
"""
将 2026-01-07 和 2026-01-08 的新增微信文章存入 AI-Clone 知识库
"""

import json
import re
from pathlib import Path
from datetime import datetime
import hashlib

# 项目目录
PROJECT_DIR = Path("/mnt/disk01/workspaces/worksummary/agents")
WECHAT_DIR = PROJECT_DIR / "10-微信批量爬取"

# 新增文章列表
NEW_ARTICLES = [
    # 2026-01-07 新增 (12篇)
    "10-微信批量爬取/20260107/报名倒计时丨1月24日Milvus社区广州Unstructured Data Meetup（新年第一/20260108-报名倒计时丨1月24日Milvus社区广州Unstructured Data Meetup（新年第一.md",
    "10-微信批量爬取/20260107/从过拟合到通用！ViMoGen开启3D人体动作生成新纪元/20260108-从过拟合到通用！ViMoGen开启3D人体动作生成新纪元.md",
    "10-微信批量爬取/20260107/多模态推理新范式！DiffThinker：用扩散模型「画」出推理和答案/20260108-多模态推理新范式！DiffThinker：用扩散模型「画」出推理和答案.md",
    "10-微信批量爬取/20260107/今日开源（2026-1-7）：z-lab开源DFlash，轻量架构赋能推测解码，NLP快速响应再提速/20260108-今日开源（2026-1-7）：z-lab开源DFlash，轻量架构赋能推测解码，NLP快速响应再提速.md",
    "10-微信批量爬取/20260107/仅用112数据，撬动人形机器人全身精准追踪！稳定完成跑跳急停、跨栏等复杂动作/20260108-仅用112数据，撬动人形机器人全身精准追踪！稳定完成跑跳急停、跨栏等复杂动作.md",
    "10-微信批量爬取/20260107/没错，马斯克的二次元「女友」被雷蛇装到外设里了/20260108-没错，马斯克的二次元「女友」被雷蛇装到外设里了.md",
    "10-微信批量爬取/20260107/三个文件的Skill就能复刻 Manus 的核心工作流？/20260108-三个文件的Skill就能复刻 Manus 的核心工作流？.md",
    "10-微信批量爬取/20260107/首次Vibe Coding开课了！首月最丰富组队学习来了🥳（多达18个课程）/20260108-首次Vibe Coding开课了！首月最丰富组队学习来了🥳（多达18个课程）.md",
    "10-微信批量爬取/20260107/一天上线两个网站：AI时代的高效工作法/20260108-一天上线两个网站：AI时代的高效工作法.md",
    "10-微信批量爬取/20260107/AAAI 2026 新加坡在吗？中国电信 TeleAI 邀你晚宴/20260108-AAAI 2026 新加坡在吗？中国电信 TeleAI 邀你晚宴.md",
    "10-微信批量爬取/20260107/Claude Code状态栏美化指南：从基础配置到Powerline风格/20260108-Claude Code状态栏美化指南：从基础配置到Powerline风格.md",
    "10-微信批量爬取/20260107/Transformer+UNet，发文的不二选择！思路设计得好，顶会没烦恼/20260108-Transformer+UNet，发文的不二选择！思路设计得好，顶会没烦恼.md",
    # 2026-01-08 (9篇)
    "10-微信批量爬取/20260108/大道至简！Cursor发表了一个长篇悔改书/20260108-大道至简！Cursor发表了一个长篇悔改书.md",
    "10-微信批量爬取/20260108/刚刚，智谱敲钟上市了，市值达528亿港元/20260108-刚刚，智谱敲钟上市了，市值达528亿港元.md",
    "10-微信批量爬取/20260108/今天智谱上市，成为全球大模型第一股！/20260108-今天智谱上市，成为全球大模型第一股！.md",
    "10-微信批量爬取/20260108/年度总结｜2025多模态领域前沿技术进展！/20260108-年度总结｜2025多模态领域前沿技术进展！.md",
    "10-微信批量爬取/20260108/深入感知级别图像理解：UniPercept 统一图像美学、质量与结构纹理感知/20260108-深入感知级别图像理解：UniPercept 统一图像美学、质量与结构纹理感知.md",
    "10-微信批量爬取/20260108/Claude Code 2.0.76到2.1.1版本更新：新年第一个大版本，Skills热重载来了/20260108-Claude Code 2.0.76到2.1.1版本更新：新年第一个大版本，Skills热重载来了.md",
    "10-微信批量爬取/20260108/Claude Code之父的13条实战心得：我是如何用AI写AI的/20260108-Claude Code之父的13条实战心得：我是如何用AI写AI的.md",
    "10-微信批量爬取/20260108/Skills的热重载来了！Claude Code 2.1.0 版本更新日志/20260108-Skills的热重载来了！Claude Code 2.1.0 版本更新日志.md",
    "10-微信批量爬取/20260108/SOP：具身智能在线进化新范式，为大规模真实世界部署而生/20260108-SOP：具身智能在线进化新范式，为大规模真实世界部署而生.md",
]


def parse_article(filepath):
    """解析文章内容"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 提取元数据
    metadata = {}
    lines = content.split('\n')

    # 读取头部元数据（前6行）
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

    # 提取标题和正文
    title = lines[0].replace('#', '').strip() if lines else ''
    # 从文件名提取标题作为备选
    if not title:
        title = Path(filepath).parent.name

    # 找到分隔线后的正文
    body_start = content.find('---')
    if body_start != -1:
        body = content[body_start + 3:].strip()
    else:
        body = content

    # 生成摘要
    body_clean = re.sub(r'[#*`_\[\]]', '', body)
    summary = body_clean[:300] + '...' if len(body_clean) > 300 else body_clean

    return {
        'title': title,
        'metadata': metadata,
        'body': body,
        'summary': summary,
        'file_path': str(filepath)
    }


def generate_tags(metadata, title):
    """生成文章标签"""
    tags = ['wechat', 'article', '2026']

    title_lower = title.lower()
    if any(kw in title_lower for kw in ['claude', 'anthropic']):
        tags.append('claude')
    if any(kw in title_lower for kw in ['agent', '智能体']):
        tags.append('agent')
    if any(kw in title_lower for kw in ['llm', '模型', 'gpt', 'deepseek', '智谱']):
        tags.append('llm')
    if any(kw in title_lower for kw in ['skill', 'workflow']):
        tags.append('workflow')
    if any(kw in title_lower for kw in ['论文', 'paper', '研究']):
        tags.append('research')
    if any(kw in title_lower for kw in ['cursor', 'ide']):
        tags.append('ide')

    return tags


def main():
    """主函数：生成批量存储文件"""
    articles = []
    failed = []

    for rel_path in NEW_ARTICLES:
        filepath = PROJECT_DIR / rel_path
        if not filepath.exists():
            print(f"⚠️  文件不存在: {rel_path}")
            failed.append(rel_path)
            continue

        try:
            article = parse_article(filepath)
            article['tags'] = generate_tags(article['metadata'], article['title'])

            # 构建存储内容
            storage_content = f"""# {article['title']}

**作者**: {article['metadata'].get('author', '未知')}
**发布时间**: {article['metadata'].get('publish_time', '')}
**来源**: {article['metadata'].get('source', '')}
**爬取时间**: {article['metadata'].get('crawl_time', '')}
**文件路径**: {article['file_path']}

---

{article['body']}
"""

            articles.append({
                'content': storage_content,
                'tags': article['tags'],
                'metadata': {
                    'title': article['title'],
                    'author': article['metadata'].get('author', ''),
                    'publish_time': article['metadata'].get('publish_time', ''),
                    'source': article['metadata'].get('source', ''),
                    'file_path': article['file_path']
                }
            })
        except Exception as e:
            print(f"❌ 解析失败: {rel_path} - {e}")
            failed.append(rel_path)

    print(f"✅ 成功解析 {len(articles)} 篇文章")
    if failed:
        print(f"❌ 失败 {len(failed)} 篇")

    # 生成 JSONL 文件供后续处理
    output_file = PROJECT_DIR / "scripts" / "batch_articles" / "new_articles_20260107_08.jsonl"
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as f:
        for article in articles:
            f.write(json.dumps(article, ensure_ascii=False) + '\n')

    print(f"\n📁 已生成批量存储文件: {output_file}")
    print(f"📊 共 {len(articles)} 篇文章待存储")

    # 统计标签
    tag_counts = {}
    for article in articles:
        for tag in article['tags']:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1

    print(f"\n🏷️  标签统计:")
    for tag, count in sorted(tag_counts.items(), key=lambda x: -x[1])[:10]:
        print(f"   {tag}: {count}")


if __name__ == '__main__':
    main()
