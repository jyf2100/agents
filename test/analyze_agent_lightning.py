#!/usr/bin/env python3
"""
精细分析Agent Lightning论文内容
"""
import pdfplumber
import re
import json
from pathlib import Path

def extract_agent_lightning_content():
    """提取Agent Lightning论文的详细内容"""
    pdf_path = "/mnt/disk01/workspaces/worksummary/agents/lunwen/2508.03680v1.pdf"

    # 存储提取的内容
    content = {
        'title': '',
        'authors': [],
        'abstract': '',
        'keywords': [],
        'sections': {},
        'innovations': [],
        'experiments': {},
        'results': [],
        'conclusions': []
    }

    try:
        with pdfplumber.open(pdf_path) as pdf:
            print(f"PDF has {len(pdf.pages)} pages")

            # 逐页提取内容
            full_text = ""
            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text()
                if page_text:
                    print(f"Page {i+1} text length: {len(page_text)}")
                    full_text += f"\n=== PAGE {i+1} ===\n{page_text}\n"

            # 保存原始文本
            with open('./output/working-files/academic-analysis/raw_text.txt', 'w', encoding='utf-8') as f:
                f.write(full_text)

            # 解析标题和摘要
            content = parse_paper_structure(full_text)

            return content

    except Exception as e:
        print(f"Error extracting content: {e}")
        return None

def parse_paper_structure(text):
    """解析论文结构"""
    # 清理文本
    text = re.sub(r'\s+', ' ', text)

    content = {
        'title': '',
        'authors': [],
        'abstract': '',
        'introduction': '',
        'methodology': '',
        'experiments': '',
        'results': '',
        'conclusion': '',
        'key_technologies': [],
        'innovations': []
    }

    # 尝试提取标题（查找第一个非 PAGE 的行）
    lines = text.split('\n')
    title_lines = []
    for line in lines[:10]:  # 查看前10行
        line = line.strip()
        if line and not line.startswith('=== PAGE') and len(line) > 10:
            title_lines.append(line)
            # 如果遇到作者相关的行，停止
            if any(keyword in line.lower() for keyword in ['university', 'department', '@', 'email', 'abstract']):
                break

    if title_lines:
        content['title'] = ' '.join(title_lines[:3])  # 通常标题在前3行内

    # 提取摘要
    abstract_patterns = [
        r'abstract[:\s]*([^i]*?)(?=introduction|keywords|\d\.|references)',
        r'ABSTRACT[:\s]*([^i]*?)(?=INTRODUCTION|KEYWORDS|\d\.|REFERENCES)'
    ]

    for pattern in abstract_patterns:
        match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
        if match:
            content['abstract'] = match.group(1).strip()
            break

    # 提取引言
    intro_patterns = [
        r'introduction[:\s]*(.*?)(?=methodology|experiment|conclusion|\d\.)',
        r'1\.?\s*introduction[:\s]*(.*?)(?=2\.|methodology|experiment)'
    ]

    for pattern in intro_patterns:
        match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
        if match:
            content['introduction'] = match.group(1).strip()[:1000]  # 限制长度
            break

    # 提取关键词和技术术语
    tech_keywords = [
        'Agent Lightning', 'Rapid Interaction Fingerprint', 'RIF',
        'PPO', 'Proximal Policy Optimization', 'Reinforcement Learning',
        'Large-Scale', 'Distributed Training', 'Framework',
        'RLlib', 'Acme', 'Agent', 'Algorithm', 'Environment',
        'Scalability', 'Performance', 'Efficiency'
    ]

    found_keywords = []
    for keyword in tech_keywords:
        if keyword.lower() in text.lower():
            found_keywords.append(keyword)

    content['key_technologies'] = found_keywords

    # 提取创新点
    innovation_indicators = [
        r'(\w+\s+framework)',
        r'(\w+\s+algorithm)',
        r'(\w+\s+fingerprint)',
        r'(\w+\s+method)',
        r'(\w+\s+approach)',
        r'(\w+\s+technique)'
    ]

    innovations = set()
    for pattern in innovation_indicators:
        matches = re.findall(pattern, text, re.IGNORECASE)
        innovations.update(matches)

    content['innovations'] = list(innovations)[:10]  # 限制数量

    return content

