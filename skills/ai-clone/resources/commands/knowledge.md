# AI Clone 知识管理命令

## 命令列表

### `/wechat-import` - 导入微信文章
将指定目录的微信文章批量导入到 AI 分身知识库。

**用法：**
```
/wechat-import <目录路径>
```

**示例：**
```
/wechat-import /mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/20251223
```

**功能：**
- 自动扫描目录中的所有文章
- 提取 markdown 内容和 metadata.json
- **由 AI 分析标题和内容，自动识别分类**
- 生成分类索引文件

---

### `/wechat-query` - 查询微信文章
在已导入的微信文章中搜索关键词。

**用法：**
```
/wechat-query <关键词>
```

**示例：**
```
/wechat-query GLM
/wechat-query Agent评测
```

---

### `/wechat-summary` - 生成文章总结
按日期或分类生成文章总结。

**用法：**
```
/wechat-summary [日期|分类]
```

**示例：**
```
/wechat-summary 2025-12-23
/wechat-summary 大模型
```

---

### `/wechat-list` - 列出所有文章
显示已导入的文章列表，支持按分类筛选。

**用法：**
```
/wechat-list [分类]
```

**示例：**
```
/wechat-list
/wechat-list AI智能体
```

---

### `/wechat-categorize` - 重新分类文章
让 AI 重新分析并分类已有文章。

**用法：**
```
/wechat-categorize [日期]
```

---

## 知识库目录结构

```
~/.ai-clone/knowledge/wechat_articles/
├── 2025-12-23/
│   ├── [AI自动识别的分类]/
│   └── index.json
└── 2025-12-24/
    └── ...
```

**分类由 AI 根据文章内容自动生成，不限定固定类别**
