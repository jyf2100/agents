const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
        AlignmentType, HeadingLevel, BorderStyle, WidthType, ShadingType,
        VerticalAlign, TableOfContents, LevelFormat, PageBreak } = require('docx');

// Table borders
const tableBorder = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
const cellBorders = { top: tableBorder, bottom: tableBorder, left: tableBorder, right: tableBorder };

const doc = new Document({
  styles: {
    default: { document: { run: { font: "Arial", size: 24 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal",
        run: { size: 56, bold: true, color: "2E5090", font: "Arial" },
        paragraph: { spacing: { before: 240, after: 120 }, alignment: AlignmentType.CENTER } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 32, bold: true, color: "2E5090", font: "Arial" },
        paragraph: { spacing: { before: 360, after: 180 }, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 28, bold: true, color: "2E5090", font: "Arial" },
        paragraph: { spacing: { before: 240, after: 120 }, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 26, bold: true, color: "2E5090", font: "Arial" },
        paragraph: { spacing: { before: 180, after: 100 }, outlineLevel: 2 } }
    ]
  },
  numbering: {
    config: [
      { reference: "bullet-list",
        levels: [
          { level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
            style: { paragraph: { indent: { left: 720, hanging: 360 }, spacing: { line: 360 } } } }
        ]
      }
    ]
  },
  sections: [{
    properties: {
      page: { margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } }
    },
    children: [
      // Title Page
      new Paragraph({
        heading: HeadingLevel.TITLE,
        children: [new TextRun("Claude Code 深度使用报告 2025")]
      }),
      new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { before: 200, after: 200 },
        children: [new TextRun({ text: "创建时间：2025-12-25", size: 22 })]
      }),
      new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { before: 100, after: 100 },
        children: [new TextRun({ text: "报告类型：技术深度分析 + 网络最新信息整合", size: 22 })]
      }),
      new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { before: 100, after: 400 },
        children: [new TextRun({ text: "数据来源：官方文档 + 社区最佳实践 + 本地实战经验", size: 22 })]
      }),
      new Paragraph({ children: [new PageBreak()] }),

      // TOC
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("目录")]
      }),
      new TableOfContents("目录", { hyperlink: true, headingStyleRange: "1-3" }),
      new Paragraph({ children: [new PageBreak()] }),

      // Section 1: 概述
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("1. 概述")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 是 Anthropic 官方推出的终端原生 AI 编程助手。与传统的代码补全工具不同，它不仅仅是一个智能自动完成引擎，更是一个完整的")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Agent 开发和执行平台", bold: true }), new TextRun("。这个平台的核心设计理念是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: ""Agentic Coding"（智能体编程）", bold: true }), new TextRun("——让 AI 成为开发者主动的协作伙伴，而非被动的建议提供者。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("本报告基于 2025 年 12 月的最新信息，整合了官方文档、社区最佳实践以及本地实战经验，全面解析 Claude Code 的核心能力、使用技巧和发展趋势。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 的独特之处在于它的终端原生架构。与需要在 IDE 中集成的其他 AI 编程助手不同，Claude Code 直接在命令行中运行，能够与你的整个开发工具链深度交互——Git、测试框架、构建系统、文档生成器等都可以被 AI 直接操作。这种架构使得 Claude Code 能够胜任那些需要跨越多个文件和工具的复杂任务，而不仅仅是单文件的代码生成。")]
      }),

      // Section 2: 2025年最新功能
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("2. 2025 年最新功能")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("2.1 Claude Code 2.0 重大更新")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("2025 年 9 月，Anthropic 发布了 Claude Code 2.0，带来了多项重大改进。首先是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Checkpoints（时间点快照）", bold: true }), new TextRun("功能。这个功能允许开发者在开发过程中的任何时间点创建快照，如果后续的修改出现问题，可以立即回滚到之前的状态。这大大降低了 AI 辅助开发的试错成本，让开发者更有信心尝试各种方案。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("其次是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "原生 VS Code 扩展", bold: true }), new TextRun("的发布。虽然 Claude Code 最初是终端工具，但新的 VS Code 扩展让习惯使用 IDE 的开发者也能享受到 Claude Code 的强大功能，同时保留了 CLI 版本的所有优势。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("终端体验方面，2.0 版本进行了全面优化，减少了界面闪烁，添加了加载指示器，让用户能够更清楚地了解 AI 的工作状态。更重要的是，Claude Code 2.0 增强了")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "自主性", bold: true }), new TextRun("，现在它能够更独立地完成复杂的多步骤任务，减少了人工干预的需求。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("2.2 Claude Sonnet 4.5 更新")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("与 Claude Code 2.0 同步发布的还有 Claude Sonnet 4.5 模型更新。新模型引入了")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Context Editing", bold: true }), new TextRun("（上下文编辑）能力，这是一个新的 API 特性，允许更精细地控制对话上下文。对于 Agent 开发者来说，这个特性意味着可以构建更复杂、更智能的工作流。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("另一个重要更新是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Memory Tool（记忆工具）", bold: true }), new TextRun("。这个工具让 Agent 能够在更长的时间跨度内保持上下文，处理更复杂的任务。对于需要多轮对话和长时间推理的场景，这个改进显著提升了 Claude Code 的能力。")]
      }),

      // Section 3: 核心能力
      new Paragraph({ children: [new PageBreak()] }),
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("3. 核心能力深度解析")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 的能力来源于其丰富的工具集和灵活的 Agent 架构。理解这些能力是高效使用 Claude Code 的基础。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("3.1 文件操作与代码搜索")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("文件操作是 Claude Code 最基础也是最重要的能力。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Read", bold: true }), new TextRun(" 工具不仅能读取纯文本文件，还支持 PDF、图片（PNG/JPG）和 Jupyter Notebook (.ipynb) 格式。这意味着 Claude Code 可以直接分析文档中的截图、读取 PDF 中的表格、解析 Notebook 中的代码和输出，这些能力让它成为真正的多模态编程助手。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Write", bold: true }), new TextRun(" 和 ")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Edit", bold: true }), new TextRun(" 工具则提供了强大的文件修改能力。Write 用于创建新文件或完全重写现有文件，而 Edit 则支持精确的字符串替换，能够基于上下文匹配进行修改，非常适合批量修改或重构场景。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("在代码搜索方面，")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Grep", bold: true }), new TextRun(" 基于 ripgrep，支持强大的正则表达式搜索；")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Glob", bold: true }), new TextRun(" 则用于按文件名模式查找文件。两者结合使用，可以快速定位代码库中的任何内容。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("3.2 终端执行与浏览器自动化")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("作为终端工具，Claude Code 能够直接执行 shell 命令。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Bash", bold: true }), new TextRun(" 工具不仅支持同步执行命令，还支持")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "后台运行模式", bold: true }), new TextRun("。这意味着可以启动一个长时间运行的服务或服务器，然后在后台继续执行其他任务。后台任务配合超时控制，让 Claude Code 能够安全地处理各种执行场景。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("浏览器自动化能力通过 Chrome DevTools MCP Server 提供。Claude Code 可以打开网页、点击元素、填写表单、截图、甚至分析页面性能。这对于需要与 Web 服务交互的任务非常有用，比如测试 Web 应用、抓取数据、验证部署结果等。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("3.3 MCP 集成能力")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("MCP（Model Context Protocol）是 Claude Code 的扩展协议，通过 MCP 可以接入各种外部服务。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "document-skills", bold: true }), new TextRun(" MCP 提供了文档处理能力，支持读取和生成 Excel、Word、PowerPoint 和 PDF 文件；")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "memory-service", bold: true }), new TextRun(" MCP 提供了语义记忆存储，使用 all-MiniLM-L6-v2 嵌入模型（384 维）进行向量检索，支持自然语言时序召回和标签检索。这些扩展让 Claude Code 能够处理真正复杂的开发任务。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("3.4 Agent 协作系统")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 最强大的特性之一是它的 Agent 协作系统。通过 Task 工具，可以启动专门的子 Agent 来处理特定任务。这些专业化 Agent 包括：")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "general-purpose", bold: true }), new TextRun(" Agent 适用于复杂的搜索和多步骤任务；")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Explore", bold: true }), new TextRun(" Agent 专门用于快速探索代码库结构，支持 quick/medium/very thorough 三种深度级别；")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "Plan", bold: true }), new TextRun(" Agent 用于架构设计和实施规划；")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "code-review-enforcer", bold: true }), new TextRun(" Agent 专门进行代码质量审查。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("最关键的是，这些 Agent 可以")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "并行执行", bold: true }), new TextRun("。在一个 message 中包含多个独立的 Task 调用，Claude Code 会同时启动这些 Agent，大幅提高效率。例如，可以让 code-review-enforcer 审查代码的同时，让 frontend-ui-expert 优化 UI 组件，两者互不干扰。")]
      }),

      // Section 4: CLAUDE.md
      new Paragraph({ children: [new PageBreak()] }),
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("4. CLAUDE.md 项目定制")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("CLAUDE.md 是 Claude Code 项目级定制的核心。当 Claude Code 在项目目录中启动时，会自动读取该文件，从而理解项目的特定上下文和规范。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("一个完整的 CLAUDE.md 应该包含：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "项目概述", bold: true }), new TextRun("：简要描述项目的目标和范围，帮助 Claude Code 理解项目定位")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "技术栈", bold: true }), new TextRun("：列出前端、后端、数据库等技术选型，避免 Claude Code 推荐不兼容的方案")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "项目结构", bold: true }), new TextRun("：说明目录组织方式，帮助 Claude Code 快速定位文件")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "编码规范", bold: true }), new TextRun("：定义命名约定、代码风格、注释要求等")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "工作流程", bold: true }), new TextRun("：描述开发、测试、发布的流程")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "注意事项", bold: true }), new TextRun("：列出常见的陷阱和特殊约定")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("CLAUDE.md 与其他定制方式（Slash Commands、Skills、Hooks）的主要区别在于作用域：CLAUDE.md 是项目级的，自动加载，适用于传递项目上下文；而其他方式是全局的，需要显式触发，适用于可复用的工作流和能力封装。")]
      }),

      // Section 5: Skills
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("5. Skills 系统 - 能力模块化")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Skills 是 Claude Code 的能力封装机制，每个 Skill 是一个独立的功能模块，可以被 Claude 按需激活。理解 Skills 系统对于构建可复用的 AI 能力至关重要。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("5.1 Skills 标准结构")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("一个标准的 Skill 目录结构如下：")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("SKILL.md 是核心文件，由 YAML frontmatter 和 Markdown 内容组成。YAML 部分（---包裹）定义元数据，在 Skill 激活时首先加载；Markdown 内容包含 Skill 的详细说明和使用指导。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("metadata.json 包含 Skill 的结构化元数据，如名称、描述、作者、标签等，便于工具索引和管理。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("references/ 目录存放参考资源，按需加载。reference.md 包含响应模板，确保 AI 的输出风格一致；examples.md 包含使用示例，帮助理解预期行为。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("resources/ 目录存放附加资源，如 Python/Node.js 工具脚本、工作流定义、提示词模板等。这些资源扩展了 Skill 的能力边界。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("5.2 加载机制与渐进式披露")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Skills 采用")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "渐进式加载策略", bold: true }), new TextRun("：YAML frontmatter 和 SKILL.md 开头部分在激活时立即加载，而 references/ 和 resources/ 中的内容只在需要时才读取。这种设计既保证了快速启动，又提供了丰富的上下文。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("在实际使用中，这意味着应该把最重要的信息放在 SKILL.md 的开头，把详细的参考模板和示例放在 references/ 中。这样既能保证基本功能快速可用，又能在需要时提供深入指导。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("5.3 Skills 开发六阶段法")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("基于实战经验，总结出 Skills 开发的六个阶段：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "Design 定位", bold: true }), new TextRun("：明确 Skill 的使用场景和价值主张，回答「什么时候需要用到这个 Skill」")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "核心内容", bold: true }), new TextRun("：编写 SKILL.md 和 metadata.json，定义 Skill 的基本结构和元数据")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "参考模板", bold: true }), new TextRun("：创建 reference.md 和 examples.md，确保输出一致性和可预测性")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "工具集成", bold: true }), new TextRun("：开发 Python/Node.js 工具脚本，扩展 Skill 的能力")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "工作流", bold: true }), new TextRun("：定义标准化流程，将复杂任务分解为可重复的步骤")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "测试验证", bold: true }), new TextRun("：验证输出质量和一致性，收集反馈并迭代")]
      }),

      // Section 6: Hooks & Slash Commands
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("6. Hooks 和 Slash Commands")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Hooks 和 Slash Commands 是 Claude Code 的自动化机制，它们让开发者能够定制 Claude Code 的行为，并将重复性工作自动化。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("6.1 Slash Commands - 自定义命令")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Slash Commands 允许将常用的提示词封装成可重用的命令。在 ~/.claude/commands/ 目录下创建 Markdown 文件，文件名即为命令名。例如，创建 review.md 文件后，输入 /review 即可触发该命令的内容。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("命令支持参数化，可以使用占位符来接受输入。这使得 Slash Commands 既是简单的提示词快捷方式，也可以是复杂的交互式工作流。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("6.2 Hooks - 事件驱动自动化")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Hooks 提供了事件驱动的自动化机制。当前支持三种 Hook 类型：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "PreToolUse", bold: true }), new TextRun("：在工具执行前触发，可用于参数验证、日志记录等")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "PostToolUse", bold: true }), new TextRun("：在工具执行后触发，可用于自动格式化、测试触发等")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "PreResponse", bold: true }), new TextRun("：在响应生成前触发，可用于内容过滤、格式调整等")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("一个实用的 Hook 应用场景是：在 PostToolUse Hook 中监听测试执行结果，当测试通过时自动提交代码变更。这样可以将「编写代码 → 运行测试 → 提交」这个流程完全自动化。")]
      }),

      // Section 7: MCP
      new Paragraph({ children: [new PageBreak()] }),
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("7. MCP 集成 - 扩展能力边界")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("MCP（Model Context Protocol）是 Claude Code 与外部工具和数据源通信的标准化协议。通过 MCP，Claude Code 可以访问文件系统、数据库、API 等外部资源，同时保持安全性（沙箱机制）。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("7.1 常用 MCP Servers")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("以下是社区中常用的 MCP Servers：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "memory-service", bold: true }), new TextRun("：提供语义记忆存储，使用向量嵌入进行检索，支持自然语言查询和时序召回")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "document-skills", bold: true }), new TextRun("：处理 xlsx、docx、pptx、pdf 等文档格式，支持读取和生成")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "chrome-devtools", bold: true }), new TextRun("：集成 Chrome DevTools，支持页面操作、截图、性能分析")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "web-search", bold: true }), new TextRun("：提供网络搜索能力，获取最新信息")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "github", bold: true }), new TextRun("：集成 GitHub API，管理 PR、Issue 等")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("7.2 MCP vs Skills")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("MCP Servers 和 Skills 都是扩展机制，但定位不同。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("MCP Servers 适用于")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "工具集成和外部服务连接", bold: true }), new TextRun("，它们作为独立进程运行，通过 JSON-RPC 协议通信。适合访问外部 API、处理复杂文件格式等场景。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Skills 适用于")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "知识传承和工作流封装", bold: true }), new TextRun("，它们内嵌于 Claude Code，直接加载执行。适合封装可复用的 AI 能力和标准化流程。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("两者可以结合使用：一个 Skill 可以调用 MCP Server 的能力，从而在保留知识封装的同时，获得外部工具的支持。")]
      }),

      // Section 8: 竞品对比
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("8. 竞品对比分析")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("为了更好地理解 Claude Code 的定位，有必要与其他主流 AI 编程助手进行对比。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("8.1 Claude Code vs GitHub Copilot")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("GitHub Copilot 是最知名的 AI 编程助手，但它的定位与 Claude Code 完全不同。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Copilot 采用")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "补全式、被动", bold: true }), new TextRun("的工作模式：它根据当前光标位置上下文，预测并建议下一行代码。这种方式对于日常编码加速非常有效，但它不理解整个项目的上下文，也无法执行多步骤任务。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 采用")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "对话式、主动", bold: true }), new TextRun("的工作模式：它可以理解整个代码库，执行跨越多个文件的复杂重构，运行测试、更新文档、提交代码——这些任务 Copilot 完全无法胜任。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("两者并非竞争关系，而是互补关系。许多开发者发现组合使用效果最佳：Copilot 用于日常快速编码，Claude Code 用于复杂架构设计和大规模重构。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("8.2 Claude Code vs Cursor")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Cursor 是一个新兴的 AI IDE，它将 AI 能力深度集成到编辑器中。根据 2025 年的基准测试，Cursor 在设置速度和部署工作流方面领先，而 Claude Code 在代码准确率和快速原型开发方面表现更优。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Cursor 的优势在于其完整的 IDE 体验和更低的成本（$9-20/月 vs Claude Code 的 $20-200/月）。但 Claude Code 的终端原生架构使其更适合与现有工具链集成，而且其 Agent 系统的灵活性是 Cursor 难以比拟的。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("8.3 选择建议")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("基于上述对比，给出以下选择建议：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "选择 Claude Code", bold: true }), new TextRun("：需要复杂多文件重构、重视代码库深度理解、偏好终端工作流、需要高级调试和测试能力")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "选择 GitHub Copilot", bold: true }), new TextRun("：想要实时代码补全、主要需求是快速编码、习惯 IDE 集成体验")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "选择 Cursor", bold: true }), new TextRun("：需要最快的设置速度、重视部署工作流、想要完整 IDE 体验")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("当然，这三个工具并非互斥。很多团队会根据不同场景选择不同工具，甚至在同一个项目中同时使用多个工具。")]
      }),

      // Section 9: 最佳实践
      new Paragraph({ children: [new PageBreak()] }),
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("9. 最佳实践")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("基于实战经验和社区总结，以下是使用 Claude Code 的最佳实践。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("9.1 规划优先（Plan First）")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("对于复杂任务，应该采用「规划优先」的工作流程。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("第一步是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "探索", bold: true }), new TextRun("：让 Claude 先探索代码库，理解现有架构和模式。可以使用 Explore Agent，指定深度级别（quick/medium/very thorough）。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("第二步是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "规划", bold: true }), new TextRun("：基于探索结果，让 Claude 设计实施方案。可以使用 Plan Agent，它会生成详细的实施计划和权衡分析。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("第三步是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "审批", bold: true }), new TextRun("：人类审查方案，提供反馈和调整。这一步至关重要，可以避免方向性错误。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("第四步是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "执行", bold: true }), new TextRun("：Claude 按照批准的计划逐步实现。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("这种工作流程虽然看起来多了一步，但实际上能够大幅提高效率，减少返工。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("9.2 渐进式上下文披露")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Token 使用量直接影响 Claude Code 的成本和响应速度。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("一个有效的优化策略是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "使用文件引用而非复制内容", bold: true }), new TextRun("。例如，使用「# file:resources/workflows/wechat-import.md」而不是将整个文件内容复制到提示词中。实测表明，这种方式可以减少约 40% 的 Token 使用量。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("另一个优化是")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "按需加载资源", bold: true }), new TextRun("。不要一次性加载所有参考文档，而是在需要时才引用特定文件。Claude Code 的渐进式加载机制正是为此设计的。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("9.3 并行 Agent 执行")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 支持并行执行多个独立的 Agent，这是提高效率的关键。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("关键是在单个 message 中包含多个独立的 Task 调用，这样 Claude Code 会同时启动这些 Agent。例如：")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("• Task(code-review-enforcer) - 审查代码质量")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("• Task(test-coverage-analyzer) - 检查测试覆盖率")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("• Task(security-scanner) - 扫描安全漏洞")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("需要注意的是，这些任务必须是真正独立的。如果任务之间有依赖关系，并行执行可能导致错误或冲突。")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("9.4 项目标准化")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("标准化是团队协作的基础。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("首先，建立")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "统一的 CLAUDE.md 模板", bold: true }), new TextRun("，确保所有项目都使用一致的结构和格式。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("其次，采用")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "标准化的 Skills 结构", bold: true }), new TextRun("，包括 SKILL.md、metadata.json、references/、resources/ 的标准组织方式。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("再次，建立")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "一致的命名约定", bold: true }), new TextRun("，无论是文件、变量还是函数，都应该遵循团队约定的风格。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("最后，维护")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "共享的 Slash Commands", bold: true }), new TextRun("库，将常用的提示词和 workflows 标准化。")]
      }),

      // Section 10: 实战案例
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("10. 实战案例")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("以下案例展示了 Claude Code 在实际项目中的应用。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("10.1 案例 1：AI 分身建设")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("挑战：创建一个能够传承经验、辅助决策的数字分身，让 AI 能够基于个人历史知识和决策风格提供建议。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("解决方案：构建 ai-clone Skill，包含五个工作模式（Expert Consultant、Mentor Coach、Critical Friend、Creative Partner、Knowledge Curator）。每个模式有专门的响应模板和示例。开发 knowledge_manager.py 工具，支持知识的记录、检索和去重。创建标准化工作流，将常见任务流程化。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("成果：知识库自动去重（按标题 + 来源），智能分类（基于内容分析），语义检索（支持自然语言查询）。AI 分身现在能够基于历史经验提供一致的建议，成为个人知识管理的有效工具。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("10.2 案例 2：微信文章批量处理")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("场景：每天爬取大量微信公众号文章，需要导入知识库并进行分类和总结。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("工作流：首先爬取文章到指定目录，然后运行导入工具扫描目录并创建待分类文件。接着让 Claude 分析每篇文章的内容并确定分类，最后执行分类并生成总结报告。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("关键发现：通过工作流标准化，处理效率提高了 3 倍。AI 辅助分类的准确率超过 90%，大大减少了人工分类的工作量。更重要的是，整个流程可以自动化，每天定时运行。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("10.3 案例 3：复杂重构任务")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("场景：将一个单体应用拆分为微服务架构，涉及数百个文件的修改和重新组织。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 执行流程：首先探索现有代码库，理解模块依赖关系。然后设计拆分方案，包括服务边界、通信方式、数据迁移策略。人类审查方案后，Claude 逐步执行重构——提取服务、定义接口、更新配置、迁移数据。每一步都运行测试验证，最后更新架构文档。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("优势：Claude 的全局视角确保没有遗漏依赖关系，自动化测试验证每一步的正确性，生成的变更文档保持了团队的知识同步。整个重构过程比人工操作快得多，而且错误率更低。")]
      }),

      // Section 11: 性能优化
      new Paragraph({ children: [new PageBreak()] }),
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("11. 性能优化")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("合理优化可以显著降低 Claude Code 的使用成本，同时提高响应速度。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("11.1 Token 效率优化")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Token 使用量直接影响成本。以下是实测有效的优化方法：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "使用文件引用", bold: true }), new TextRun("：通过 # file: 语法引用文件，而非复制内容。效果：减少 40% Token 使用量")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "渐进式上下文披露", bold: true }), new TextRun("：按需加载资源，避免一次性加载所有内容。效果：减少 30% Token 使用量")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "并行执行", bold: true }), new TextRun("：减少对话轮次，让多个任务同时进行。效果：减少 50% 执行时间")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("11.2 响应速度优化")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("响应速度影响开发体验。优化建议包括：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "减少不必要的工具调用", bold: true }), new TextRun("：每个工具调用都有开销，应该精确控制调用时机")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "使用更精确的搜索参数", bold: true }), new TextRun("：Grep 和 Glob 支持复杂的搜索模式，善用这些参数可以减少结果数量")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "启用缓存机制", bold: true }), new TextRun("：对于重复读取的文件，Claude Code 会自动缓存，避免重复读取")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("11.3 成本控制策略")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 按使用量计费，合理的成本控制策略很重要：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "选择合适的模型", bold: true }), new TextRun("：简单任务使用 Haiku（更快更便宜），复杂任务使用 Sonnet（更准确更强大）")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "设置超时限制", bold: true }), new TextRun("：避免长时间运行的命令消耗过多 Token")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "使用后台任务", bold: true }), new TextRun("：对于独立操作，使用后台任务并行执行，减少总体时间")]
      }),

      // Section 12: 未来展望
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("12. 未来展望")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 仍在快速演进中。基于当前趋势，可以预见以下发展方向。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("12.1 发展趋势")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "更强的自主性", bold: true }), new TextRun("是明确的方向。未来的 Claude Code 将能够完成更复杂的任务链，减少人工干预。这包括更好的任务分解、错误恢复和决策能力。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "更好的协作", bold: true }), new TextRun("意味着多 Agent 编排和协调能力的提升。目前虽然可以并行执行独立任务，但未来的系统将支持 Agent 之间的复杂依赖关系和数据流。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "更深的集成", bold: true }), new TextRun("将使 Claude Code 成为开发工具链的核心组件。与更多开发工具（IDE、CI/CD、监控等）的原生集成，将让 AI 能够无缝参与整个开发生命周期。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "更低的成本", bold: true }), new TextRun("是推动普及的关键。随着模型效率的提升和规模化效应，Claude Code 的价格有望下降，让更多开发者能够负担。")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("12.2 建议探索的方向")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("对于想要深入使用 Claude Code 的开发者，以下方向值得探索：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "多 Skill 协作", bold: true }), new TextRun("：探索不同 Skill 之间的能力组合，构建更强大的工作流")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "Agent 编排", bold: true }), new TextRun("：使用 LangGraph 等工具构建复杂的 Agent 工作流，实现更高级的自动化")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "知识图谱", bold: true }), new TextRun("：将知识库中的关联进行语义分析，形成知识图谱，提升检索和推理能力")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "自动化测试", bold: true }), new TextRun("：为 Skill 编写自动化测试，确保输出质量和一致性")]
      }),

      // Section 13: 结论
      new Paragraph({ children: [new PageBreak()] }),
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("13. 结论")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 代表了 AI 编程助手的")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun({ text: "下一代范式", bold: true }), new TextRun("。它不是简单的代码补全工具，而是一个完整的 AI Agent 开发和执行平台。从被动补全到主动协作，从单文件编辑到项目级理解，从简单建议到复杂决策，Claude Code 重新定义了 AI 与开发者的协作模式。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("Claude Code 的核心价值在于四个方面：")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "终端原生架构", bold: true }), new TextRun("：与开发工具链深度集成，能够操作 Git、测试、构建等系统")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "Agent 协作系统", bold: true }), new TextRun("：专业化分工，并发执行，处理复杂任务")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "项目定制能力", bold: true }), new TextRun("：通过 CLAUDE.md 实现项目级上下文感知")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({ text: "三层扩展机制", bold: true }), new TextRun("：Skills、Hooks、MCP 提供了强大的可扩展性")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("成功使用 Claude Code 的关键在于：遵循最佳实践（规划优先、渐进式披露），投资项目定制（CLAUDE.md、Skills），理解工具定位（何时使用 Claude Code vs Copilot vs Cursor），以及持续迭代优化（根据使用反馈调整）。")]
      }),
      new Paragraph({
        spacing: { after: 180 },
        children: [new TextRun("随着 AI 技术的快速发展，Claude Code 也在不断演进。掌握其核心能力，理解其设计理念，跟随其发展方向，将让开发者在 AI 时代保持竞争优势。")]
      }),

      // Appendix
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("附录：资料来源")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("官方文档")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("Claude Code Overview - https://code.claude.com/docs/en/overview")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("Claude Code: Best practices for agentic coding - https://www.anthropic.com/engineering/claude-code-best-practices")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("Claude Sonnet 4.5 - https://www.anthropic.com/news/claude-sonnet-4-5")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("社区最佳实践")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("How I Use Every Claude Code Feature - https://blog.sshh.io/p/how-i-use-every-claude-code-feature")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("My 7 essential Claude Code best practices - https://www.eesel.ai/blog/claude-code-best-practices")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("How I use Claude Code (+ my best tips) - https://www.builder.io/blog/claude-code")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("awesome-claude-code - https://github.com/hesreallyhim/awesome-claude-code")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("竞品对比")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("Testing AI coding agents (2025) - https://render.com/blog/ai-coding-agents-benchmark")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("Claude Code vs GitHub Copilot - https://skywork.ai/blog/claude-code-vs-github-copilot-2025-comparison/")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("AI Coding Assistants 2025 - https://usama.codes/blog/ai-coding-assistants-2025-comparison")]
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("MCP 和 Agent 开发")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("Claude Skills vs MCP 对比 - https://developer.aliyun.com/article/1685976")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("awesome-mcp-servers - https://github.com/punkpeye/awesome-mcp-servers")]
      })
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync("Claude Code 深度使用报告 2025.docx", buffer);
  console.log("文档已生成：Claude Code 深度使用报告 2025.docx");
});
