# entropy-analysis - 熵管理分析命令

> 基于Vibe Coding熵管理理论的专门分析工具，计算和监控项目的多维度熵指标

## 🧠 熵管理理论背景

基于《Vibe Coding 下个阶段：代码的"熵管理"》理论，系统化分析项目的四个熵维度：

| 熵维度 | 定义 | 管理目标 |
|--------|------|----------|
| **结构熵** | 分层、依赖、演化路径的有序程度 | 保持清晰的架构层次和依赖方向 |
| **语义熵** | 业务概念、状态、领域模型的一致性 | 统一术语和单一真相 |
| **行为熵** | 系统行为的一致性和可预测性 | 统一错误模型和边界处理 |
| **认知熵** | 所有权、需求、规格的清晰度 | 明确责任和文档 |

## 🚀 命令概览

### 基本语法
```
/project-manager-validate:entropy-analysis [options] [target]
```

### 快速开始
```bash
# 计算项目的总体熵值
/project-manager-validate:entropy-analysis

# 分析特定熵维度
/project-manager-validate:entropy-analysis --dimension structural

# 生成熵热力图
/project-manager-validate:entropy-analysis --heatmap --output entropy-heatmap.html

# 追踪熵变化趋势
/project-manager-validate:entropy-analysis --trend --period 30d
```

## 📋 命令选项

### 基础选项

| 选项 | 简写 | 类型 | 默认值 | 描述 |
|------|------|------|--------|------|
| `--help` | `-h` | flag | false | 显示帮助信息 |
| `--config` | `-c` | string | `.entropy-config.yaml` | 指定熵配置文件 |

### 分析维度选项

| 选项 | 简写 | 类型 | 默认值 | 描述 |
|------|------|------|--------|------|
| `--dimension` | `-d` | string | all | 指定熵维度：structural,semantic,behavioral,evolution |
| `--modules` | `-m` | string[] | auto | 指定要分析的模块列表 |
| `--exclude` | `-e` | string[] | none | 排除特定模块或文件 |

### 输出选项

| 选项 | 简写 | 类型 | 默认值 | 描述 |
|------|------|------|--------|------|
| `--heatmap` | none | flag | false | 生成熵热力图 |
| `--trend` | `-t` | flag | false | 分析熵变化趋势 |
| `--period` | `-p` | string | 30d | 趋势分析时间周期 |
| `--output` | `-o` | string | stdout | 输出文件路径 |
| `--format` | `-F` | string | text | 输出格式：text,json,html,svg |

### 高级选项

| 选项 | 简写 | 类型 | 默认值 | 描述 |
|------|------|------|--------|------|
| `--baseline` | `-b` | string | none | 基线熵数据文件 |
| `--thresholds` | none | flag | false | 显示各维度的安全阈值 |
| `--recommendations` | `-r` | flag | true | 提供熵减建议 |
| `--deep-scan` | none | flag | false | 深度扫描，更精确但耗时 |

## 🎯 熵维度详解

### 1. 结构熵分析 (Structural Entropy)
```bash
# 分析项目结构熵
/project-manager-validate:entropy-analysis --dimension structural

# 检查依赖关系混乱度
/project-manager-validate:entropy-analysis --dimension structural --deep-scan
```

**分析指标：**
- **依赖方向熵** - 各层级间依赖的混乱程度
- **循环依赖熵** - 强连通子图的规模和分布
- **模块度分布熵** - 模块粒度和边界的清晰度
- **文件组织熵** - 目录结构和文件分布的合理性

**计算方法：**
```python
def calculate_structural_entropy(dependency_graph):
    """
    计算结构熵：基于依赖图的信息熵
    - 计算每个节点的入度和出度分布
    - 分析强连通分量
    - 评估层次结构的清晰度
    """
    pass
```

### 2. 语义熵分析 (Semantic Entropy)
```bash
# 分析语义一致性
/project-manager-validate:entropy-analysis --dimension semantic

# 检查命名规范一致性
/project-manager-validate:entropy-analysis --dimension semantic --glossary-check
```

**分析指标：**
- **命名多样性熵** - 同一概念的命名变体数量
- **状态机一致性熵** - 状态定义的统一程度
- **领域模型清晰度熵** - 业务概念的抽象清晰度
- **术语表符合度** - 与官方术语表的匹配度

**检查内容：**
```yaml
semantic_checks:
  naming_consistency:
    - 检查同一概念的多种命名变体
    - 验证命名约定的遵循情况
    - 识别非标准的缩写和别名

  domain_model:
    - 验证业务概念的统一性
    - 检查状态机定义的一致性
    - 分析领域模型的抽象程度
```

