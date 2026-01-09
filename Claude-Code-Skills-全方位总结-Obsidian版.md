---
title: Claude Code Skills 全方位总结
tags:
  - claude-code
  - skills
  - ai-coding
  - agent
  - knowledge-base
created: 2026-01-07
modified: 2026-01-07
status: complete
aliases:
  - Claude Skills 总结
  - Skills 全方位指南
cssclasses:
  - skills-guide
---

# Claude Code Skills 全方位总结

> [!info] 概述
> 本文档基于 2025年12月至2026年1月 的微信公众号文章系统总结而成，全面解析 Claude Code Skills 框架的核心原理、最佳实践和实战案例。

---

## 📑 目录

- [[#第一部分：Skills 核心概念]]
- [[#第二部分：技术原理深度解析]]
- [[#第三部分：渐进式披露架构]]
- [[#第四部分：Skills 开发方法论]]
- [[#第五部分：Skills 生态系统]]
- [[#第六部分：实战案例与效果]]
- [[#第七部分：Skills vs 其他方案]]
- [[#第八部分：未来展望]]

---

## 第一部分：Skills 核心概念

### 什么是 Claude Skills？

> [!quote] 核心定义
> **Claude Skills 是 Anthropic 推出的技能包系统，通过 prompt 注入让通用 AI 变成领域专家**

| 维度 | 说明 |
|------|------|
| **本质** | Markdown 文档 + 可选的 Python/Bash 脚本 |
| **核心价值** | 花 30 分钟教会 AI，省下一年 200 小时 |
| **工作原理** | 工作流程 → Skill 文档 → AI 学会 → 自动化完成 |

### 通用 AI vs 安装 Skills 的 AI

```mermaid
graph LR
    subgraph "通用 AI 助手"
    A1[像刚毕业的实习生]
    A2[什么都能做]
    A3[都需要从头教]
    end

    subgraph "安装 Skills 的 AI"
    B1[像 10 年经验的资深员工]
    B2[直接就能干活]
    B3[懂业务流程]
    end

    A2 --> B2
```

### Skills 的三个层次

> [!tip] Skill 层次结构
> 系统自带的 Skills → 第三方开发的 Skills → 自己构建的 Skills

这个逻辑和 [[Git]] 代码管理完全一致。

---

## 第二部分：技术原理深度解析

### Skills 内部工作机制（七步完整流程）

> [!example] 以"从 PDF 提取文字"为例

```mermaid
sequenceDiagram
    participant U as 用户
    participant CC as Claude Code
    participant C as Claude API
    participant S as Skill 文件

    U->>CC: 1. 发起请求
    CC->>S: 2. 扫描 skills 目录
    S-->>CC: 3. 返回 YAML 头部
    CC->>C: 4. 发送请求 + 描述
    C-->>CC: 5. 决定调用 Skill
    CC->>S: 6. 读取完整 SKILL.md
    CC->>C: 7. 发送增强请求
    C-->>U: 8. 返回结果
```

#### 第1步：Claude Code 启动

扫描目录：
- `~/.claude/skills/` - 个人 skills
- `.claude/skills/` - 项目 skills
- `plugins/*/skills/` - 插件 skills

找到 skill，读取 **SKILL.md 头部**：

```yaml
---
name: pdf
description: 从 PDF 提取文字和表格
allowed-tools: Bash(python:*), Read, Write
---
```

> [!warning] 注意
> 只读这几行！完整内容现在不读

#### 第2步：用户请求发送到 Claude

HTTP 请求中的 tools 参数：

```json
{
  "name": "Skill",
  "description": "可用的 skills:\n  \"pdf\": 从 PDF 提取文字和表格\n  \"excel\": 创建和编辑 Excel 文件"
}
```

⚡ **Token 消耗**：~50 tokens（只有描述）

#### 第3步：Claude 决定调用 Skill

Claude 的思考过程：
1. 用户说 "从 report.pdf 提取文字"
2. 关键词: PDF, 提取, 文字
3. 看看有什么工具...
4. "pdf": 从 PDF 提取文字和表格
5. **完美匹配！**
6. 调用 Skill 工具, `command="pdf"`

#### 第4步：执行 Skill 工具（按需加载）

✨ 现在才读取完整的 SKILL.md：

```markdown
# PDF 处理专家
你是一个 PDF 处理专家。

## 工作流程
### 步骤 1: 检查文件
使用 Read 工具检查 PDF 文件是否存在
### 步骤 2: 提取文字
运行脚本: python {baseDir}/scripts/extract.py
### 步骤 3: 读取结果
Read 工具读取 output.txt

基础目录: {baseDir}
```

#### 第5步：发送增强后的请求

```json
{
  "messages": [
    {"role": "user", "content": "帮我从 report.pdf 提取文字"},
    {"role": "assistant", "content": "[...调用Skill(pdf)...]"},
    {"role": "user", "content": "正在加载 pdf skill"},
    {"role": "user", "content": "你是 PDF 专家...(完整800行)", "isMeta": true},
    {"role": "user", "content": {
      "type": "command_permissions",
      "allowedTools": ["Bash(python:*)", "Read", "Write"]
    }}
  ]
}
```

⚡ **Token 消耗**：~2,000 tokens（完整 skill 内容）

#### 第6步：Claude 按照 skill 指令执行

Claude 开始工作：
- ✅ 第1个工具调用：Read 检查文件
- ✅ 第2个工具调用：Bash 运行脚本（不需要确认！）
- ✅ 第3个工具调用：Read 读取结果

#### 第7步：Claude 返回结果给用户

```text
> 帮我从 report.pdf 提取文字
正在加载 "pdf" skill
✓ 已从 report.pdf 提取文字

内容如下:
这是一份关于 2024 年度财务报告
总收入: 1000 万美元...
```

### 关键设计优势

| 特性 | 说明 | 价值 |
|------|------|------|
| **按需加载** | 启动时只读描述，激活时才读全文 | 节省 Token |
| **渐进式注入** | 完整内容仅在需要时注入上下文 | 高效利用 |
| **工具预批准** | allowed-tools 中的工具无需确认 | 流畅体验 |
| **统一格式** | 所有 Skill 都是 Markdown | 易分享 |

### Token 效率对比

处理 10 个 PDF 文件：

| 方案 | Token 消耗 | 说明 |
|------|-----------|------|
| **无 Skill** | 800 tokens | 10 × 80 tokens，每次重复指令 |
| **有 Skill** | 2,050 tokens | 启动 50 + 首次 2,000 + 后续 0 |

---

## 第三部分：渐进式披露架构

### 三层加载系统

> [!important] 重构前后对比
> 干掉90%的Skill文件后，token效率暴增4.8倍

```mermaid
graph TD
    subgraph "第一层：元数据（始终加载）"
    A1[YAML 头部]
    A2[约 100 字]
    A3[让 Claude 判断相关性]
    end

    subgraph "第二层：SKILL.md 入口（激活时加载）"
    B1[~200 行以内]
    B2[概述 + 快速入门 + 导航图]
    B3[仅引用，不包含内容]
    end

    subgraph "第三层：引用文件（按需加载）"
    C1[每段 200-300 行]
    C2[Claude 仅在需要时读取]
    C3[模块化，单一主题]
    end

    A3 --> B1
    B3 --> C1
```

### 重构案例：claude-code Skill

| 指标 | 重构前 | 重构后 | 改善 |
|------|--------|--------|------|
| **文件结构** | 单文件 870 行 | 181 行 + 13 个引用文件 | - |
| **Token 效率** | 基准 | **提升 4.8 倍** | 79% 减少 |
| **激活时间** | ~500ms | <100ms | 5倍提速 |
| **相关信息比例** | 10% | 90% | 9倍提升 |

### 200 行规则的重要性

> [!warning] 关键原则
> - 200 行规则很重要 - 它是快速导航和上下文泥潭之间的区别
> - 渐进式披露并非可选项 - 每个超过 200 行的Skill都应该被重构
> - 引用是第一等公民 - references/ 才是真正工作发生的地方，SKILL.md 只是地图

---

## 第四部分：Skills 开发方法论

### 六步框架

```mermaid
graph LR
    A[步骤1: 手动执行] --> B[步骤2: 分析与反馈]
    B --> C[步骤3: 系统化为技能]
    C --> D[步骤4: 训练新技能]
    D --> E[步骤5: 迭代优化]
    E --> F[步骤6: 推广落地]
```

#### 步骤 1：手动执行优先

> [!quote] 核心原则
> **"如果你不能手动完美地完成它，你就无法自动化它"**

✅ 行动清单：
- 亲自、完整地手动操作一遍
- 不要依赖想象，细节中藏魔鬼
- 详细记录输入内容和输出成果
- 特别留意容易卡顿、歧义或出错的地方

#### 步骤 2：分析与反馈

建立分析表格：

| 输入 | 输出 | 步骤 | 边界 |
|------|------|------|------|
| 什么参数？ | 什么结果？ | 哪些必要？ | 何时失败？ |
| 什么格式？ | 什么格式？ | 哪些可省？ | 什么错误？ |

#### 步骤 3：系统化为技能

**关键：模块化拆分**

```
大任务
    │
    ├─→ 拆分成小模块
    │     │
    │     └─→ 一个脚本只做一件事
    │
    └─→ 理清调用关系
          │
          └─→ 避免循环依赖
```

#### 步骤 4：训练新技能

**编写说明书教会 AI**

✅ 语气要求：
- 指令性强："当用户询问 X 时，使用此工具"

✅ 示例要求（至少 3 类）：
1. 正常情况：标准输入输出
2. 缺少参数：如何提示用户
3. 参数错误：如何处理错误

✅ 测试要求：
- 在沙箱环境模拟用户提问
- 检查 AI 是否正确识别意图
- 验证是否发起正确的函数调用

#### 步骤 5：迭代优化

**提升鲁棒性的循环**

```
测试 → 发现问题 → 修复 → 再测试
    ↑______________________│
```

关注点：
- 边界情况处理
- 错误恢复机制
- 用户体验优化

#### 步骤 6：推广落地

**个人技能 → 团队资产**

```
你的 Skill
    │
    ├─→ 文档化（写清楚使用说明）
    ├─→ 标准化（统一格式规范）
    └─→ 团队共享（让所有人都能用）
          │
          └─→ 沉淀为组织能力
```

### Skill 文档模板

```markdown
---
name: your-skill-name
description: 一句话描述，AI 用它来匹配你的意图
allowed-tools: Bash, Read, Write, WebSearch
---

# 技能名称

你是 [角色定义]，你的任务是 [具体任务]。

## 工作流程

当用户说 [触发词] 时：

### 步骤 1：[步骤名称]
- 具体操作 1
- 具体操作 2

### 步骤 2：[步骤名称]
- 具体操作 1
- 具体操作 2

## 示例对话

**用户**：示例输入
**AI**：示例输出

## 错误处理

如果 [错误情况]：
1. 处理方法
2. 备选方案
3. 用户提示

## 质量标准

- 输出格式：[具体要求]
- 内容质量：[具体标准]
```

---

## 第五部分：Skills 生态系统

### 从 MCP 到 Skill 的演进

```mermaid
graph LR
    subgraph "MCP 时代"
    A1[API 语义层]
    A2[实习生模式]
    A3[能跑腿，能打杂]
    end

    subgraph "Skill 时代"
    B1[动态代码生成]
    B2[专家模式]
    B3[现场造工具]
    end

    A2 --> B2
```

> [!tip] 颠覆性范式转换
> **动态代码生成驱动 Agent** - 不是调用工具，而是现场造工具

### Skill vs MCP

| 维度 | MCP | Skill |
|------|-----|-------|
| **定位** | 功能后置 | 功能前置 |
| **角色** | 远程调用客户端 | 完整执行者 |
| **能力** | 知道能做什么 | 知道怎么做 |
| **执行** | 外部服务 | AI 内部完成 |
| **反馈** | 单向调用 | 持续调整 |

### Skill 的三种自由度

```mermaid
graph TD
    subgraph "开阔地带 Open Field"
    A1[开放性任务]
    A2[指导性原则]
    A3[提示词级别]
    end

    subgraph "明确路径 Clear Path"
    B1[常规任务]
    B2[代码模板]
    B3[最佳实践参考]
    end

    subgraph "严格执行 Strict Execution"
    C1[高风险场景]
    C2[固定代码]
    C3[完全一致性]
    end
```

> [!info] 选择原则
> - 开放任务给原则
> - 常规任务给模板
> - 高风险任务给代码

### 跨平台支持

> [!success] Skill 成为通用标准
> - ChatGPT 已悄咪咪上线 Skills 支持
> - Codex CLI 正式支持完整 Skills 功能
> - **Skills 正在成为 Agent 的通用语言**

不需要复杂的 API，不用繁琐的 JSON schema，就是简单的自然语言文档加上代码片段。

---

## 第六部分：实战案例与效果

### 案例 1：代码审查助手

#### 创建步骤

1. **明确需求**：
   - 这个 Skill 要干啥？帮我审查 Pull Request 代码
   - 什么时候用？当我说 "Review 这个 PR" 的时候
   - 输出什么？结构化的审查报告

2. **编写 SKILL.md**：

```markdown
---
name: code-review-assistant
description: Code review assistant for analyzing Pull Requests and code snippets
allowed-tools: Bash, Read, Write
---

# 代码审查助手

## 审查维度

### 1. 代码规范
- 命名是否清晰
- 缩进和格式是否统一
- 注释是否必要且准确

### 2. 逻辑正确性
- 是否有明显的逻辑错误
- 边界条件是否处理
- 异常情况是否考虑

### 3. 性能考量
- 是否有 N+1 查询
- 循环嵌套是否可优化

### 4. 安全隐患
- SQL 注入风险
- XSS 攻击风险
- 敏感信息泄露

## 输出格式

### 审查概览
- **整体评价**: [通过/需要修改/严重问题]
- **主要关注点**: [一句话总结]

### 详细发现

#### 🔴 严重问题(必须修复)
[如果没有就写"无"]

#### 🟡 需要优化(建议修复)
[如果没有就写"无"]

#### 🟢 做得好的地方
[列举 1-2 个代码中值得学习的地方]
```

#### 实际效果

| 指标 | 使用前 | 使用后 | 提升 |
|------|--------|--------|------|
| 代码库全量审查时间 | 2天 | 3小时 | **节省 81%** |
| 单次 PR Review 时间 | 45分钟 | 15分钟 | **节省 67%** |
| 高复杂度文件发现率 | 靠经验 | 100%覆盖 | **完全覆盖** |
| 漏检低级错误率 | 15% | <5% | **降低 66%** |

### 案例 2：小红书卡片生成 Skill

#### 工作流串联

```
读取微信公众号内容 → 生成精美小红书图文卡片
```

这种工作流的串联是完全自然语言语义化的，自然发生的。

### 案例 3：Obsidian 官方 Skills

> [!info] obsidian-skills 仓库
> 直接打通 Claude Code 读写笔记的技能

三个核心技能：
- **obsidian-markdown** - Obsidian 风格 Markdown 读写
- **obsidian-bases** - .base 类数据库视图支持
- **json-canvas** - .canvas 无限画布文件格式

---

## 第七部分：Skills vs 其他方案

### Skills vs n8n

```mermaid
graph TD
    subgraph "n8n - 低代码工作流"
    A1[流水线逻辑]
    A2[拖拉拽拼参]
    A3[乱如麻的连线]
    A4[赛博绣花活]
    end

    subgraph "Skills - 自然语言工作流"
    B1[语义化组合]
    B2[一句话串联]
    B3[自动吸附]
    B4[真正的自动化]
    end

    A2 --> B2
```

> [!quote] 核心差异
> **n8n 是旧时代的机械齿轮堆叠，Skills 就是有生命的有机体**

### Skills vs 传统 Prompt

| 维度 | 传统 Prompt | Skills |
|------|-------------|--------|
| **稳定性** | 每次都要塞进去 | 固化可复用 |
| **维护** | 5个版本混乱 | 版本管理 |
| **团队共享** | 复制粘贴困难 | Git/ZIP 分享 |
| **Token 成本** | 每次重复 | 按需加载 |

---

## 第八部分：未来展望

### Skill 即场景，Skill 即产品

> [!important] 战略级产品赛道
> 未来 Agent 产品的主流形态，大概率就是 Skill 模式

```
场景 = Skill 的搭建
    = 需要什么上下文
    = 配什么层级的 Skill 文档
    = 挂什么工具
```

### 一人公司模式

```mermaid
graph LR
    A[一个人] --> B[Agent Skill 军团]
    B --> C[你的 AI Native 公司]
```

> [!tip] 最大的红利
> 你完全可以用 AI 和它的 Skill 体系，搭建属于自己的超级团队

**一人 + Agent Skill 军团 = 你的 AI Native 公司**

### 做公司，就是打造专属 Skill 技能库

你公司有 100 人，十几二十个岗位。如果现在要重新打造一家这样的公司，怎么做？

**把所有人的岗位职责、工作技能、SOP、标准流程，全部投喂给 AI，提炼出一个"公司技能库"文件夹。**

---

## 附录：参考资料

### 微信公众号文章来源

#### 2025年12月文章
- [[20251215-干掉90%的Claude Skill文件后，token效率暴增4.8倍]]
- [[20251215-手把手教你创建第一个能用的Claude Code Skill(附完整代码)]]
- [[20251216-不要蒙头写Skill，除非你看完这篇Claude Code Skills的最佳实践]]
- [[20251216-下一代Agent：Skill即场景，Skill即产品]]
- [[20251216-Claude Skill深度分析：拖拉拽已死，Skill 当立]]
- [[20251216-Anthropic：别再构建智能体，开始构建技能]]
- [[20251216-ChatGPT悄咪咪的上线了Claude Code Skills支持！]]
- [[20251216-Claude Agent Skill，从通用助手到领域专家]]
- [[20251216-90%的人都选错了！Claude Code Skills 到底选哪个当脚本？]]

#### 2026年1月文章
- [[20260104-Skills根本不是你想的那样!一个真实案例看懂 Skills 全流程]]
- [[20260104-Skills编写无从下手？Claude Code Skills制作的六步框架]]
- [[20260104-Claude Skills实战指南]]
- [[20260107-扔掉第三方插件吧！Obsidian官方知识库Skills来了！]]
- [[20260105-这大概就是Skills能够降维打击n8n的原因吧！]]
- [[20260106-一个年终汇报PPT提示词模板生成工具]]

### 官方资源
- Anthropic 官方文档 - Agent Skills
- Claude Skills 最佳实践
- 社区 Skills 库

---

## 总结

### 核心洞察

> [!success] 最重要的教训
> **上下文工程不是加载更多信息，而是在正确的时间加载正确的信息。**

### 投资回报率

- **30 分钟教会一次** = **省下一年 200 小时**
- 这是极具吸引力的 ROI
- **最好的时间是现在**

### 行动清单

#### 今天就能做
- [ ] 记录工作中最重复的 3 个任务
- [ ] 为其中一个任务创建 Skill 文档
- [ ] 测试并优化

#### 本周目标
- [ ] 完成第一个数字员工搭建
- [ ] 节省至少 2 小时重复工作时间

#### 长期规划
- [ ] 建立 10 个以上的 Skill 库
- [ ] 让 AI 团队完成 80% 的执行工作

---

> [!quote] 最终感悟
> Skills 不仅仅是工具，它是一种新的工作方式。
>
> **从手动到自动，从个人到团队，从重复到创造——这就是 Skills 带给我们的未来。**

---

*文档创建时间：2026-01-07*
*最后更新时间：2026-01-07*
*文档版本：v1.0*
