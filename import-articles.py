#!/usr/bin/env python3
"""
批量导入文章到AI分身知识库
"""

import os
import json
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List

class ArticleImporter:
    def __init__(self):
        self.knowledge_base = Path.home() / ".ai-clone/knowledge"
        self.ensure_directories()
        self.existing_articles = self.load_existing_articles()

    def ensure_directories(self):
        """确保知识库目录存在"""
        (self.knowledge_base / "articles").mkdir(parents=True, exist_ok=True)

    def load_existing_articles(self) -> set:
        """加载已存在的文章，用于去重"""
        existing = set()
        articles_dir = self.knowledge_base / "articles"

        if articles_dir.exists():
            for json_file in articles_dir.rglob("*.json"):
                try:
                    with open(json_file, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        # 使用标题作为唯一标识
                        title = data.get('title', '')
                        source = data.get('source', '')
                        if title:
                            existing.add(title)
                        if source:
                            existing.add(source)
                except:
                    pass

        return existing

    def is_duplicate(self, title: str, source: str) -> bool:
        """检查是否重复"""
        return title in self.existing_articles or source in self.existing_articles

    def find_articles(self, source_dirs: List[str]) -> List[Path]:
        """查找所有文章文件"""
        articles = []
        for source_dir in source_dirs:
            dir_path = Path(source_dir)
            if dir_path.exists():
                # 查找所有.md文件
                for md_file in dir_path.rglob("*.md"):
                    # 跳过metadata和索引文件
                    if "metadata" not in md_file.name and md_file.stat().st_size > 500:
                        articles.append(md_file)
        return articles

    def parse_article(self, file_path: Path) -> Dict:
        """解析文章内容"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # 提取标题（从文件名或内容）
            title = self.extract_title(file_path, content)

            # 提取摘要
            summary = self.extract_summary(content)

            # 提取关键词
            keywords = self.extract_keywords(content)

            # 分类
            category = self.classify_article(title, content, keywords)

            return {
                "title": title,
                "source": str(file_path),
                "content": content[:2000],  # 保存前2000字符
                "summary": summary,
                "keywords": keywords,
                "category": category,
                "import_date": datetime.now().isoformat()
            }
        except Exception as e:
            print(f"解析失败 {file_path}: {e}")
            return None

    def extract_title(self, file_path: Path, content: str) -> str:
        """提取标题"""
        # 尝试从内容中提取
        lines = content.split('\n')
        for line in lines[:10]:
            line = line.strip()
            if line.startswith('#'):
                title = line.lstrip('#').strip()
                if len(title) > 3 and len(title) < 100:
                    return title

        # 使用文件名
        return file_path.stem.split('-', 1)[-1] if '-' in file_path.stem else file_path.stem

    def extract_summary(self, content: str) -> str:
        """提取摘要"""
        # 找第一段有意义的文字
        lines = content.split('\n')
        summary_lines = []

        for line in lines[5:20]:  # 跳过标题和日期
            line = line.strip()
            if line and not line.startswith('#') and not line.startswith('!') and len(line) > 10:
                summary_lines.append(line)
                if len(''.join(summary_lines)) > 200:
                    break

        summary = ''.join(summary_lines)[:300]
        return summary if summary else "暂无摘要"

    def extract_keywords(self, content: str) -> List[str]:
        """提取关键词"""
        keywords = []

        # 常见技术关键词
        tech_keywords = [
            'AI', 'Claude', 'GPT', 'LLM', 'Agent', 'Transformer',
            'Python', 'JavaScript', 'Rust', 'Go', 'Java',
            '微服务', '架构', '数据库', '算法', '模型',
            '深度学习', '机器学习', '编程', '开发',
            'Docker', 'Kubernetes', '云原生', 'DevOps',
            'Git', 'GitHub', '项目管理', '团队',
            '性能', '安全', '测试', '部署'
        ]

        content_lower = content.lower()
        for keyword in tech_keywords:
            if keyword.lower() in content_lower:
                keywords.append(keyword)

        # 提取中文关键词（简单版）
        chinese_pattern = r'[\u4e00-\u9fa5]{2,4}'
        chinese_words = re.findall(chinese_pattern, content)
        # 统计词频
        word_count = {}
        for word in chinese_words:
            if len(word) >= 2:
                word_count[word] = word_count.get(word, 0) + 1

        # 取出现频率最高的词
        top_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)[:10]
        for word, count in top_words:
            if count >= 3 and word not in keywords:
                keywords.append(word)

        return keywords[:15]  # 最多15个关键词

    def classify_article(self, title: str, content: str, keywords: List[str]) -> str:
        """分类文章"""
        title_lower = title.lower()
        content_lower = content.lower()

        # 技术架构
        if any(word in title_lower + content_lower for word in ['架构', 'architecture', '设计', 'pattern', '系统']):
            return 'architecture'

        # AI/ML
        if any(word in title_lower + content_lower for word in ['ai', 'llm', 'gpt', 'claude', '模型', '深度学习', '机器学习', 'transformer']):
            return 'ai_ml'

        # 编程开发
        if any(word in title_lower + content_lower for word in ['编程', '代码', '开发', 'programming', 'code', 'git', 'api']):
            return 'programming'

        # 工具使用
        if any(word in title_lower + content_lower for word in ['工具', 'tool', 'cursor', 'vscode', 'claude code', 'cli']):
            return 'tools'

        # 团队管理
        if any(word in title_lower + content_lower for word in ['团队', '管理', 'project', '协作', '效率']):
            return 'management'

        # 默认分类
        return 'general'

    def save_to_knowledge_base(self, article: Dict):
        """保存到知识库"""
        category = article['category']
        category_dir = self.knowledge_base / "articles" / category
        category_dir.mkdir(parents=True, exist_ok=True)

        # 生成文件名
        safe_title = re.sub(r'[^\w\-_\.]', '_', article['title'][:50])
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{safe_title}.json"

        file_path = category_dir / filename
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(article, f, ensure_ascii=False, indent=2)

        return file_path

    def import_articles(self, source_dirs: List[str]):
        """批量导入文章"""
        print(f"🔍 扫描目录: {source_dirs}")

        articles = self.find_articles(source_dirs)
        print(f"📄 找到 {len(articles)} 篇文章")

        # 统计
        stats = {
            'total': len(articles),
            'success': 0,
            'duplicate': 0,
            'failed': 0,
            'categories': {}
        }

        for i, article_path in enumerate(articles, 1):
            print(f"\n[{i}/{len(articles)}] 处理: {article_path.name[:50]}...")

            article = self.parse_article(article_path)
            if article:
                # 检查重复
                if self.is_duplicate(article['title'], article['source']):
                    print(f"  ⏭️  已存在，跳过")
                    stats['duplicate'] += 1
                    continue

                try:
                    saved_path = self.save_to_knowledge_base(article)
                    print(f"  ✅ 已保存到: {saved_path.relative_to(self.knowledge_base)}")

                    # 添加到已存在集合中
                    self.existing_articles.add(article['title'])
                    self.existing_articles.add(article['source'])

                    stats['success'] += 1
                    category = article['category']
                    stats['categories'][category] = stats['categories'].get(category, 0) + 1
                except Exception as e:
                    print(f"  ❌ 保存失败: {e}")
                    stats['failed'] += 1
            else:
                stats['failed'] += 1

        # 显示统计
        print(f"\n{'='*60}")
        print(f"📊 导入完成！")
        print(f"{'='*60}")
        print(f"总数: {stats['total']}")
        print(f"成功: {stats['success']}")
        print(f"重复: {stats['duplicate']}")
        print(f"失败: {stats['failed']}")
        print(f"\n分类统计:")
        for category, count in sorted(stats['categories'].items(), key=lambda x: x[1], reverse=True):
            print(f"  - {category}: {count} 篇")

if __name__ == "__main__":
    importer = ArticleImporter()

    # 源目录
    # 源目录 - 导入最近7天的文章
    source_dirs = [
        "/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251224",
        "/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251225",
        "/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251227",
        "/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251228",
        "/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251229",
        "/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251230",
        "/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251231",
    ]

    # 执行导入
    importer.import_articles(source_dirs)