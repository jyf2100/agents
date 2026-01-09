# Knowledge Management Templates

This file contains templates for knowledge management workflows. Use these templates when recording insights, experiences, and analyses to the knowledge base.

## Deep Analysis Template

Use this template for technical insights, theoretical framework analysis, and important decision rationale.

```markdown
# [标题]

**来源**: [文章链接/书籍/项目经验]
**整理时间**: YYYY-MM-DD
**标签**: #标签1 #标签2 #标签3

---

## 核心论点

[1-2句话概括最核心的观点或结论]

### 一、[维度1]

#### 问题描述
[这个维度要解决什么问题？为什么重要？]

#### 技术原理深度剖析
[从技术实现层面分析，包含但不限于：]
- 技术机制如何运作？
- 关键技术组件是什么？
- 数据流/控制流如何设计？
- 性能/安全/可维护性如何权衡？

#### 实现挑战
[这个技术方案面临的主要挑战是什么？当前解决方案有哪些局限？]

### 二、[维度2]
[重复上述结构]

### 三、[维度3]
[重复上述结构]

## 技术洞察

[提炼可复用的技术洞察，应该回答：]
- 这个分析对未来的技术选型有什么指导意义？
- 这个技术方案在什么场景下适用/不适用？
- 这个技术与相关技术相比有什么优劣势？
- 这个技术的发展趋势是什么？

## 相关技术/理论

- **[相关技术1]**: [简要说明关联性]
- **[相关理论1]**: [简要说明关联性]

## 延伸思考

[还有哪些待探索的问题？哪些方向值得深入研究？]
```

**Quality Checklist**:

| 维度 | 标准 | 检查方法 |
|------|------|---------|
| **技术深度** | 包含实现原理、技术权衡、因果推理链 | 是否解释了"为什么"而非只是"是什么" |
| **可复用性** | 可用于架构设计、技术选型、代码评审 | 是否提供可迁移的技术判断标准 |
| **关联性** | 主动关联已有知识 | 是否列出相关理论和技术 |
| **洞察提炼** | 有明确的"技术洞察"模块 | 是否提炼了可复用的经验法则 |

**Example**: `~/.ai-clone/knowledge/articles/2025-12-26/智能原生组织的三大技术特征深度解析/`

---

## Project Experience Template

Use this template for project retrospectives, lessons learned, and troubleshooting records.

```markdown
# [标题] - [项目/问题简述]

**项目**: [项目名称]
**时间**: YYYY-MM-DD
**类型**: [复盘/踩坑/优化/故障]
**相关技术**: [技术栈]

---

## 问题描述

### 问题现象
[出现了什么问题？如何发现的？]

### 影响范围
[影响哪些用户/功能/系统？严重程度如何？]

### 问题背景
[这个问题发生的场景是什么？之前有没有类似问题？]

---

## 根本原因分析

### 直接原因
[表面上是什么导致了这个问题？]

### 深层原因
[根本原因是什么？为什么这个问题没有被更早发现？]

### 分析过程
[如何定位到根本原因的？用了什么方法/工具？]

---

## 解决方案

### 最终方案
[采用了什么解决方案？为什么选择这个方案？]

### 方案对比
[考虑过哪些其他方案？各自的优劣势是什么？]

### 实施过程
[如何实施的？遇到什么阻力？如何克服的？]

---

## 效果验证

### 验证方法
[如何验证方案有效？]

### 验证结果
[具体的指标改善如何？]

### 副作用/风险
[这个方案带来什么新的问题或风险？如何应对？]

---

## 经验提炼

### 预防措施
[如何避免类似问题再次发生？需要在流程/工具/意识层面做什么改进？]

### 可复用经验
[这个经验可以应用到其他什么场景？]

### 知识关联
[这个经验与已有的哪些知识/模式/原则相关？]
```

**Quality Checklist**:

| 维度 | 标准 | 检查方法 |
|------|------|---------|
| **场景还原** | 读者能够理解问题发生的背景 | 是否包含"问题现象"+"影响范围"+"问题背景" |
| **因果分析** | 不仅给出解决方案，更解释"为什么" | 是否区分"直接原因"和"深层原因" |
| **可复用性** | 经验可以迁移到其他场景 | 是否提炼了"预防措施"和"可复用经验" |
| **验证闭环** | 方案有效性得到验证 | 是否包含"效果验证"数据 |

