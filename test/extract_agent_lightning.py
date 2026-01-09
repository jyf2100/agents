#!/usr/bin/env python3
"""
Agent Lightning论文内容提取和分析工具
"""
import pdfplumber
import pandas as pd
import re
import json
from pathlib import Path
from typing import Dict, List, Any, Optional

class AgentLightningAnalyzer:
    """Agent Lightning论文分析器"""

    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.content = {
            'title': '',
            'abstract': '',
            'sections': {},
            'figures': [],
            'tables': [],
            'technologies': [],
            'experiments': []
        }

    def extract_full_content(self) -> Dict[str, Any]:
        """提取PDF完整内容"""
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                print(f"PDF loaded successfully: {len(pdf.pages)} pages")

                # 提取所有文本
                full_text = ""
                for i, page in enumerate(pdf.pages):
                    page_text = page.extract_text()
                    if page_text:
                        full_text += f"\n\n--- Page {i+1} ---\n\n" + page_text

                # 解析各个部分
                self._parse_sections(full_text)
                self._extract_technologies(full_text)
                self._extract_experimental_results(full_text)

                return self.content

        except Exception as e:
            print(f"Error processing PDF: {e}")
            return {}

    def _parse_sections(self, text: str):
        """解析论文的各个部分"""
        # 提取标题
        title_match = re.search(r'^(.+?)\n\n', text, re.MULTILINE)
        if title_match:
            self.content['title'] = title_match.group(1).strip()

        # 提取摘要
        abstract_match = re.search(r'Abstract\s*\n\n(.+?)(?=\n\n[A-Z]|\n\n[1-9]|\Z)', text, re.DOTALL | re.IGNORECASE)
        if abstract_match:
            self.content['abstract'] = abstract_match.group(1).strip()

        # 提取各个章节
        sections = ['Introduction', 'Related Work', 'Methodology', 'Experiments', 'Results', 'Discussion', 'Conclusion', 'References']
        for section in sections:
            pattern = rf'{section}\s*\n\n(.+?)(?=\n\n[A-Z]|\n\n[1-9]|\Z)'
            match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
            if match:
                self.content['sections'][section.lower()] = match.group(1).strip()

    def _extract_technologies(self, text: str):
        """提取关键技术和创新点"""
        # 查找技术术语和概念
        tech_patterns = [
            r'([A-Z][a-z]+(?:[A-Z][a-z]+)*)',  # 驼峰命名的技术术语
            r'([A-Z]{2,})',  # 全大写缩写
            r'(\w+ fingerprint)',  # fingerprint相关技术
            r'(\w+ framework)',  # 框架相关
            r'(reinforcement learning)',
            r'(PPO|DQN|A3C|DDPG)',
            r'(agent|Agent)'
        ]

        technologies = set()
        for pattern in tech_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            technologies.update(matches)

        self.content['technologies'] = sorted(list(technologies))

    def _extract_experimental_results(self, text: str):
        """提取实验结果和性能数据"""
        # 查找数据表格
        table_patterns = [
            r'(\d+\.\d+)%',  # 百分比数据
            r'(\d+\.\d+)x',  # 倍数提升
            r'(\d+(?:,\d{3})*)',  # 大数字
        ]

        results = []
        for pattern in table_patterns:
            matches = re.findall(pattern, text)
            results.extend(matches)

        self.content['experiments'] = results

def analyze_agent_lightning():
    """分析Agent Lightning论文"""
    pdf_path = "/mnt/disk01/workspaces/worksummary/agents/lunwen/2508.03680v1.pdf"

    if not Path(pdf_path).exists():
        print(f"PDF not found at: {pdf_path}")
        return None

    analyzer = AgentLightningAnalyzer(pdf_path)
    content = analyzer.extract_full_content()

    return content

if __name__ == "__main__":
    result = analyze_agent_lightning()
    if result:
        print("Analysis completed successfully!")
        print(f"Title: {result.get('title', 'N/A')}")
        print(f"Technologies found: {len(result.get('technologies', []))}")
        print(f"Sections: {list(result.get('sections', {}).keys())}")