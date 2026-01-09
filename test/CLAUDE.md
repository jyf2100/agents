# CLAUDE.md

本文件为Claude Code在此项目中工作提供指导。

## Setup & Installation

### Prerequisites
- Claude Code 2.0+
- Git
- Python 3.8+ (for plugin development)

### Quick Start
```bash
# 克隆项目
git clone https://github.com/wshobson/agents.git
cd agents

# 添加插件市场
/clau-de-plugin marketplace add wshobson/agents

# 安装核心插件
/plugin install agent-orchestration
/plugin install backend-development
/plugin install python-development
```

### Plugin Installation Workflow

#### 标准插件安装
1. **浏览可用插件**：`/plugin` 查看所有68个开源插件
2. **安装所需插件**：`/plugin install <plugin-name>`
3. **验证安装**：检查 `~/.claude/plugins/` 目录
4. **重启Claude Code**：加载新插件

#### 本地自定义插件安装
本地自定义插件（academic-weixin、docx2xlsx、email-automation）需要手动安装：

1. **验证本地插件存在**：
   ```bash
   ls plugins/academic-weixin
   ls plugins/docx2xlsx
   ls plugins/email-automation
   ```

2. **安装本地插件**：
   ```bash
   # 方法1: 使用相对路径安装
   /plugin install ./plugins/academic-weixin
   /plugin install ./plugins/docx2xlsx
   /plugin install ./plugins/email-automation

   # 方法2: 切换到插件目录安装
   cd plugins/academic-weixin
   /plugin install .
   cd ../docx2xlsx
   /plugin install .
   cd ../email-automation
   /plugin install .
   ```

3. **验证安装**：检查 `~/.claude/plugins/` 目录中是否包含已安装的本地插件
4. **重启Claude Code**：确保新安装的插件正确加载
5. **查看插件文档**：阅读各插件的 README.md 文件了解使用方法

**注意**: 本地插件安装后，智能体和斜杠命令才能正常激活和使用。

## 项目概览

这是一个为Claude Code提供的**生产级多智能体编排和自动化系统**，包含：
- **68个开源插件**：面向通用开发场景
- **3个本地自定义插件**：academic-weixin、docx2xlsx、email-automation
- **85个专业化AI智能体**：涵盖各领域专家
- **47个智能体技能**：渐进式知识包
- **44个开发工具**：斜杠命令和工作流

### 快速导航