### 3. 行为熵分析 (Behavioral Entropy)
```bash
# 分析系统行为一致性
/project-manager-validate:entropy-analysis --dimension behavioral

# 检查错误处理模式
/project-manager-validate:entropy-analysis --dimension behavioral --error-patterns
```

**分析指标：**
- **错误模型熵** - 错误处理格式的多样性
- **边界处理熵** - 相同边界情况的处理一致性
- **返回格式熵** - API响应结构的统一性
- **业务逻辑熵** - 相似功能的实现差异度

**检查规则：**
```yaml
behavioral_patterns:
  error_handling:
    - 异常类型定义是否统一
    - 错误码和消息格式是否一致
    - 日志记录格式是否标准化

  api_responses:
    - 成功响应的结构是否统一
    - 分页参数是否标准化
    - 状态码使用是否规范
```

### 4. 演化熵分析 (Evolution Entropy)
```bash
# 分析代码演化模式
/project-manager-validate:entropy-analysis --dimension evolution

# 查看变更粒度分布
/project-manager-validate:entropy-analysis --dimension evolution --change-patterns
```

**分析指标：**
- **改动粒度熵** - PR/commit的文件数量分布
- **模块触达熵** - 各模块被修改的频率分布
- **改动类型熵** - feature/refactor/bugfix的混合度
- **时间分布熵** - 代码提交的时间模式

**数据来源：**
```bash
# 从Git历史分析演化模式
git log --stat --since="30 days ago" --pretty=format:"%H|%an|%s"
git log --numstat --since="30 days ago"
```

## 📊 输出格式示例

### 文本格式输出
```
🧠 项目熵分析报告
项目: my-ecommerce-app
时间: 2025-12-05T15:30:00Z

📊 熵指标概览:
┌─────────────────┬──────────┬─────────┬──────────┐
│ 熵维度          │ 当前值   │ 阈值    │ 状态     │
├─────────────────┼──────────┼─────────┼──────────┤
│ 结构熵          │ 45.2     │ 50.0    │ ✅ 健康   │
│ 语义熵          │ 38.7     │ 40.0    │ ✅ 健康   │
│ 行为熵          │ 42.1     │ 35.0    │ ⚠️ 警告   │
│ 演化熵          │ 58.3     │ 60.0    │ ✅ 健康   │
└─────────────────┴──────────┴─────────┴──────────┘

🔍 详细分析:

📐 结构熵分析 (45.2/50.0)
• 依赖方向清晰度: 95%
• 循环依赖: 0个
• 模块边界清晰度: 88%

💭 语义熵分析 (38.7/40.0)
• 命名一致性: 92%
• 术语表符合度: 89%
• 状态机统一性: 95%

⚡ 行为熵分析 (42.1/35.0) ⚠️
• 错误处理统一性: 78% (需要改进)
• API响应一致性: 82%
• 边界处理统一性: 85%

🔄 演化熵分析 (58.3/60.0)
• 改动粒度分布: 健康
• 模块修改频率: 均衡
• 变更类型比例: 合理

💡 熵减建议:
1. 统一错误处理模式，减少行为熵
2. 标准化API响应格式
3. 建立错误码管理机制
```

### 热力图输出 (HTML)
```html
<!-- entropy-heatmap.html -->
<!DOCTYPE html>
<html>
<head>
    <title>项目熵热力图</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body>
    <div class="heatmap-container">
        <h2>模块熵分布热力图</h2>
        <canvas id="entropyHeatmap"></canvas>
    </div>

    <div class="metrics-panel">
        <h3>熵指标趋势</h3>
        <canvas id="trendChart"></canvas>
    </div>
</body>
</html>
```

