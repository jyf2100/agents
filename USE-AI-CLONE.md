# AI分身使用指南

## 🎯 重要说明

AI分身Skill已经成功部署，但使用方式与最初描述略有不同。以下是当前可用的使用方法：

## 方法1：在Claude Code中激活Skill（推荐）

```bash
# 1. 启动Claude Code
claude

# 2. 在交互模式中激活AI分身
/skill ai-clone

# 3. 现在你可以：
# - 直接对话，AI分身会基于设定的个性回答
# - 提问技术问题
# - 请求决策建议
# - 寻求管理经验

示例对话：
- "帮我评估这个微服务架构方案"
- "团队技术能力提升有什么建议？"
- "React和Vue选择哪个更好？"
- "帮我分析这个技术决策的风险"
```

## 方法2：使用系统提示（快速方式）

```bash
# 直接使用AI分身份份
claude --print --system-prompt '你是我的AI分身，一个经验丰富的技术领导者、管理者和创作者。你的沟通风格专业、简洁、有建设性，决策基于数据驱动，重视团队成长。' "你的问题"
```

## 方法3：创建启动脚本

我已经创建了一个便捷脚本：

```bash
# 使用启动脚本
~/.ai-clone/start.sh "帮我评估这个方案"
```

## 💡 实际使用示例

### 1. 技术咨询
```bash
# 启动Claude
claude

# 激活AI分身
/skill ai-clone

# 开始咨询
"我们的电商系统需要重构，目前是单体架构，日活100万，QPS 5000，应该如何设计新的架构？"
```

### 2. 决策支持
```bash
# 在激活AI分身后
"技术选型：GraphQL vs REST API，我们团队10人，项目周期3个月，该如何选择？"
```

### 3. 团队管理
```bash
# 在激活AI分身后
"团队成员技术参差不齐，有人只做CRUD，有人能做架构，如何提升整体水平？"
```

## 🔧 关于知识记录功能

AI分身的知识记录功能（/ai-clone remember等）是Skill的一部分，需要在激活后使用。如果slash命令不可见，可以：

1. **直接对话记录经验**：
   "请帮我记录：我们决定使用PostgreSQL作为主数据库，因为它的ACID特性、JSON支持和丰富的生态。"

2. **使用知识管理脚本**：
   ```python
   # 运行知识管理器
   python3 skills/ai-clone/resources/tools/knowledge_manager.py
   ```

## 📋 故障排除

如果看不到/skill命令：

1. 确保在正确的目录：
   ```bash
   cd /mnt/disk01/workspaces/worksummary/agents
   claude
   ```

2. 检查插件是否加载：
   ```bash
   claude plugin list
   ```

3. 直接使用系统提示作为替代方案（方法2）

## 🚀 开始使用

现在就开始你的第一次AI分身对话吧！

```bash
# 启动Claude Code
claude

# 激活AI分身
/skill ai-clone

# 开始对话
"你好，介绍一下你自己"
```

## 💭 后续优化

- 我们会持续改进AI分身的功能
- 根据使用反馈调整知识记录方式
- 优化交互体验

**记住：AI分身的核心价值在于它能基于你的经验和思维方式提供建议，而不仅仅是问答。**