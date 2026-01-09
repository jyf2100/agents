# 微信文章 AI 智能分类工作流

## 工作流概述

将微信文章导入 AI 分身知识库，并使用 Claude 进行智能分类。

---

## 步骤 1: 导入文章

首先调用导入工具，扫描文章目录：

```bash
python3 ~/.claude/skills/ai-clone/resources/tools/wechat_knowledge_manager.py import /path/to/articles
```

这会创建一个 `_pending_categorization.json` 文件，包含所有待分类的文章。

---

## 步骤 2: AI 分析并分类

让 Claude 读取待分类文件，分析每篇文章的内容并确定分类：

**提示词模板：**
```
请分析以下微信文章，为每篇文章确定最合适的分类名称。

要求：
1. 基于文章标题和内容确定分类
2. 分类名称要简洁明了（2-6个字）
3. 相似主题的文章归为同一分类
4. 不要限定固定分类，根据实际内容创建

输出格式（JSON）：
{
  "文章标题1": "分类名称",
  "文章标题2": "分类名称",
  ...
}

待分类文章：
{读取 _pending_categorization.json 的内容}
```

---

## 步骤 3: 执行分类

使用 Claude 返回的分类映射，调用分类工具：

```python
from wechat_knowledge_manager import WechatKnowledgeManager

manager = WechatKnowledgeManager()

category_mapping = {
    "GLM4.7发布，较上一代提升明显！": "大模型",
    "如何让Claude Code协同群殴一个项目？": "开发工具",
    # ... 其他文章
}

result = manager.categorize_articles("2025-12-23", category_mapping)
```

---

## 步骤 4: 生成总结

分类完成后，让 Claude 生成该日期的文章总结：

**提示词模板：**
```
请为 {日期} 的 {数量} 篇技术文章生成总结报告。

文章列表：
{列出所有文章}

要求：
1. 按分类组织
2. 提取每篇文章的核心观点
3. 总结行业趋势和技术亮点
4. 适合技术人员快速阅读
```

---

## 完整示例

```python
# 1. 导入
manager = WechatKnowledgeManager()
result = manager.import_directory('/path/to/articles')

# 2. 让 Claude 分析分类（在 Claude Code 中完成）

# 3. 执行分类
manager.categorize_articles("2025-12-23", category_mapping)

# 4. 生成总结（让 Claude 完成）
```

---

## 目录结构

```
~/.ai-clone/knowledge/wechat_articles/
├── 2025-12-23/
│   ├── 大模型/              # AI 识别的分类
│   │   ├── article1.json
│   │   └── article2.json
│   ├── 开发工具/
│   ├── 行业趋势/
│   └── index.json
└── 2025-12-24/
    └── ...
```

---

## 常用命令

```bash
# 导入文章
python3 ~/.claude/skills/ai-clone/resources/tools/wechat_knowledge_manager.py import /path/to/dir

# 查询文章
python3 ~/.claude/skills/ai-clone/resources/tools/wechat_knowledge_manager.py query "GLM"

# 列出文章
python3 ~/.claude/skills/ai-clone/resources/tools/wechat_knowledge_manager.py list 2025-12-23
```