### JSON格式输出
```json
{
  "project": "my-ecommerce-app",
  "timestamp": "2025-12-05T15:30:00Z",
  "overall_entropy_score": 46.1,
  "dimensions": {
    "structural": {
      "score": 45.2,
      "threshold": 50.0,
      "status": "healthy",
      "metrics": {
        "dependency_clarity": 0.95,
        "circular_dependencies": 0,
        "module_boundary_clarity": 0.88
      }
    },
    "semantic": {
      "score": 38.7,
      "threshold": 40.0,
      "status": "healthy",
      "metrics": {
        "naming_consistency": 0.92,
        "glossary_compliance": 0.89,
        "state_machine_consistency": 0.95
      }
    },
    "behavioral": {
      "score": 42.1,
      "threshold": 35.0,
      "status": "warning",
      "metrics": {
        "error_handling_consistency": 0.78,
        "api_response_consistency": 0.82,
        "boundary_handling_consistency": 0.85
      }
    },
    "evolution": {
      "score": 58.3,
      "threshold": 60.0,
      "status": "healthy",
      "metrics": {
        "change_granularity_distribution": 0.76,
        "module_touch_distribution": 0.82,
        "change_type_mix": 0.71
      }
    }
  },
  "recommendations": [
    {
      "priority": "high",
      "dimension": "behavioral",
      "description": "统一错误处理模式",
      "impact": "可降低行为熵8-12点",
      "actions": ["建立错误码标准", "统一异常处理中间件", "标准化错误日志格式"]
    }
  ]
}
```

## ⚙️ 配置文件

### .entropy-config.yaml
```yaml
# 熵分析配置
project:
  name: "my-ecommerce-app"
  type: "multi-language"
  modules: ["user-service", "order-service", "product-service", "api-gateway"]

# 熵阈值配置
thresholds:
  structural:
    max: 50.0
    warning: 45.0
  semantic:
    max: 40.0
    warning: 35.0
  behavioral:
    max: 35.0
    warning: 30.0
  evolution:
    max: 60.0
    warning: 55.0

# 分析规则配置
analysis_rules:
  structural:
    check_circular_dependencies: true
    max_dependency_depth: 5
    module_boundary_strictness: "strict"

  semantic:
    glossary_file: "docs/glossary.yaml"
    naming_convention: "strict"
    allow_aliases: false

  behavioral:
    error_pattern_file: "config/error-patterns.yaml"
    api_response_schema: "schemas/api-response.json"
    check_boundary_consistency: true

  evolution:
    git_history_days: 30
    min_commits_for_analysis: 10
    ignore_merge_commits: true

# 输出配置
output:
  include_recommendations: true
  heatmap_color_scheme: "viridis"
  trend_smoothing: true
  export_raw_data: false
```

## 🔍 高级功能

### 1. 熵热力图生成
```bash
# 生成交互式热力图
/project-manager-validate:entropy-analysis --heatmap --output entropy-dashboard.html

# 按模块显示热力图
/project-manager-validate:entropy-analysis --heatmap --by-modules --output modules-entropy.html
```

### 2. 趋势分析
```bash
# 分析30天熵变化趋势
/project-manager-validate:entropy-analysis --trend --period 30d

# 生成趋势预测
/project-manager-validate:entropy-analysis --trend --predict --period 90d
```

### 3. 基线对比
```bash
# 与基线数据对比
/project-manager-validate:entropy-analysis --baseline baseline.json --diff

# 生成改进报告
/project-manager-validate:entropy-analysis --baseline baseline.json --improvements
```

### 4. 熵减建议生成
```bash
# 生成详细的熵减建议
/project-manager-validate:entropy-analysis --recommendations --actionable

# 按优先级排序建议
/project-manager-validate:entropy-analysis --recommendations --sort-by impact
```

## 🚨 熵警报系统

### 警报级别
- **🟢 健康** - 所有熵值在安全范围内
- **🟡 警告** - 某个熵值接近阈值，需要关注
- **🟠 警戒** - 熵值超过阈值，需要立即行动
- **🔴 危险** - 多个熵值超标，系统处于高熵状态

### 自动化集成
```bash
# 设置熵监控，每日检查
echo "0 9 * * * /project-manager-validate:entropy-analysis --alert-if critical" | crontab -

# 集成到CI/CD
/project-manager-validate:entropy-analysis --threshold 50 --fail-on-warning
```

## 📚 最佳实践

### 1. 定期监控
```bash
# 每周生成熵报告
/project-manager-validate:entropy-analysis --output weekly-entropy-$(date +\%Y\%m\%d).md

# 每月进行深度分析
/project-manager-validate:entropy-analysis --deep-scan --trend --period 90d
```

### 2. 熵管理流程
1. **识别** - 定期运行熵分析，识别高熵区域
2. **分析** - 深入分析高熵根因
3. **规划** - 制定熵减计划和优先级
4. **执行** - 实施熵减措施
5. **验证** - 验证熵减效果

### 3. 团队协作
- 将熵指标纳入项目健康度dashboard
- 定期review熵趋势，制定改进计划
- 建立熵管理相关的开发规范

通过系统化的熵管理分析，团队可以及时发现和解决项目中的结构性问题，保持代码库的长期健康和可演化性。