# AI Clone Commands

## ai-clone: 记忆和查询功能

### 用法
```
/ai-clone [command] [options]
```

### 命令列表

#### 记忆命令
```
/ai-clone remember [type]
```
记录你的经验、决策或思考。

**支持的类型：**
- `decision` - 技术决策
- `principle` - 管理原则
- `experience` - 经验总结
- `pattern` - 设计模式
- `thought` - 日常思考

**示例：**
```
/ai-clone remember decision
关于微服务架构，我们决定采用渐进式迁移而非一次性重构，原因包括...
```

#### 查询命令
```
/ai-clone query "[关键词]"
```
搜索你的知识库。

**示例：**
```
/ai-clone query "微服务"
/ai-clone query "团队管理"
/ai-clone query "技术选型"
```

#### 回顾命令
```
/ai-clone review [type] [period]
```
回顾特定类型的记录。

**示例：**
```
/ai-clone review decisions last-week
/ai-clone review principles all
/ai-clone review experiences recent
```

#### 总结命令
```
/ai-clone summarize [topic]
```
基于你的知识库生成总结。

**示例：**
```
/ai-clone summarize "架构决策模式"
/ai-clone summarize "团队管理方法"
```

#### 导出命令
```
/ai-clone export [format] [topic]
```
导出知识库内容。

**格式选项：**
- `markdown` - Markdown文档
- `json` - JSON数据
- `docx` - Word文档

**示例：**
```
/ai-clone export markdown "技术决策"
/ai-clone export json all
```

### 使用场景

1. **即时记录**
   - 开会时记录决策
   - 思考时捕捉灵感
   - 复盘时总结经验

2. **快速查询**
   - 遇到类似问题时参考
   - 给团队提供建议
   - 准备方案时查找依据

3. **知识传承**
   - 培训新人
   - 编写文档
   - 分享经验

### 注意事项

- 记录时尽量包含背景、决策、理由和结果
- 使用关键词便于后续搜索
- 定期回顾和整理知识库
- 保持记录的真实性和时效性