---

## Quick Note Template

Use this template for capturing ideas, inspirations, and quick thoughts.

```markdown
# [标题/主题]

**时间**: YYYY-MM-DD HH:MM
**类型**: [想法/灵感/待探索]

---

## 核心观点

[1-3句话快速描述核心想法]

---

## 关联知识

[这个想法与已有的哪些知识相关？]
- [知识1]: [关联性说明]
- [知识2]: [关联性说明]

---

## 待探索问题

[还需要深入了解什么？哪些问题需要进一步研究？]
- [ ] [问题1]
- [ ] [问题2]

---

## 下一步行动

[如果有明确的下一步，记录在这里]
- [ ] [行动1]
- [ ] [行动2]
```

---

## Index File Template

Use this template for daily knowledge indices and organized collections.

```markdown
# AI-Clone 知识库 - YYYY-MM-DD 知识索引

## 导入信息

- **导入日期**: YYYY-MM-DD
- **知识数量**: X篇
- **来源**: [微信文章/项目经验/技术文档/深度思考]
- **保存位置**: `~/.ai-clone/knowledge/[类别]/YYYY-MM-DD/`

---

## 知识列表

### 1. [标题]
- **主题**: [主题分类]
- **关键词**: [关键词1, 关键词2, 关键词3]
- **路径**: `[目录名称]/`
- **核心内容**:
  - [提炼最重要的2-3个要点]

### 2. [标题]
[重复上述结构]

---

## 主题分类

### [分类1] (X篇)
- [条目1]
- [条目2]

### [分类2] (X篇)
- [条目1]
- [条目2]

---

## 核心观点

[从今日所有知识中提炼最重要的3-5个洞察]

### 1. [观点标题]
[详细说明]

### 2. [观点标题]
[详细说明]

---

## 相关理论/技术

[今日知识与哪些已有知识建立关联]

- **[理论/技术1]**: [关联说明]
- **[理论/技术2]**: [关联说明]

---

## 快速查找

### [技术栈/领域]相关
- [条目1]
- [条目2]

### [问题类型]相关
- [条目1]
- [条目2]

---

**索引创建时间**: YYYY-MM-DD HH:MM
```

---

## Tag System Standards

### Tech Stack Dimension

| Category | Tags | Description |
|----------|------|-------------|
| AI/ML | #AI #大模型 #智能体 #多智能体 | AI related |
| Frontend | #前端 #React #Vue #CSS | Frontend development |
| Backend | #后端 #微服务 #API #数据库 | Backend development |
| DevOps | #DevOps #Docker #K8s #CI/CD | Operations |
| Architecture | #架构设计 #分布式 #高可用 | System architecture |

### Problem Type Dimension

| Category | Tags | Description |
|----------|------|-------------|
| Design | #架构设计 #API设计 #数据库设计 | Design related |
| Quality | #性能优化 #安全 #可维护性 | Quality attributes |
| Process | #团队协作 #代码审查 #测试 | Development process |

### Theory Framework Dimension

| Category | Tags | Description |
|----------|------|-------------|
| Management | #组织理论 #决策理论 | Management theory |
| Algorithms | #算法原理 #数据结构 | Algorithms |
| Systems | #系统设计 #分布式系统 | Systems theory |

---

## Usage Guidelines

### When to Record Knowledge?

**Must Record**:
- After completing deep technical analysis
- After important project retrospectives
- After troubleshooting and finding solutions
- After theoretical framework analysis

**Optional Record**:
- Scattered thoughts and inspirations
- Topics to explore further
- Quick notes

### How to Choose Template?

| Knowledge Type | Template | Location |
|----------------|----------|----------|
| Technical principle analysis | Deep Analysis | `articles/` or `principles/` |
| Theoretical framework | Deep Analysis | `articles/` or `principles/` |
| Project retrospective/lessons | Project Experience | `experiences/` |
| Ideas/thoughts | Quick Note | `thoughts/` |
| Decision records | Project Experience (simplified) | `decisions/` |

### Knowledge Quality Self-Check

Before submitting to the knowledge base, ask yourself:

1. **Is it deep enough?** Does it include technical implementation analysis?
2. **Is it reusable?** Can I extract transferable experience from it?
3. **Is it connected?** Did I establish links with existing knowledge?
4. **Is it searchable?** Are tags, keywords, and indices complete?
