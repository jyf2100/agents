# project-validate - 项目合规性校验命令

> 全面检查项目合规性的专用斜杠命令，基于Vibe Coding熵管理理论和多语言协作规范

## 🚀 命令概览

### 基本语法
```
/project-manager-validate:project-validate [options] [target]
```

### 快速开始
```bash
# 检查当前项目的全面合规性
/project-manager-validate:project-validate

# 检查特定目录或服务
/project-manager-validate:project-validate ./services/user-service

# 生成详细报告并保存到文件
/project-manager-validate:project-validate --report detailed --output compliance-report.md

# 检查特定合规性维度
/project-manager-validate:project-validate --focus structural,entropy

# 设置合规性阈值
/project-manager-validate:project-validate --threshold 85
```

## 📋 命令选项

### 基础选项

| 选项 | 简写 | 类型 | 默认值 | 描述 |
|------|------|------|--------|------|
| `--help` | `-h` | flag | false | 显示帮助信息 |
| `--version` | `-v` | flag | false | 显示版本信息 |
| `--config` | `-c` | string | `.project-compliance.yaml` | 指定配置文件路径 |

### 检查范围选项

| 选项 | 简写 | 类型 | 默认值 | 描述 |
|------|------|------|--------|------|
| `--focus` | `-f` | string | all | 指定检查维度：structural,multi-lang,quality,entropy,security |
| `--exclude` | `-e` | string | none | 排除特定检查项 |
| `--services` | `-s` | string[] | auto | 指定要检查的服务列表 |
| `--languages` | `-l` | string[] | auto | 指定要检查的编程语言 |

### 输出选项

| 选项 | 简写 | 类型 | 默认值 | 描述 |
|------|------|------|--------|------|
| `--report` | `-r` | string | summary | 报告详细程度：summary,detailed,full |
| `--output` | `-o` | string | stdout | 输出文件路径 |
| `--format` | `-F` | string | markdown | 输出格式：markdown,json,html |
| `--threshold` | `-t` | number | 70 | 合规性评分阈值 |

### 行为选项

| 选项 | 简写 | 类型 | 默认值 | 描述 |
|------|------|------|--------|------|
| `--fix` | none | flag | false | 自动修复可修复的问题 |
| `--interactive` | `-i` | flag | false | 交互式修复模式 |
| `--watch` | `-w` | flag | false | 监听文件变化并实时检查 |
| `--baseline` | `-b` | string | none | 基准报告文件路径 |

## 🔧 使用场景

### 1. 项目初始化检查
```bash
# 检查新项目是否符合标准模板
/project-manager-validate:project-validate --focus structural --threshold 90

# 验证多语言项目配置
/project-manager-validate:project-validate --focus multi-lang --languages typescript,java,python
```

### 2. 代码提交前检查
```bash
# 快速检查关键合规性指标
/project-manager-validate:project-validate --focus structural,quality --report summary

# 检查特定模块的熵管理情况
/project-manager-validate:project-validate ./services/user-service --focus entropy
```

### 3. 定期项目健康检查
```bash
# 生成完整的项目合规性报告
/project-manager-validate:project-validate --report full --output weekly-compliance.md

# 对比历史数据，查看趋势
/project-manager-validate:project-validate --baseline last-week-report.md --output comparison.md
```

### 4. CI/CD集成检查
```bash
# 在CI环境中进行严格检查
/project-manager-validate:project-validate --threshold 85 --format json --output compliance.json

# 检查失败时阻止部署
if ! /project-manager-validate:project-validate --threshold 90; then
  echo "合规性检查失败，阻止部署"
  exit 1
fi
```

## 📊 检查维度详解

### 1. 结构合规性检查 (structural)
```bash
# 检查项目架构和目录结构
/project-manager-validate:project-validate --focus structural

# 详细的结构分析
/project-manager-validate:project-validate --focus structural --report detailed
```

**检查内容包括：**
- ✅ 目录结构是否符合标准模板
- ✅ 分层架构的依赖方向是否正确
- ✅ 模块边界是否清晰
- ✅ 配置文件是否完整
- ✅ 命名规范是否统一

### 2. 多语言协作合规性检查 (multi-lang)
```bash
# 检查跨语言协作的一致性
/project-manager-validate:project-validate --focus multi-lang

# 针对特定语言的检查
/project-manager-validate:project-validate --focus multi-lang --languages typescript,java
```

**检查内容包括：**
- ✅ Protobuf接口定义一致性
- ✅ OpenAPI规范完整性
- ✅ 数据模型跨语言对齐
- ✅ 业务术语使用统一性
- ✅ 错误处理模型一致性

### 3. 质量标准合规性检查 (quality)
```bash
# 检查代码质量和测试覆盖率
/project-manager-validate:project-validate --focus quality

# 设置质量标准阈值
/project-manager-validate:project-validate --focus quality --threshold 80
```

**检查内容包括：**
- ✅ 代码复杂度和可维护性
- ✅ 测试覆盖率（单元测试、集成测试）
- ✅ 性能指标达标情况
- ✅ 安全扫描结果
- ✅ 依赖漏洞检查