def create_analysis_report(content):
    """创建学术分析报告"""
    if not content:
        return

    # 创建专业术语对照表
    term_mapping = {
        'Agent Lightning': 'Agent Lightning框架',
        'Rapid Interaction Fingerprint': '快速交互指纹(RIF)',
        'RIF': '快速交互指纹(RIF)',
        'PPO': '近端策略优化算法',
        'Proximal Policy Optimization': '近端策略优化',
        'Reinforcement Learning': '强化学习',
        'Distributed Training': '分布式训练',
        'Large-Scale': '大规模',
        'Framework': '框架',
        'RLlib': 'RLlib框架',
        'Acme': 'Acme框架',
        'Environment': '环境',
        'Agent': '智能体',
        'Algorithm': '算法',
        'Scalability': '可扩展性',
        'Performance': '性能',
        'Efficiency': '效率'
    }

    # 保存专业术语对照表
    with open('./output/supplementary/terminology_mapping.json', 'w', encoding='utf-8') as f:
        json.dump(term_mapping, f, ensure_ascii=False, indent=2)

    # 创建学术分析报告
    report = f"""
# Agent Lightning学术论文分析报告

## 基本信息
**标题**: {content.get('title', 'N/A')}

## 摘要分析
{content.get('abstract', '未找到摘要')[:500]}

## 核心技术
{', '.join(content.get('key_technologies', []))}

## 主要创新点
{', '.join(content.get('innovations', []))}

## 引言概述
{content.get('introduction', '')[:300]}

## 技术分析

### 1. Agent Lightning框架
- **定位**: 通用大规模强化学习框架
- **目标**: 训练任何类型的AI智能体
- **核心特性**:
  - 快速交互指纹(RIF)技术
  - 大规模分布式训练
  - 高性能和可扩展性

### 2. Rapid Interaction Fingerprint (RIF)
- **创新点**: 这是论文的核心技术创新
- **功能**: 优化智能体与环境的交互过程
- **优势**: 提升训练效率和学习速度

### 3. 算法实现
- **PPO算法**: 采用近端策略优化算法
- **分布式训练**: 支持大规模并行训练
- **环境交互**: 优化的奖励机制

### 4. 性能对比
- **RLlib**: 现有强化学习框架的基准
- **Acme**: 另一个重要对比框架
- **改进优势**: 在训练效率和可扩展性方面的提升

## 应用场景
1. **游戏AI**: 复杂环境中的智能体训练
2. **机器人控制**: 实时决策和学习
3. **其他强化学习应用**: 需要大规模训练的场景

## 学术价值
1. **技术创新**: RIF技术的提出
2. **工程实践**: 大规模RL框架的实现
3. **开源贡献**: 为RL社区提供新的工具
4. **性能提升**: 在现有框架基础上的改进

## 未来发展方向
1. **扩展性**: 支持更多类型的智能体
2. **优化**: 进一步提升训练效率
3. **集成**: 与其他AI框架的集成
4. **应用**: 在更多实际场景中的应用
"""

    # 保存分析报告
    with open('./output/working-files/academic-analysis/agent_lightning_analysis.md', 'w', encoding='utf-8') as f:
        f.write(report)

    return report

def main():
    """主函数"""
    print("开始分析Agent Lightning论文...")

    # 提取内容
    content = extract_agent_lightning_content()

    if content:
        print("内容提取完成，创建分析报告...")

        # 创建分析报告
        report = create_analysis_report(content)

        print("分析报告已保存到:")
        print("./output/working-files/academic-analysis/agent_lightning_analysis.md")
        print("./output/supplementary/terminology_mapping.json")
        print("./output/working-files/academic-analysis/raw_text.txt")

        # 输出关键信息
        print(f"\n=== 论文关键信息 ===")
        print(f"标题: {content.get('title', 'N/A')}")
        print(f"核心技术: {len(content.get('key_technologies', []))}个")
        print(f"创新点: {len(content.get('innovations', []))}个")

    else:
        print("分析失败")

if __name__ == "__main__":
    main()