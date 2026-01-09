#!/bin/bash
# 批量存储微信文章到 AI-Clone 知识库
# 使用 Claude CLI 和 MCP Memory Service

JSONL_FILE="scripts/batch_articles/new_articles_20260107_08.jsonl"
LOG_FILE="scripts/batch_articles/storage.log"

echo "========================================" | tee -a "$LOG_FILE"
echo "开始批量存储: $(date)" | tee -a "$LOG_FILE"
echo "========================================" | tee -a "$LOG_FILE"

# 统计文章数量
TOTAL=$(wc -l < "$JSONL_FILE")
echo "共 $TOTAL 篇文章待存储" | tee -a "$LOG_FILE"

# 由于 MCP Memory Service 需要通过 Claude 调用
# 这里生成 Python 脚本来执行批量存储
cat > scripts/batch_articles/exec_store.py << 'PYEOF'
#!/usr/bin/env python3
import json
import sys
from pathlib import Path

# 读取文章
jsonl_file = Path("scripts/batch_articles/new_articles_20260107_08.jsonl")
articles = []

with open(jsonl_file, "r") as f:
    for line in f:
        articles.append(json.loads(line))

print(f"读取到 {len(articles)} 篇文章")
print("\n需要通过 Claude MCP Memory Service 存储")
print("建议使用: claude -p -- '批量存储这些文章'")
PYEOF

python3 scripts/batch_articles/exec_store.py | tee -a "$LOG_FILE"

echo "========================================" | tee -a "$LOG_FILE"
echo "准备就绪，等待 MCP Memory Service 调用" | tee -a "$LOG_FILE"
echo "========================================" | tee -a "$LOG_FILE"
