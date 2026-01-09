#!/usr/bin/env python3
"""
AI Clone Knowledge Manager
知识库管理工具，集成在Claude Code中
"""

import json
import os
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import re

class KnowledgeManager:
    def __init__(self, base_path: str = "~/.ai-clone"):
        self.base_path = Path(base_path).expanduser()
        self.knowledge_path = self.base_path / "knowledge"
        self.ensure_directories()

    def ensure_directories(self):
        """确保目录存在"""
        self.base_path.mkdir(exist_ok=True)
        (self.base_path / "sessions").mkdir(exist_ok=True)

        categories = ['decisions', 'principles', 'experiences', 'patterns', 'thoughts', 'articles']
        for cat in categories:
            (self.knowledge_path / cat).mkdir(parents=True, exist_ok=True)

        # 加载已存在的文章标题，用于去重
        self.existing_articles = self._load_existing_titles()

    def _load_existing_titles(self) -> set:
        """加载已存在的文章标题"""
        existing = set()
        for category in ['decisions', 'principles', 'experiences', 'patterns', 'thoughts', 'articles']:
            cat_path = self.knowledge_path / category
            if cat_path.exists():
                for file in cat_path.glob('*.json'):
                    try:
                        with open(file, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                            if 'parsed' in data and 'title' in data['parsed']:
                                existing.add(data['parsed']['title'])
                            if 'source' in data:
                                existing.add(data['source'])
                    except:
                        pass
        return existing

    def remember(self, knowledge_type: str, content: str, metadata: Dict = None):
        """记录知识"""
        if knowledge_type not in ['decision', 'principle', 'experience', 'pattern', 'thought']:
            raise ValueError(f"Invalid type: {knowledge_type}")

        # 解析内容
        parsed = self.parse_content(content, knowledge_type)

        # 创建知识条目
        entry = {
            "id": datetime.now().strftime('%Y%m%d_%H%M%S'),
            "type": knowledge_type,
            "content": content,
            "parsed": parsed,
            "metadata": metadata or {},
            "timestamp": datetime.now().isoformat()
        }

        # 保存到文件
        filename = f"{entry['id']}.json"
        filepath = self.knowledge_path / f"{knowledge_type}s" / filename

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(entry, f, ensure_ascii=False, indent=2)

        return f"✅ 已保存{knowledge_type}: {parsed.get('title', 'Untitled')}"

    def parse_content(self, content: str, knowledge_type: str) -> Dict:
        """解析内容，提取结构化信息"""
        parsed = {"raw": content}

        if knowledge_type == "decision":
            # 尝试提取决策要素
            parsed.update({
                "title": self.extract_title(content),
                "background": self.extract_section(content, ["背景", "情况", "context"]),
                "options": self.extract_options(content),
                "decision": self.extract_decision(content),
                "rationale": self.extract_section(content, ["理由", "原因", "考虑", "rationale"]),
                "outcome": self.extract_section(content, ["结果", "效果", "outcome"])
            })

        elif knowledge_type == "principle":
            parsed.update({
                "title": self.extract_title(content),
                "principle": self.extract_principle(content),
                "description": self.extract_section(content, ["描述", "说明", "description"]),
                "examples": self.extract_section(content, ["例子", "示例", "example"])
            })

        elif knowledge_type == "experience":
            parsed.update({
                "title": self.extract_title(content),
                "situation": self.extract_section(content, ["情况", "背景", "situation"]),
                "action": self.extract_section(content, ["行动", "措施", "action"]),
                "result": self.extract_section(content, ["结果", "效果", "result"]),
                "lesson": self.extract_section(content, ["教训", "收获", "lesson"])
            })

        return parsed

    def extract_title(self, content: str) -> str:
        """提取标题"""
        lines = content.split('\n')
        for line in lines[:3]:  # 检查前3行
            line = line.strip()
            if line and not line.startswith('#'):
                # 如果是一行简短的文本，可能是标题
                if len(line) < 100 and '?' not in line and '。' not in line:
                    return line
        return "Untitled"

    def extract_section(self, content: str, keywords: List[str]) -> Optional[str]:
        """根据关键词提取段落"""
        for keyword in keywords:
            # 查找包含关键词的行
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if keyword in line:
                    # 返回该行的剩余内容或下一行
                    if ':' in line:
                        return line.split(':', 1)[1].strip()
                    elif i + 1 < len(lines):
                        return lines[i + 1].strip()
        return None

    def extract_options(self, content: str) -> List[str]:
        """提取选项"""
        options = []
        # 查找"A、B、C"或"1. 2. 3."等格式
        patterns = [
            r'([选项ABCDabcd])[、.]\s*([^。.\n]{10,})',
            r'(\d+)\.\s*([^。.\n]{10,})',
            r'方案[一二三四]：([^。\n]{10,})'
        ]

        for pattern in patterns:
            matches = re.findall(pattern, content)
            for match in matches:
                if isinstance(match, tuple):
                    options.append(match[1].strip())
                else:
                    options.append(match.strip())

        return options[:5]  # 最多返回5个选项

    def extract_decision(self, content: str) -> Optional[str]:
        """提取决策"""
        decision_keywords = ["决定", "选择", "确定", "采用", "使用", "最终"]
        lines = content.split('\n')
        for line in lines:
            for keyword in decision_keywords:
                if keyword in line:
                    # 提取包含决策的句子
                    return line.strip()
        return None

    def extract_principle(self, content: str) -> Optional[str]:
        """提取原则"""
        # 查找简短的原则性表述
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if len(line) < 50 and ('要' in line or '应该' in line or '必须' in line):
                return line
        return self.extract_title(content)

    def query(self, keyword: str, limit: int = 10) -> List[Dict]:
        """查询知识库"""
        results = []

        # 遍历所有类别
        for category in ['decisions', 'principles', 'experiences', 'patterns', 'thoughts']:
            cat_path = self.knowledge_path / category
            if not cat_path.exists():
                continue

            for file in cat_path.glob('*.json'):
                try:
                    with open(file, 'r', encoding='utf-8') as f:
                        entry = json.load(f)

                    # 检查是否匹配
                    if self.matches_keyword(entry, keyword):
                        results.append(entry)

                except:
                    pass

        # 按时间排序，最新的在前
        results.sort(key=lambda x: x['timestamp'], reverse=True)

        return results[:limit]

    def matches_keyword(self, entry: Dict, keyword: str) -> bool:
        """检查条目是否匹配关键词"""
        keyword_lower = keyword.lower()

        # 搜索内容
        if keyword_lower in entry['content'].lower():
            return True

        # 搜索解析后的内容
        parsed = entry.get('parsed', {})
        for key, value in parsed.items():
            if isinstance(value, str) and keyword_lower in value.lower():
                return True
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, str) and keyword_lower in item.lower():
                        return True

        return False

    def review(self, knowledge_type: str, period: str = "all") -> List[Dict]:
        """回顾特定类型的知识"""
        if knowledge_type == 'all':
            types = ['decisions', 'principles', 'experiences', 'patterns', 'thoughts']
        else:
            types = [f"{knowledge_type}s"]

        results = []
        now = datetime.now()

        for cat_type in types:
            cat_path = self.knowledge_path / cat_type
            if not cat_path.exists():
                continue

            for file in cat_path.glob('*.json'):
                try:
                    with open(file, 'r', encoding='utf-8') as f:
                        entry = json.load(f)

                    # 时间过滤
                    if period == "last-week":
                        entry_time = datetime.fromisoformat(entry['timestamp'])
                        if now - entry_time > timedelta(days=7):
                            continue
                    elif period == "last-month":
                        entry_time = datetime.fromisoformat(entry['timestamp'])
                        if now - entry_time > timedelta(days=30):
                            continue

                    results.append(entry)

                except:
                    pass

        return results

    def summarize(self, topic: str) -> str:
        """生成主题总结"""
        # 查询相关知识
        relevant = self.query(topic, limit=20)

        if not relevant:
            return f"没有找到关于'{topic}'的相关知识。"

        # 按类型分组
        by_type = {}
        for item in relevant:
            item_type = item['type']
            if item_type not in by_type:
                by_type[item_type] = []
            by_type[item_type].append(item)

        # 生成总结
        summary = f"# 关于'{topic}'的知识总结\n\n"

        for item_type, items in by_type.items():
            summary += f"## {item_type.title()}s ({len(items)}条)\n\n"

            for item in items[:5]:  # 每类最多显示5条
                parsed = item.get('parsed', {})
                title = parsed.get('title', 'Untitled')

                summary += f"### {title}\n"

                if item_type == 'decision':
                    if parsed.get('decision'):
                        summary += f"- 决策：{parsed['decision']}\n"
                    if parsed.get('rationale'):
                        summary += f"- 理由：{parsed['rationale']}\n"

                elif item_type == 'principle':
                    if parsed.get('principle'):
                        summary += f"- 原则：{parsed['principle']}\n"
                    if parsed.get('description'):
                        summary += f"- 说明：{parsed['description'][:100]}...\n"

                elif item_type == 'experience':
                    if parsed.get('lesson'):
                        summary += f"- 收获：{parsed['lesson']}\n"
                    if parsed.get('result'):
                        summary += f"- 结果：{parsed['result'][:100]}...\n"

                summary += f"- 时间：{item['timestamp'][:10]}\n\n"

        return summary

    def export(self, format: str, topic: str = "all") -> str:
        """导出知识库"""
        if topic == "all":
            # 获取所有知识
            all_items = []
            for category in ['decisions', 'principles', 'experiences', 'patterns', 'thoughts']:
                cat_path = self.knowledge_path / category
                if cat_path.exists():
                    for file in cat_path.glob('*.json'):
                        try:
                            with open(file, 'r', encoding='utf-8') as f:
                                item = json.load(f)
                                all_items.append(item)
                        except:
                            pass
        else:
            # 获取特定主题
            all_items = self.query(topic, limit=100)

        if format == "json":
            return json.dumps(all_items, ensure_ascii=False, indent=2)

        elif format == "markdown":
            return self.to_markdown(all_items)

        else:
            raise ValueError(f"Unsupported format: {format}")

    def to_markdown(self, items: List[Dict]) -> str:
        """转换为Markdown格式"""
        md = "# AI Clone 知识库导出\n\n"
        md += f"导出时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        md += f"条目总数：{len(items)}\n\n"

        # 按类型分组
        by_type = {}
        for item in items:
            item_type = item['type']
            if item_type not in by_type:
                by_type[item_type] = []
            by_type[item_type].append(item)

        for item_type in ['decision', 'principle', 'experience', 'pattern', 'thought']:
            if item_type not in by_type:
                continue

            md += f"## {item_type.title()}s\n\n"

            for item in by_type[item_type]:
                parsed = item.get('parsed', {})
                title = parsed.get('title', 'Untitled')

                md += f"### {title}\n\n"

                # 添加时间
                md += f"**时间：** {item['timestamp'][:10]}\n\n"

                # 添加原始内容
                md += "**内容：**\n"
                md += f"```\n{item['content']}\n```\n\n"

                md += "---\n\n"

        return md

    def import_articles(self, source_dirs: List[str], knowledge_type: str = "article"):
        """批量导入文章到知识库

        Args:
            source_dirs: 源目录列表
            knowledge_type: 知识类型 (article/pattern/experience等)
        """
        # 找到所有文章
        articles = []
        for source_dir in source_dirs:
            dir_path = Path(source_dir)
            if dir_path.exists():
                for md_file in dir_path.rglob("*.md"):
                    # 跳过metadata和索引文件
                    if "metadata" not in md_file.name and md_file.stat().st_size > 500:
                        articles.append(md_file)

        print(f"📄 找到 {len(articles)} 篇文章")

        # 统计
        stats = {'total': len(articles), 'success': 0, 'duplicate': 0, 'failed': 0}

        for i, article_path in enumerate(articles, 1):
            print(f"\n[{i}/{len(articles)}] {article_path.name[:60]}...")

            try:
                with open(article_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                # 提取标题
                title = self._extract_article_title(article_path, content)

                # 检查重复
                if title in self.existing_articles or str(article_path) in self.existing_articles:
                    print("  ⏭️  已存在，跳过")
                    stats['duplicate'] += 1
                    continue

                # 创建知识条目
                entry = {
                    "id": datetime.now().strftime('%Y%m%d_%H%M%S_%f')[-17:],
                    "type": knowledge_type,
                    "content": content[:5000],  # 保存前5000字符
                    "parsed": {
                        "title": title,
                        "source": str(article_path),
                        "summary": self._extract_summary(content)
                    },
                    "metadata": {"source_file": str(article_path)},
                    "timestamp": datetime.now().isoformat()
                }

                # 保存
                filename = f"{entry['id']}.json"
                filepath = self.knowledge_path / f"{knowledge_type}s" / filename

                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(entry, f, ensure_ascii=False, indent=2)

                print(f"  ✅ 已保存")
                stats['success'] += 1

                # 添加到已存在集合
                self.existing_articles.add(title)
                self.existing_articles.add(str(article_path))

            except Exception as e:
                print(f"  ❌ 失败: {e}")
                stats['failed'] += 1

        # 显示统计
        print(f"\n{'='*60}")
        print(f"📊 导入完成！")
        print(f"{'='*60}")
        print(f"总数: {stats['total']}")
        print(f"成功: {stats['success']}")
        print(f"重复: {stats['duplicate']}")
        print(f"失败: {stats['failed']}")

        return stats

    def _extract_article_title(self, file_path: Path, content: str) -> str:
        """从文章中提取标题"""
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

    def _extract_summary(self, content: str) -> str:
        """提取文章摘要"""
        lines = content.split('\n')
        summary_lines = []

        for line in lines[5:20]:
            line = line.strip()
            if line and not line.startswith('#') and not line.startswith('!') and len(line) > 10:
                summary_lines.append(line)
                if len(''.join(summary_lines)) > 200:
                    break

        return ''.join(summary_lines)[:300] or "暂无摘要"


# 创建全局实例
km = KnowledgeManager()

# 命令接口函数
def remember(knowledge_type: str, content: str, metadata: Dict = None):
    """记录知识的命令接口"""
    return km.remember(knowledge_type, content, metadata)

def query(keyword: str, limit: int = 10):
    """查询知识的命令接口"""
    results = km.query(keyword, limit)

    if not results:
        return f"没有找到包含'{keyword}'的知识。"

    output = f"找到 {len(results)} 条相关知识：\n\n"

    for i, item in enumerate(results, 1):
        parsed = item.get('parsed', {})
        title = parsed.get('title', 'Untitled')

        output += f"{i}. **{title}** ({item['type']})\n"

        # 显示摘要
        if item['type'] == 'decision' and parsed.get('decision'):
            output += f"   决策：{parsed['decision'][:50]}...\n"
        elif item['type'] == 'principle' and parsed.get('principle'):
            output += f"   原则：{parsed['principle'][:50]}...\n"

        output += f"   时间：{item['timestamp'][:10]}\n\n"

    return output

def review(knowledge_type: str, period: str = "all"):
    """回顾知识的命令接口"""
    results = km.review(knowledge_type, period)

    if not results:
        return f"没有找到{knowledge_type}类型的记录。"

    output = f"回顾 {knowledge_type} ({period})：\n\n"

    for item in results:
        parsed = item.get('parsed', {})
        title = parsed.get('title', 'Untitled')
        output += f"- {title} ({item['timestamp'][:10]})\n"

    return output

def summarize(topic: str):
    """总结知识的命令接口"""
    return km.summarize(topic)

def export(format: str, topic: str = "all"):
    """导出知识的命令接口"""
    content = km.export(format, topic)

    if format == "json":
        return "```json\n" + content + "\n```"
    else:
        return content

def import_articles_cmd(source_dirs: List[str], knowledge_type: str = "article"):
    """导入文章的命令接口"""
    return km.import_articles(source_dirs, knowledge_type)


# 当直接运行此脚本时，执行导入
if __name__ == "__main__":
    import sys

    # 源目录
    source_dirs = [
        "/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251223",
        "/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251224"
    ]

    print("🚀 开始批量导入文章到AI分身知识库...")

    # 执行导入
    km.import_articles(source_dirs, "article")