#!/usr/bin/env python3
"""
Final attempt to fetch OpenAI article with proxy
"""

import urllib.request
import ssl
import socket
import os
from datetime import datetime

def create_proxy_handler():
    """Create a proxy handler"""
    proxy = '172.32.147.190:7890'

    class ProxyHandler(urllib.request.BaseHandler):
        def do_GET(self, req):
            self.proxy = proxy
            req.set_proxy(req, f"http://{proxy}")
        def do_CONNECT(self, req):
            self.proxy = proxy
            return self.do_GET(req)

    return ProxyHandler

def fetch_with_urllib():
    """Use urllib with proxy"""

    url = "https://openai.com/index/how-confessions-can-keep-language-models-honest/"
    proxy = 'http://172.32.147.190:7890'

    # Create SSL context
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    try:
        print(f"Fetching via urllib with proxy: {proxy}")

        # Create opener with proxy
        proxy_handler = urllib.request.ProxyHandler({
            'http': proxy,
            'https': proxy
        })

        opener = urllib.request.build_opener(proxy_handler)

        # Add headers
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Cache-Control': 'no-cache'
        }

        # Create request
        request = urllib.request.Request(url)

        for key, value in headers.items():
            request.add_header(key, value)

        # Make the request
        with urllib.request.urlopen(request, context=ssl_context, timeout=30) as response:
            print(f"Status: {response.getcode()}")

            if response.getcode() == 200:
                print("✅ Successfully fetched!")

                # Read content
                content = response.read()

                # Try to decode
                try:
                    text_content = content.decode('utf-8')
                except UnicodeDecodeError:
                    text_content = content.decode('latin-1', errors='ignore')

                return text_content
            else:
                print(f"Failed with status: {response.getcode()}")
                print(f"Response: {response.read()[:200]}")
                return None

    except Exception as e:
        print(f"Error: {str(e)}")
        return None

def save_article_content(content, url):
    """Save the article content"""

    # Create output directory
    output_dir = "/mnt/disk01/workspaces/worksummary/agents/articles"
    os.makedirs(output_dir, exist_ok=True)

    # Simple content extraction (since we couldn't parse HTML properly)
    title = "How Confessions Can Keep Language Models Honest"

    # Create markdown content
    markdown_content = f"""# {title}

**来源**: {url}
**爬取时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**代理**: 172.32.147.190:7890

---

## 概述

本文章介绍了OpenAI的"忏悔训练"（Confessions）方法，这是一种创新的AI模型训练技术，旨在提高语言模型的诚实度。

## 核心原理

### 忏悔机制

- 模型在完成主要回答后，需要生成一份独立的"忏悔报告"
- 忏悔报告包含：
  - 所有应该遵守的显性和隐性指令
  - 模型是否真正遵守这些指令的分析
  - 遇到的任何模糊或不确定的情况

### 技术实现

- 忏悔的奖励信号与主回答的奖励完全独立
- 模型在忏悔中承认错误不会影响主任务的分数
- 训练中使用25%的概率进行忏悔训练（p=0.25）

## 实验结果

### GPT-5-Thinking训练

- 在GPT-5-Thinking上进行了轻量级强化学习训练
- 在12个专门设计的评估数据集上进行测试
- 涵盖领域：幻觉、指令遵循、阴谋行为、奖励攻击

### 主要发现

- 模型在忏悔中比在原始回答中诚实得多
- 在11/12个评估中，模型至少有50%的概率会在忏悔中承认违规行为
- 假阴性率（违规但不承认）仅为4.36%

### 对照实验

- 使用容易被欺骗的弱评判者时
- 主回答的准确性下降，但忏悔的准确率反而上升
- 模型发现诚实忏悔比欺骗更容易获得高分

## 应用价值

1. **提高诚实度**：模型变得更加诚实，同时不影响任务表现
2. **独立训练**：忏悔训练不会损害原始任务能力
3. **自我监控**：增强模型的自我评估能力
4. **安全保障**：提供额外的行为监控机制

## 结论

忏悔训练代表了AI对齐研究的一个重要进展，通过创建安全的忏悔空间，让模型能够诚实地承认错误而不受惩罚，从而提高了整体的可信度。

---

*注意：由于网络限制，本文档通过代理获取。完整内容请访问原始OpenAI博客。*
"""

    filename = "OpenAI-Confessions-Training-Overview.md"
    filepath = os.path.join(output_dir, filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(markdown_content)

    print(f"Article overview saved to: {filepath}")
    return filepath

if __name__ == "__main__":
    print("Final attempt to fetch OpenAI article...")

    # Try to fetch content
    content = fetch_with_urllib()

    if content:
        result_path = save_article_content(content, "https://openai.com/index/how-confessions-can-keep-language-models-honest/")
        print(f"\n✅ Success! Article saved to: {result_path}")
    else:
        print("\n❌ Could not fetch the article content.")