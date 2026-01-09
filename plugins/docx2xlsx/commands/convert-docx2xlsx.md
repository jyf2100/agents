---
name: convert-docx2xlsx
description: 将Word文档(.docx)转换为Excel工作簿(.xlsx)，支持表格数据提取和结构化输出
usage: /convert-docx2xlsx <input_file> [options]
examples:
  - /convert-docx2xlsx document.docx
  - /convert-docx2xlsx *.docx --output-dir ./results
  - /convert-docx2xlsx report.docx --preserve-format --sheet-name "Data"
---

# Word转Excel转换命令

## 命令语法

```bash
/convert-docx2xlsx <input_path> [options]
```

### 参数说明

#### 必需参数
- `input_path` - 输入的Word文档路径（支持文件或目录）

#### 可选参数
- `--output-dir <path>` - 输出目录路径（默认：./output）
- `--preserve-format` - 保持原有格式信息
- `--sheet-name <name>` - 指定工作表名称
- `--extract-tables-only` - 仅提取表格数据
- `--include-headers` - 包含表头信息
- `--merge-cells` - 合并相同内容的单元格
- `--auto-width` - 自动调整列宽

## 执行流程

### 第一阶段：文档分析
1. **文件验证**
   - 检查输入文件存在性
   - 验证文件格式为.docx
   - 确认文件读取权限

2. **内容分析**
   - 扫描文档结构
   - 识别表格、段落、列表
   - 分析数据复杂度

### 第二阶段：数据提取
1. **表格数据提取**
   - 定位所有表格元素
   - 提取单元格内容
   - 处理合并单元格
   - 保存格式信息

2. **文本数据处理**
   - 提取段落文本
   - 识别列表结构
   - 处理特殊格式
   - 转换为结构化数据

### 第三阶段：Excel创建
1. **工作簿初始化**
   - 创建新的Excel工作簿
   - 设置工作表名称
   - 配置基本格式

2. **数据填充**
   - 填充提取的表格数据
   - 应用格式信息
   - 设置列宽和样式
   - 处理特殊字符

### 第四阶段：质量检查
1. **数据验证**
   - 检查数据完整性
   - 验证格式正确性
   - 确认文件可打开性

2. **输出确认**
   - 保存Excel文件
   - 生成处理报告
   - 清理临时文件

## 使用示例

### 基础转换
```bash
/convert-docx2xlsx report.docx
```
将report.docx转换为Excel，保存到./output目录

### 批量转换
```bash
/convert-docx2xlsx *.docx --output-dir ./converted
```
转换当前目录下所有.docx文件到./converted目录

### 格式保持转换
```bash
/convert-docx2xlsx document.docx --preserve-format --auto-width
```
转换并保持原有格式，自动调整列宽

### 仅表格数据
```bash
/convert-docx2xlsx report.docx --extract-tables-only --include-headers
```
仅提取表格数据并包含表头

## 输出结果

### 成功输出
- 转换后的Excel文件
- 处理统计报告
- 数据质量评估
- 警告和错误信息

### 文件命名规则
- 单文件：`原文件名.xlsx`
- 多文件：`原文件名_转换.xlsx`
- 批量处理：按原文件名分别转换

## 错误处理

### 常见错误类型
1. **文件访问错误** - 文件不存在或权限不足
2. **格式错误** - 非标准.docx格式文件
3. **内容复杂** - 文档结构过于复杂
4. **输出错误** - 输出目录不可写

### 错误恢复
- 跳过问题文件继续处理
- 提供详细错误信息
- 建议解决方案
- 生成错误报告

## 性能优化

### 大文件处理
- 分块读取和处理
- 内存使用优化
- 进度跟踪显示

### 批量处理优化
- 并行处理多个文件
- 智能资源分配
- 错误隔离机制

## 质量保证

### 数据完整性
- 100%数据提取保证
- 格式信息保持
- 特殊字符处理

### 输出质量
- Excel文件兼容性
- 格式一致性
- 可读性优化

这个命令确保高质量的Word到Excel转换，适用于各种文档处理场景。