- [插件开发指南](#插件开发)
- [智能体系统](#智能体系统)
- [技能管理](#技能管理)
- [工作流程](#工作流程)
- [架构设计](#架构设计)

## 核心原则

1. **模块化设计** - 每个插件专注单一职责，平均3.4个组件
2. **渐进式披露** - 技能按需加载，优化token使用
3. **严格边界** - 插件间完全隔离，明确职责分工
4. **生产就绪** - 所有组件都经过优化，可用于生产环境
5. **本地定制** - 支持自定义插件开发，满足特定业务需求

## Architecture Overview

### Multi-Agent Orchestration System
```
┌─────────────────────────────────────────────────────────────┐
│                    Claude Code Interface                    │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│              Plugin Marketplace (71 plugins)               │
├─────────────────────────────────────────────────────────────┤
│  Categories: Development, Security, Testing, Deployment,   │
│  Documentation, Performance, Infrastructure, AI/ML         │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│                Agent Execution Layer                        │
├─────────────────────────────────────────────────────────────┤
│  • Domain Experts (47 agents)      • Workflow Coordinators │
│  • Tool Executors (85 agents)      • Quality Validators   │
│  • Model Routing: Haiku/Sonnet                          │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│                Skills & Resources Layer                     │
├─────────────────────────────────────────────────────────────┤
│  • Progressive Skills (47 skills)  • Tool Integration     │
│  • Metadata Layer • Instruction Layer • Resource Layer    │
└─────────────────────────────────────────────────────────────┘
```

### Key Architectural Patterns

#### 1. Plugin-Based Modularity
- **Single Responsibility**: Each plugin handles one domain
- **Clear Boundaries**: Complete isolation between plugins
- **Composable**: Support multi-plugin workflows
- **Lightweight**: Average 3.4 components per plugin

#### 2. Progressive Skill Loading
```python
# Metadata Layer (always loaded)
skill_metadata = {
    "name": "async-python-patterns",
    "activation": "When working with async Python code"
}

# Instruction Layer (loaded on activation)
skill_instructions = """
Core concepts: async/await, event loops, concurrency patterns
"""

# Resource Layer (loaded on demand)
skill_resources = ["examples/", "templates/", "checklists/"]
```

#### 3. Hybrid Model Orchestration
```
Task Analysis → Sonnet (Complex Planning)
               ↓
Execution Phase → Haiku (Fast, Deterministic)
               ↓
Quality Review → Sonnet (Critical Evaluation)
```

## 项目结构

```
agents/
├── .claude-plugin/
│   └── marketplace.json          # 71个插件定义和注册信息
├── plugins/                      # 插件目录
│   ├── plugin-name/
│   │   ├── agents/               # 专业化智能体 (1-6个)
│   │   ├── commands/             # 斜杠命令和工作流
│   │   ├── skills/               # 渐进式技能包
│   │   └── README.md             # 插件文档
├── docs/                         # 项目文档
│   ├── plugins.md               # 插件完整目录
│   ├── agents.md                # 智能体参考
│   ├── agent-skills.md          # 技能指南
│   ├── usage.md                 # 使用指南
│   └── architecture.md          # 架构文档
├── CLAUDE.md                     # 本文件 - Claude Code指导
├── README.md                     # 项目说明
└── .github/                      # CI/CD和工作流
    └── workflows/
```

### File Structure Details

#### Plugin Anatomy

#### Standard Plugin Structure
```
plugins/python-development/
├── agents/
│   ├── python-architect.md       # 后端架构专家
│   ├── fastapi-expert.md        # FastAPI专家
│   └── pytest-specialist.md     # 测试专家
├── commands/
│   ├── python-scaffold.md       # 项目脚手架命令
│   └── async-patterns.md        # 异步模式命令
├── skills/
│   ├── async-python-patterns/   # 异步编程技能
│   │   ├── metadata.json        # 技能元数据
│   │   ├── instructions.md      # 核心指导
│   │   └── resources/           # 示例和模板
│   └── python-testing/          # Python测试技能
└── README.md                    # 插件使用说明
```

#### Local Custom Plugins Structure
```
plugins/
├── academic-weixin/              # 学术内容微信发布插件
│   ├── agents/
│   │   ├── academic-content-processor.md    # 学术内容处理
│   │   ├── quality-assurance-specialist.md  # 质量保证
│   │   └── wechat-content-optimizer.md      # 微信内容优化
│   ├── commands/
│   │   ├── academic-publish.md              # 学术发布命令
│   │   └── content-quality-check.md         # 内容质量检查
│   └── README.md                  # 本地专用文档
├── docx2xlsx/                    # 文档格式转换插件
│   ├── agents/
│   │   ├── data-extraction-processor.md     # 数据提取处理
│   │   └── document-conversion-specialist.md # 文档转换专家
│   ├── commands/
│   │   ├── convert-docx2xlsx.md             # 文档转换命令
│   │   └── batch-process-documents.md       # 批量处理命令
│   └── README.md                  # 本地专用文档
└── email-automation/             # 邮件自动化插件
    ├── agents/
    │   ├── content-extractor.md              # 内容提取
    │   ├── email-classifier.md               # 邮件分类
    │   ├── exchange-integrator.md            # Exchange集成
    │   └── report-analyzer.md                # 报告分析
    ├── commands/
    │   ├── email-classify.md                 # 邮件分类命令
    │   ├── content-extract.md                # 内容提取命令
    │   └── report-process.md                 # 报告处理命令
    └── README.md                  # 本地专用文档
```

### 本地自定义插件特点

#### Academic-Weixin Plugin
- **用途**: 学术内容处理和微信发布
- **智能体**: 内容处理、质量保证、微信优化
- **特殊功能**: 论文格式转换、学术内容摘要、微信公众号发布

#### Docx2Xlsx Plugin
- **用途**: 文档格式转换和数据处理
- **智能体**: 数据提取、文档转换
- **特殊功能**: 批量文档处理、表格数据提取、格式保持

#### Email-Automation Plugin
- **用途**: 邮件自动化处理和分析
- **智能体**: 内容提取、邮件分类、Exchange集成、报告分析
- **特殊功能**: Exchange Server集成、周报分析、智能分类

**注意**: 这三个插件为本地自定义插件，不包含在开源发布中，仅限本地使用。

### 插件结构

每个标准插件包含：
- `agents/` - 领域专家智能体（1-6个）
- `commands/` - 工具和工作流（可选）
- `skills/` - 专业化技能包（可选）
- `README.md` - 插件说明文档

## 插件开发

### 插件类型

#### 1. 标准开源插件
- 发布到GitHub仓库，供社区使用
- 遵循开源协议和项目规范
- 包含完整的文档和测试

#### 2. 本地自定义插件
- 仅限本地使用，不公开发布
- 针对特定业务需求定制
- 可包含敏感信息和专有逻辑

### 创建新插件

#### 标准插件创建流程
1. **选择合适类别**：从23个类别中选择
2. **创建目录结构**：
   ```bash
   mkdir plugins/new-plugin
   mkdir plugins/new-plugin/agents
   mkdir plugins/new-plugin/commands  # 可选
   mkdir plugins/new-plugin/skills    # 可选
   ```

3. **定义智能体**：在`agents/`目录创建`.md`文件
4. **创建命令**：在`commands/`目录创建斜杠命令
5. **添加技能**：在`skills/`目录创建渐进式技能包
6. **更新marketplace.json**：注册新插件

#### 本地自定义插件创建流程
1. **确定业务需求**：明确特定业务场景
2. **创建专用目录**：
   ```bash
   mkdir plugins/custom-plugin
   mkdir plugins/custom-plugin/agents
   mkdir plugins/custom-plugin/commands
   # 注意：本地插件通常不需要skills目录
   ```

3. **开发专业智能体**：针对特定任务创建专家智能体
4. **实现业务命令**：创建业务流程相关的斜杠命令
5. **编写本地文档**：详细的内部使用说明
6. **本地测试验证**：确保在本地环境中正常工作

**注意**: 本地自定义插件不要更新到 `marketplace.json`，保持私有性。

### 命名规范

- **插件名称**：小写，连字符分隔（`python-development`）
- **文件名称**：小写，连字符分隔（`fastapi-expert.md`）
- **技能名称**：描述性强，功能明确（`async-python-patterns`）

### 插件配置

在`.claude-plugin/marketplace.json`中定义：

```json
{
  "name": "plugin-name",
  "source": "./plugins/plugin-name",
  "description": "简短描述插件功能",
  "category": "category-name",
  "keywords": ["keyword1", "keyword2"],
  "agents": ["./agents/agent1.md", "./agents/agent2.md"],
  "commands": ["./commands/command1.md"],
  "skills": ["./skills/skill1.md"]
}
```

## 智能体系统

### 智能体类型

- **领域专家** - 深度专业知识（backend-architect, python-pro）
- **工作流协调器** - 多智能体编排（full-stack-orchestration）
- **工具执行器** - 特定任务执行（test-automator）

### 混合模型编排

- **Haiku（47个智能体）** - 快速执行确定性任务
- **Sonnet（97个智能体）** - 复杂推理和架构设计

编排模式：
```
Sonnet（规划） → Haiku（执行） → Sonnet（审查）
```

### 智能体设计原则

1. **明确激活条件** - 详细的触发条件描述
2. **专注领域** - 每个智能体专注特定领域
3. **工具集成** - 合理使用可用工具
4. **输出质量** - 确保高质量、可操作的输出

## 技能管理

### 技能架构

三层渐进式披露架构：

1. **元数据层** - 名称和激活条件（始终加载）
2. **指令层** - 核心指导（激活时加载）
3. **资源层** - 示例和模板（按需加载）

### 技能分类

**语言开发**：
- Python（5个技能）：async模式、测试、打包、性能、UV包管理
- JavaScript/TypeScript（4个技能）：高级类型、Node.js模式、测试、现代ES6+

**基础设施**：
- Kubernetes（4个技能）：清单、Helm图表、GitOps、安全策略
- 云基础设施（4个技能）：Terraform、多云、混合网络、成本优化

**开发架构**：
- 后端（3个技能）：API设计、架构模式、微服务
- LLM应用（4个技能）：LangChain、提示词工程、RAG、评估

### 创建新技能

1. **定义元数据**：
   ```json
   {
     "name": "skill-name",
     "description": "技能功能描述",
     "activation": "触发条件描述",
     "category": "category-name"
   }
   ```

2. **编写指令内容**：
   - 核心概念和原理
   - 最佳实践指导
   - 常见模式和方法

3. **准备资源**：
   - 代码示例和模板
   - 参考链接和文档
   - 检查清单和工具

## 工作流程

### 开发工作流

#### 标准开发工作流
1. **全栈功能开发**：
   ```
   /full-stack-orchestration:full-stack-feature "功能描述"
   ```
   协调7+个智能体：后端架构师 → 数据库架构师 → 前端开发者 → 测试自动化 → 安全审计 → 部署工程师 → 可观测性工程师

2. **Python项目脚手架**：
   ```
   /python-development:python-scaffold fastapi-microservice
   ```
   自动激活相关技能：async-python-patterns、python-testing-patterns、uv-package-manager

3. **安全加固**：
   ```
   /security-scanning:security-hardening --level comprehensive
   ```
   多智能体安全评估：SAST、依赖扫描、代码审查

#### 本地业务工作流

##### 1. 学术内容发布流程
```
"我需要将这篇学术论文发布到微信公众号"
```
激活智能体链：academic-content-processor → quality-assurance-specialist → wechat-content-optimizer

##### 2. 文档格式转换流程
```
"帮我把这些Word文档转换为Excel格式"
```
激活智能体链：document-conversion-specialist → data-extraction-processor

##### 3. 邮件自动化处理流程
```
"帮我处理这批邮件，分类并提取关键信息"
```
激活智能体链：email-classifier → content-extractor → report-analyzer

**斜杠命令示例**：
- `/docx2xlsx:convert-docx2xlsx` - 转换单个文档
- `/docx2xlsx:batch-process-documents` - 批量处理文档
- `/email-automation:email-classify` - 邮件分类
- `/email-automation:content-extract` - 内容提取
- `/email-automation:report-process` - 周报处理

### 插件安装工作流

1. **添加市场**：
   ```bash
   /plugin marketplace add wshobson/agents
   ```

2. **浏览插件**：
   ```bash
   /plugin
   ```

3. **安装所需插件**：
   ```bash
   /plugin install python-development
   /plugin install kubernetes-operations
   /plugin install security-scanning
   ```

### 质量保证工作流

1. **代码审查**：使用code-review-ai智能体
2. **测试自动化**：使用test-automator智能体
3. **性能优化**：使用performance-engineer智能体
4. **文档生成**：使用docs-architect智能体

## 架构设计

### 核心设计原则

1. **单一职责**：每个插件专注一个功能领域
2. **最小token使用**：平均每个插件3.4个组件
3. **可组合性**：支持多插件组合使用
4. **完整覆盖**：所有85个智能体可通过插件访问

### 模块化架构

- **插件级别**：用户安装和管理的最小单元
- **智能体级别**：专业化的AI助手
- **技能级别**：渐进式知识包
- **工具级别**：具体的执行工具

### 性能优化

- **延迟加载**：技能和资源按需加载
- **智能路由**：根据任务复杂度选择模型
- **缓存机制**：重复使用常用模式
- **批处理**：并行执行独立任务

## 开发指南

### 新增智能体

1. **确定插件归属**：选择合适的插件目录
2. **创建智能体文件**：在`agents/`目录创建`.md`文件
3. **定义激活条件**：详细的触发场景描述
4. **编写内容**：
   - 专业领域介绍
   - 核心能力和方法
   - 工具使用指南
   - 输出质量标准

5. **测试验证**：
   - 激活条件测试
   - 功能完整性测试
   - 输出质量验证

### 新增命令

1. **创建命令文件**：在`commands/`目录创建`.md`文件
2. **定义命令语法**：清晰的参数和选项
3. **编写执行逻辑**：详细的步骤说明
4. **添加使用示例**：典型用例演示

### 新增技能

1. **设计技能架构**：确定三层结构内容
2. **编写渐进式内容**：从基础到高级
3. **准备实用资源**：模板、示例、工具
4. **定义激活条件**：明确触发场景

## 文档维护

### 文档结构

- **插件参考** (`docs/plugins.md`) - 完整插件目录
- **智能体参考** (`docs/agents.md`) - 按类别组织的智能体
- **技能指南** (`docs/agent-skills.md`) - 专业化技能说明
- **使用指南** (`docs/usage.md`) - 命令、工作流和最佳实践
- **架构文档** (`docs/architecture.md`) - 设计原则和模式

### 更新流程

1. **代码变更**：更新相关插件和智能体
2. **文档同步**：及时更新对应文档
3. **版本标记**：更新版本号和变更日志
4. **测试验证**：确保文档与代码一致

## 质量标准

### 代码质量

- **清晰性**：代码结构清晰，易于理解
- **一致性**：遵循项目命名和结构规范
- **完整性**：包含必要的错误处理和边界情况
- **可维护性**：便于后续修改和扩展

### 文档质量

- **准确性**：文档内容与实际代码一致
- **完整性**：覆盖所有重要功能和使用场景
- **易用性**：提供清晰的示例和指导
- **及时性**：随代码变更及时更新

### 智能体质量

- **专业性**：具备深度的领域知识
- **实用性**：提供可操作的建议和方案
- **可靠性**：输出稳定、高质量的结果
- **效率性**：合理使用工具和资源

## 社区贡献

### 贡献类型

- **新插件开发**：创建新的功能插件
- **智能体改进**：增强现有智能体能力
- **技能扩展**：添加新的专业化技能
- **文档完善**：改进项目文档
- **问题反馈**：报告bug和提出建议

### 贡献流程

1. **Fork项目**：创建个人分支
2. **开发功能**：按照项目规范开发
3. **测试验证**：确保功能正常工作
4. **提交PR**：详细描述变更内容
5. **代码审查**：响应审查意见
6. **合并发布**：合并到主分支

## Development Workflow

### Plugin Development Cycle
```bash
# 1. 创建新插件
mkdir plugins/new-plugin
cd plugins/new-plugin

# 2. 设置插件结构
mkdir agents commands skills

# 3. 定义智能体
echo "# Domain Expert Agent" > agents/expert.md

# 4. 注册插件
# 编辑 .claude-plugin/marketplace.json

# 5. 测试插件
/plugin install new-plugin
```

### Agent Design Workflow
1. **需求分析** → 确定专业领域和边界
2. **触发条件** → 定义精确的激活场景
3. **工具映射** → 匹配可用工具和功能
4. **输出标准** → 设定质量和可操作性标准
5. **测试验证** → 验证激活条件和输出质量

### Skill Creation Process
```bash
# 1. 设计三层架构
skills/new-skill/
├── metadata.json     # 激活条件和分类
├── instructions.md   # 核心指导和最佳实践
└── resources/        # 示例、模板、检查清单

# 2. 定义元数据
cat > metadata.json << EOF
{
  "name": "skill-name",
  "description": "技能功能描述",
  "activation": "明确的触发条件",
  "category": "技术类别"
}
EOF

# 3. 编写指导内容
# 4. 准备实用资源
# 5. 测试技能激活
```

## Testing Requirements

### Plugin Testing
- **激活测试**：验证插件安装和加载
- **功能测试**：测试所有智能体和命令
- **集成测试**：验证多插件协作
- **性能测试**：检查token使用和响应时间

### Agent Validation
- **触发条件测试**：验证智能体正确激活
- **输出质量评估**：检查建议的可操作性和准确性
- **工具使用测试**：验证工具调用的正确性
- **边界条件测试**：测试异常和边缘情况

### Skill Testing
- **元数据验证**：检查激活条件准确性
- **指令完整性**：验证指导内容覆盖度
- **资源可用性**：确保示例和模板有效
- **渐进式加载**：测试三层加载机制

### Quality Metrics
```python
plugin_quality = {
    "activation": "插件正确安装和加载",
    "functionality": "所有功能正常工作",
    "integration": "与其他插件良好协作",
    "performance": "响应时间和资源使用合理",
    "documentation": "文档完整且准确"
}

agent_quality = {
    "precision": "精确的专业领域知识",
    "utility": "提供可操作的建议",
    "reliability": "稳定的输出质量",
    "efficiency": "合理使用工具和token"
}
```

## Error Handling Patterns

### Plugin Error Handling
```bash
# 插件加载失败
if ! plugin load <plugin-name>; then
    log "Plugin loading failed"
    check dependencies
    verify configuration
    fallback to alternative
fi

# 智能体激活失败
if ! agent activate <agent-name>; then
    analyze trigger conditions
    verify agent syntax
    provide helpful error message
    suggest alternative agents
fi
```

### Common Error Scenarios

#### 1. Plugin Installation Issues
**症状**: `/plugin install` 失败
**诊断**: 检查网络连接、权限、依赖项
**解决**:
```bash
# 检查插件市场连接
/plugin marketplace status

# 验证插件配置
cat .claude-plugin/marketplace.json | jq .

# 重新安装
/plugin uninstall <plugin>
/plugin install <plugin>
```

#### 2. Agent Activation Failures
**症状**: 智能体未按预期激活
**诊断**: 触发条件匹配问题
**解决**:
- 审查智能体激活条件描述
- 检查上下文关键词匹配
- 验证工具可用性

#### 3. Skill Loading Problems
**症状**: 技能未正确加载
**诊断**: 元数据格式或路径问题
**解决**:
```json
{
  "name": "skill-name",
  "description": "clear description",
  "activation": "specific trigger conditions",
  "category": "valid-category"
}
```

### Fallback Strategies
- **插件回退**: 提供核心功能的备用实现
- **智能体回退**: 使用通用智能体替代专家智能体
- **技能回退**: 禁用问题技能，保持系统稳定性
- **优雅降级**: 部分功能不可用时保持基本功能

## 联系方式

- **项目主页**：https://github.com/wshobson/agents
- **问题反馈**：GitHub Issues
- **功能建议**：GitHub Discussions
- **作者联系**：seth@major7apps.com

---

*本文档随项目演进持续更新，最后更新时间：2025年12月*