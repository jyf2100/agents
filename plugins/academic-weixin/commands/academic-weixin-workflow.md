# Academic to WeChat Workflow Command

启动学术论文到微信公众号文章的完整转换工作流程，协调所有专业智能体完成高质量的内容转换。

## 命令语法

```bash
/academic-weixin-workflow [选项] [输入文件] [输出目录]
```

### 参数说明

#### 必需参数
- `输入文件`: PDF学术论文文件路径或URL
- `输出目录`: 转换结果输出目录路径

#### 可选参数
- `--quality-level`: 质量等级（excellent/good/standard，默认: good）
- `--target-audience`: 目标读者群体（academic/general/mixed，默认: general）
- `--optimize-readonly`: 仅优化内容，不创建完整工作流（默认: false）
- `--skip-quality-check`: 跳过最终质量检查（默认: false）
- `--preserve-format`: 保留原始格式（默认: false）
- `--add-interactive`: 增加互动元素（默认: true）

### 示例用法

```bash
# 标准工作流程
/academic-weixin-workflow ./paper.pdf ./output

# 高质量转换
/academic-weixin-workflow ./paper.pdf ./output --quality-level excellent

# 针对学术读者
/academic-weixin-workflow ./paper.pdf ./output --target-audience academic

# 仅内容优化
/academic-weixin-workflow ./paper.pdf ./output --optimize-readonly
```

## 工作流程步骤

### 阶段1: 项目初始化（5分钟）
1. **环境准备**
   - 创建项目目录结构
   - 验证输入文件完整性
   - 设置工作配置参数
   - 初始化质量监控

2. **项目信息收集**
   - 识别论文类型和学科领域
   - 分析目标读者特征
   - 确定质量目标和时间要求
   - 建立项目跟踪记录

### 阶段2: 学术内容处理（2-3小时）
1. **PDF解析与内容提取**
   - 使用academic-content-processor智能体
   - 提取文本、图表、引用等所有内容
   - 识别论文结构和逻辑关系
   - 建立专业术语对照表

2. **专业翻译与本地化**
   - 执行学术专业翻译
   - 确保术语一致性
   - 保持学术严谨性
   - 生成翻译质量报告

### 阶段3: 微信内容优化（1-2小时）
1. **读者体验分析**
   - 使用wechat-content-optimizer智能体
   - 分析目标读者偏好
   - 评估内容适合度
   - 制定优化策略

2. **内容重构与优化**
   - 重新组织内容结构
   - 优化语言表达方式
   - 增强可读性和吸引力
   - 设计互动元素

### 阶段4: 质量保证与验证（30分钟）
1. **质量全面检查**
   - 使用quality-assurance-specialist智能体
   - 执行多层次质量检查
   - 生成质量评估报告
   - 提供改进建议

2. **最终优化与完善**
   - 根据质量报告进行优化
   - 解决发现的问题
   - 完善文档细节
   - 准备最终发布版本

## 输出结果

### 目录结构
```
输出目录/
├── README.md                 # 项目概览和使用说明
├── workflow-log.md           # 详细工作流程记录
├── quality-report.pdf        # 质量评估报告
├── final-article.md          # 最终微信公众号文章
├── assets/                   # 图片和资源文件
│   ├── original-figures/     # 原始图表
│   ├── optimized-figures/    # 优化后图表
│   └── resources/           # 其他资源文件
├── working-files/            # 工作过程文件
│   ├── academic-analysis/    # 学术分析结果
│   ├── translation-draft/    # 翻译草稿
│   ├── content-optimization/ # 内容优化结果
│   └── quality-checks/       # 质量检查记录
└── supplementary/            # 补充材料
    ├── term-glossary.md      # 专业术语表
    ├── references.md         # 参考文献列表
    └── extended-reading.md   # 延伸阅读建议
```

### 主要输出文件

#### README.md
- 项目概述和目标
- 工作流程说明
- 使用指南和注意事项
- 质量标准和评估结果

#### final-article.md
- 完整的微信公众号文章
- 优化后的排版和格式
- 适合移动端阅读的结构
- 互动元素和讨论引导

#### quality-report.pdf
- 详细的质量评估结果
- 各项质量指标得分
- 发现的问题和改进建议
- 质量等级和发布建议

## 质量指标监控

### 实时监控指标
- **处理进度**: 各阶段完成百分比
- **质量得分**: 实时质量评分变化
- **时间消耗**: 各环节用时统计
- **问题发现**: 发现的问题数量和类型

### 最终质量报告
- **内容准确性评分**: 专业术语、概念、数据准确性
- **翻译专业性评分**: 术语一致性、学术规范性
- **语言质量评分**: 流畅度、准确性、规范性
- **读者体验评分**: 吸引力、清晰度、互动性

## 常见问题处理

### PDF质量问题
- **扫描件质量差**: 使用OCR增强处理
- **复杂格式**: 人工辅助结构调整
- **加密文档**: 需要提供密码或权限

### 翻译准确性问题
- **新领域术语**: 建立临时术语对照
- **复杂概念**: 增加解释性说明
- **文化差异**: 适应中文表达习惯

### 内容优化问题
- **专业性与通俗性平衡**: 分层处理信息
- **长度限制**: 精炼核心内容
- **读者适配**: 调整语言复杂度

## 高级功能

### 批量处理
```bash
/academic-weixin-workflow ./papers/*.pdf ./batch-output --batch-mode
```

### 自定义模板
```bash
/academic-weixin-workflow ./paper.pdf ./output --template custom-template
```

### 集成外部资源
```bash
/academic-weixin-workflow ./paper.pdf ./output --integrate-external-db
```

## 技术要求

### 系统要求
- Python 3.8+
- 8GB+ 内存
- 2GB+ 磁盘空间
- 稳定的网络连接

### 依赖工具
- PyMuPDF, pdfplumber (PDF处理)
- jieba, pandas (中文处理)
- Pillow, OpenCV (图像处理)
- 其他专业工具根据需要安装

## 最佳实践建议

### 输入准备
1. **选择高质量PDF**: 确保PDF文档清晰可读
2. **了解目标读者**: 明确文章的目标读者群体
3. **设定质量期望**: 根据用途设定合理的质量目标
4. **预留充足时间**: 标准流程需要3-6小时

### 过程监控
1. **关注质量指标**: 实时监控各项质量指标
2. **及时反馈问题**: 发现问题及时反馈和调整
3. **保持沟通**: 与团队成员保持良好沟通
4. **记录经验**: 记录每次转换的经验教训

### 结果使用
1. **质量检查**: 仔细检查质量报告和建议
2. **人工审核**: 最终发布前进行人工审核
3. **反馈收集**: 收集读者反馈用于改进
4. **持续优化**: 根据使用效果持续优化流程

---

*该命令提供了完整的学术论文到微信公众号文章转换工作流程，确保高质量的内容转换和发布。*