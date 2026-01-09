# AI分身快速参考

## 🎯 已完成部署 ✅

你的AI分身已经成功部署并可以使用！

## 🚀 立即使用

### 方式1：在Claude Code中直接使用（推荐）

```bash
# 启动Claude Code
claude

# 使用命令
/ai-clone remember decision    # 记录决策
/ai-clone query "关键词"       # 查询知识
/ai-clone review decisions     # 回顾决策
/ai-clone summarize "主题"     # 总结主题
```

### 方式2：使用快捷命令

```bash
# 重新加载shell（首次使用）
source ~/.bashrc

# 启动AI分身
ai-clone

# 或者使用特定命令
ai-clone-remember    # 记录经验
ai-clone-query       # 查询知识
```

## 💡 使用场景

### 1. 技术评估
```
帮我评估这个架构方案：
- 使用微服务架构
- 每个服务独立数据库
- 使用消息队列通信
```

### 2. 决策支持
```
面临技术选型：
A. React + TypeScript
B. Vue 3 + TypeScript
考虑因素：团队能力、项目复杂度、长期维护
```

### 3. 记录经验
```
/ai-clone remember experience
标题：解决高并发问题
情况：QPS突然增长10倍
措施：增加缓存、优化数据库、使用队列
结果：系统稳定，响应时间降低50%
```

## 📚 知识类型

- **decision** - 技术决策和选择
- **principle** - 管理原则和方法
- **experience** - 项目经验和教训
- **pattern** - 设计模式和最佳实践
- **thought** - 日常思考和感悟

## 🔧 配置位置

- **配置文件**: `~/.ai-clone/config.json`
- **知识库**: `~/.ai-clone/knowledge/`
- **会话记录**: `~/.ai-clone/sessions/`

## 📈 进阶技巧

1. **持续记录** - 每天花5分钟记录重要经验
2. **定期回顾** - 每周回顾积累的知识
3. **结构化输入** - 使用标题、背景、决策、结果的格式
4. **关键词标记** - 便于后续搜索和检索

## 🆘 故障排除

如果遇到问题：
1. 确保已运行 `source ~/.bashrc`
2. 检查Claude CLI是否正常工作
3. 查看 `~/.ai-clone/` 目录权限
4. 重新运行部署脚本：`./deploy-ai-clone.sh`

---

**你的AI分身已经准备就绪，开始记录和分享你的智慧吧！** 🎉