### 4. 熵管理合规性检查 (entropy)
```bash
# 基于Vibe Coding理论的熵管理检查
/project-manager-validate:project-validate --focus entropy

# 详细的熵分析报告
/project-manager-validate:project-validate --focus entropy --report full
```

**检查内容包括：**
- ✅ 结构熵：依赖关系复杂度
- ✅ 语义熵：命名和概念一致性
- ✅ 行为熵：错误处理统一性
- ✅ 演化熵：变更模式分析

## 📈 输出格式示例

### Summary格式
```
📊 项目合规性检查报告
项目: my-ecommerce-app
总体评分: 82/100 🟡
风险等级: 部分合规

🎯 各维度评分:
• 结构合规性: 85/100 ✅
• 多语言协作: 78/100 ⚠️
• 质量标准: 80/100 ✅
• 熵管理: 85/100 ✅

🚨 需要关注的问题:
• API接口版本不统一 (高优先级)
• 测试覆盖率略低于阈值 (中优先级)
```

### JSON格式
```json
{
  "project": "my-ecommerce-app",
  "timestamp": "2025-12-05T15:30:00Z",
  "overall_score": 82,
  "risk_level": "partial_compliance",
  "dimensions": {
    "structural": {
      "score": 85,
      "status": "compliant",
      "issues": []
    },
    "multi_lang": {
      "score": 78,
      "status": "partial_compliance",
      "issues": [
        {
          "severity": "high",
          "description": "API接口版本不统一",
          "location": "services/api-gateway/",
          "suggestion": "统一使用v1版本API"
        }
      ]
    }
  },
  "recommendations": [
    "统一API接口版本管理",
    "提升测试覆盖率到85%以上"
  ]
}
```

## ⚙️ 配置文件

### .project-compliance.yaml
```yaml
# 项目合规性配置
project:
  name: "my-ecommerce-app"
  type: "multi-language"
  languages: ["typescript", "java", "python", "go"]

# 检查规则配置
rules:
  structural:
    required_layers: ["presentation", "application", "domain", "infrastructure"]
    naming_convention: "strict"
    max_file_size: "5MB"

  multi_lang:
    enforce_protobuf_consistency: true
    enforce_openapi_consistency: true
    glossary_enforcement: "strict"

  quality:
    min_test_coverage: 85
    max_complexity: 10
    security_scan: true

  entropy:
    structural_threshold: 50
    semantic_threshold: 40
    behavioral_threshold: 35
    evolution_threshold: 60

# 输出配置
output:
  default_format: "markdown"
  include_suggestions: true
  severity_threshold: "medium"

# 自动修复配置
auto_fix:
  enabled: true
  fix_naming: true
  fix_formatting: true
  interactive_only: ["architecture"]
```

## 🔍 高级功能

### 1. 监听模式
```bash
# 启动实时监听，文件变化时自动检查
/project-manager-validate:project-validate --watch

# 监听特定目录
/project-manager-validate:project-validate --watch ./services/
```

### 2. 交互式修复
```bash
# 交互式修复发现的问题
/project-manager-validate:project-validate --interactive --fix

# 只针对严重问题进行交互修复
/project-manager-validate:project-validate --interactive --fix --severity critical
```

### 3. 基准对比
```bash
# 与历史报告对比
/project-manager-validate:project-validate --baseline baseline.json --trend-analysis

# 生成趋势报告
/project-manager-validate:project-validate --baseline-report --period 30d
```

## 🚨 错误处理

### 常见错误及解决方案

| 错误类型 | 错误信息 | 解决方案 |
|----------|----------|----------|
| 配置文件错误 | `Configuration file not found` | 创建`.project-compliance.yaml`配置文件 |
| 权限错误 | `Permission denied accessing files` | 检查文件系统权限 |
| 语言不支持 | `Unsupported language: xxx` | 检查支持的语言列表 |
| 阈值错误 | `Invalid threshold value` | 阈值应在0-100之间 |

### 退出码
- `0` - 检查通过，合规性达到阈值
- `1` - 检查未通过，存在不合规问题
- `2` - 配置错误或工具问题
- `3` - 用户中断

## 📚 最佳实践

### 1. 集成到开发流程
```bash
# pre-commit hook
#!/bin/sh
/project-manager-validate:project-validate --threshold 75
```

### 2. CI/CD流水线集成
```yaml
# .github/workflows/compliance.yml
name: Compliance Check
on: [push, pull_request]

jobs:
  compliance:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run compliance check
        run: |
          /project-manager-validate:project-validate --threshold 85 --format json --output compliance.json
      - name: Upload compliance report
        uses: actions/upload-artifact@v3
        with:
          name: compliance-report
          path: compliance.json
```

### 3. 定期检查计划
```bash
# 每周生成详细报告
0 9 * * 1 /project-manager-validate:project-validate --report full --output /reports/weekly-compliance-$(date +\%Y\%m\%d).md

# 每日快速检查
0 18 * * * /project-manager-validate:project-validate --report summary
```

通过使用project-validate命令，开发团队可以确保项目始终保持高标准的工程质量和良好的合规性状态。