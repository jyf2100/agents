#!/usr/bin/env python3
"""
AI Clone 微信文章知识管理器
支持 AI 智能分类的文章导入和管理
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import re


class WechatKnowledgeManager:
    def __init__(self, base_path: str = "~/.ai-clone"):
        self.base_path = Path(base_path).expanduser()
        self.knowledge_path = self.base_path / "knowledge" / "wechat_articles"
        self.knowledge_path.mkdir(parents=True, exist_ok=True)

    def import_directory(self, articles_dir: str, ai_categorize: bool = True):
        """
        导入指定目录下的所有文章

        Args:
            articles_dir: 文章目录路径
            ai_categorize: 是否使用 AI 智能分类（需要由 Claude 调用）
        """
        articles_path = Path(articles_dir)
        if not articles_path.exists():
            return f"错误：目录不存在 - {articles_dir}"

        # 提取日期（如果目录名包含日期）
        date_match = re.search(r'(\d{8})', str(articles_path))
        date_str = date_match.group(1) if date_match else datetime.now().strftime('%Y%m%d')
        date_formatted = f"{date_str[:4]}-{date_str[4:6]}-{date_str[6:8]}"

        # 创建日期目录
        date_dir = self.knowledge_path / date_formatted
        date_dir.mkdir(exist_ok=True)

        imported_count = 0
        skipped_count = 0
        articles_data = []

        # 遍历所有子目录
        for article_dir in articles_path.iterdir():
            if not article_dir.is_dir():
                continue

            md_file = None
            metadata_file = None

            for file in article_dir.iterdir():
                if file.suffix == '.md':
                    md_file = file
                elif file.name == 'metadata.json':
                    metadata_file = file

            if not md_file or not metadata_file:
                skipped_count += 1
                continue

            # 读取 metadata
            with open(metadata_file, 'r', encoding='utf-8') as f:
                metadata = json.load(f)

            # 读取内容
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()

            # 创建文章数据
            article_data = {
                "id": datetime.now().strftime('%Y%m%d%H%M%S') + f"_{imported_count}",
                "title": metadata.get('title', article_dir.name),
                "url": metadata.get('url', ''),
                "content": content,
                "metadata": metadata,
                "timestamp": datetime.now().isoformat()
            }
            articles_data.append(article_data)

            imported_count += 1

        # 保存未分类的文章（等待 AI 分类）
        if ai_categorize:
            # 保存到待分类文件，等待 Claude 处理
            pending_file = date_dir / '_pending_categorization.json'
            with open(pending_file, 'w', encoding='utf-8') as f:
                json.dump({
                    'date': date_formatted,
                    'total': len(articles_data),
                    'articles': articles_data
                }, f, ensure_ascii=False, indent=2)

            return {
                'status': 'pending_categorization',
                'date': date_formatted,
                'total': len(articles_data),
                'message': f'已导入 {len(articles_data)} 篇文章，等待 AI 分类...',
                'pending_file': str(pending_file)
            }
        else:
            # 不分类，直接保存到 uncategorized
            return self._save_articles(date_dir, articles_data, 'uncategorized')

    def categorize_articles(self, date_str: str, category_mapping: Dict[str, str]):
        """
        根据提供的分类映射整理文章

        Args:
            date_str: 日期 (如 "2025-12-23")
            category_mapping: {article_title: category} 的映射
        """
        date_dir = self.knowledge_path / date_str
        pending_file = date_dir / '_pending_categorization.json'

        if not pending_file.exists():
            return f"错误：没有找到待分类的文章 - {date_str}"

        with open(pending_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 按分类整理文章
        categorized = {}
        for article in data['articles']:
            title = article['title']
            category = category_mapping.get(title, 'other')
            if category not in categorized:
                categorized[category] = []
            categorized[category].append(article)

        # 创建分类目录并保存
        for category, articles in categorized.items():
            cat_dir = date_dir / category
            cat_dir.mkdir(exist_ok=True)

            for article in articles:
                file_path = cat_dir / f"{article['id']}.json"
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(article, f, ensure_ascii=False, indent=2)

        # 删除待分类文件
        pending_file.unlink()

        # 生成索引
        self._generate_index(date_dir, categorized)

        return f"分类完成！共 {len(categorized)} 个分类"

    def _save_articles(self, date_dir: Path, articles: List[Dict], category: str):
        """保存文章到指定分类"""
        cat_dir = date_dir / category
        cat_dir.mkdir(exist_ok=True)

        for article in articles:
            file_path = cat_dir / f"{article['id']}.json"
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(article, f, ensure_ascii=False, indent=2)

        return f"已保存 {len(articles)} 篇文章到 {category}/"

    def _generate_index(self, date_dir: Path, categorized: Dict[str, List[Dict]]):
        """生成索引文件"""
        index = {
            'date': date_dir.name,
            'total': sum(len(articles) for articles in categorized.values()),
            'categories': {}
        }

        for category, articles in categorized.items():
            index['categories'][category] = {
                'name': category,
                'count': len(articles),
                'articles': [{'title': a['title'], 'url': a.get('url', '')} for a in articles]
            }

        with open(date_dir / 'index.json', 'w', encoding='utf-8') as f:
            json.dump(index, f, ensure_ascii=False, indent=2)

    def query(self, keyword: str, date: str = None):
        """查询文章"""
        if date:
            search_dir = self.knowledge_path / date
        else:
            search_dir = self.knowledge_path

        results = []
        for file in search_dir.rglob('*.json'):
            if file.name == 'index.json' or file.name.startswith('_'):
                continue

            try:
                with open(file, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                if keyword.lower() in data.get('title', '').lower() or keyword.lower() in data.get('content', '').lower():
                    results.append(data)
            except:
                pass

        return results

    def list_articles(self, date: str = None):
        """列出文章"""
        if date:
            index_file = self.knowledge_path / date / 'index.json'
            if index_file.exists():
                with open(index_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        else:
            # 列出所有日期
            dates = [d.name for d in self.knowledge_path.iterdir() if d.is_dir() and not d.name.startswith('_')]
            return {'dates': sorted(dates, reverse=True)}


# 命令行接口
def main():
    import sys

    manager = WechatKnowledgeManager()

    if len(sys.argv) < 2:
        print("用法:")
        print("  python wechat_knowledge_manager.py import <目录> [--no-ai]")
        print("  python wechat_knowledge_manager.py query <关键词> [日期]")
        print("  python wechat_knowledge_manager.py list [日期]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "import":
        if len(sys.argv) < 3:
            print("请指定目录路径")
            sys.exit(1)

        ai_categorize = "--no-ai" not in sys.argv
        result = manager.import_directory(sys.argv[2], ai_categorize)
        print(json.dumps(result, ensure_ascii=False, indent=2) if isinstance(result, dict) else result)

    elif command == "query":
        if len(sys.argv) < 3:
            print("请指定搜索关键词")
            sys.exit(1)

        date = sys.argv[3] if len(sys.argv) > 3 else None
        results = manager.query(sys.argv[2], date)
        print(f"找到 {len(results)} 篇相关文章")
        for r in results[:10]:
            print(f"- {r['title']}")

    elif command == "list":
        date = sys.argv[2] if len(sys.argv) > 2 else None
        result = manager.list_articles(date)
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
