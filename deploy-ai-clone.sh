#!/bin/bash

# AI分身部署脚本
echo "🚀 开始部署AI分身Skill..."

# 颜色定义
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# 检查必要条件
echo -e "${YELLOW}检查部署环境...${NC}"

# 1. 检查Claude CLI
if ! command -v claude &> /dev/null; then
    echo -e "${RED}❌ 错误：未找到Claude CLI${NC}"
    echo "请先安装Claude Code：https://claude.ai/download"
    exit 1
fi
echo -e "${GREEN}✅ Claude CLI已安装${NC}"

# 2. 创建必要目录
echo -e "${YELLOW}创建目录结构...${NC}"
mkdir -p ~/.ai-clone/knowledge/{decisions,principles,experiences,patterns,thoughts}
mkdir -p ~/.ai-clone/sessions
echo -e "${GREEN}✅ 知识库目录已创建${NC}"

# 3. 验证Skill文件
echo -e "${YELLOW}验证Skill文件...${NC}"
SKILL_DIR="./skills/ai-clone"
if [ ! -d "$SKILL_DIR" ]; then
    echo -e "${RED}❌ 错误：Skill目录不存在${NC}"
    exit 1
fi

# 检查必要文件
required_files=("SKILL.md" "metadata.json")
for file in "${required_files[@]}"; do
    if [ ! -f "$SKILL_DIR/$file" ]; then
        echo -e "${RED}❌ 错误：缺少文件 $file${NC}"
        exit 1
    fi
done
echo -e "${GREEN}✅ Skill文件验证通过${NC}"

# 4. 安装Python依赖
echo -e "${YELLOW}检查Python依赖...${NC}"
python3 -c "import json, pathlib, datetime" 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Python依赖缺失${NC}"
    echo "正在安装依赖..."
    pip3 install --user pathlib2 2>/dev/null
else
    echo -e "${GREEN}✅ Python依赖已满足${NC}"
fi

# 5. 创建配置文件
echo -e "${YELLOW}创建配置文件...${NC}"
cat > ~/.ai-clone/config.json << 'EOF'
{
  "personality": {
    "name": "AI Clone",
    "style": "专业、简洁、有建设性",
    "roles": ["技术开发者", "管理者", "创作者"],
    "principles": [
      "技术方案要考虑可维护性和扩展性",
      "团队成长比项目进度更重要",
      "数据驱动的决策更可靠",
      "简单优于复杂，除非必要"
    ]
  },
  "claude_code": {
    "skill_path": "./skills/ai-clone",
    "use_context": true
  },
  "knowledge": {
    "auto_save": true,
    "max_entries": 1000
  }
}
EOF
echo -e "${GREEN}✅ 配置文件已创建${NC}"

# 6. 创建快速启动脚本
echo -e "${YELLOW}创建快速启动脚本...${NC}"
cat > ~/.ai-clone/start.sh << 'EOF'
#!/bin/bash

# AI分身快速启动
echo "🤖 启动AI分身..."

# 进入agents目录
cd /mnt/disk01/workspaces/worksummary/agents

# 使用claude命令并指定skill
claude --skill ./skills/ai-clone "$@"
EOF

chmod +x ~/.ai-clone/start.sh
echo -e "${GREEN}✅ 启动脚本已创建${NC}"

# 7. 创建示例数据
echo -e "${YELLOW}创建示例知识...${NC}"
cat > ~/.ai-clone/knowledge/decisions/example.json << 'EOF'
{
  "title": "微服务架构决策",
  "context": "系统需要支持高并发和快速迭代",
  "options": ["单体架构", "微服务架构", "模块化单体"],
  "decision": "采用微服务架构",
  "rationale": "虽然初期复杂度高，但长期看更有利于团队协作和系统扩展",
  "outcome": "6个月后系统稳定，团队开发效率提升40%",
  "timestamp": "2024-01-01T00:00:00"
}
EOF

cat > ~/.ai-clone/knowledge/principles/example.json << 'EOF'
{
  "principle": "代码审查制度",
  "description": "所有代码必须经过同行审查才能合并到主分支",
  "examples": "技术方案评审、代码质量检查、最佳实践分享",
  "when_apply": "Code Review、架构设计、技术选型",
  "timestamp": "2024-01-01T00:00:00"
}
EOF
echo -e "${GREEN}✅ 示例知识已创建${NC}"

# 8. 创建快捷命令
echo -e "${YELLOW}创建快捷命令...${NC}"
if ! grep -q "alias ai-clone" ~/.bashrc; then
    echo "" >> ~/.bashrc
    echo "# AI Clone快捷命令" >> ~/.bashrc
    echo "alias ai-clone='~/.ai-clone/start.sh'" >> ~/.bashrc
    echo "alias ai-clone-remember='~/.ai-clone/start.sh \"\\n/ai-clone remember\"'" >> ~/.bashrc
    echo "alias ai-clone-query='~/.ai-clone/start.sh \"\\n/ai-clone query\"'" >> ~/.bashrc
fi
echo -e "${GREEN}✅ 快捷命令已添加${NC}"

# 9. 测试部署
echo -e "${YELLOW}测试部署...${NC}"
cd /mnt/disk01/workspaces/worksummary/agents

# 简单测试claude命令
echo "test" | claude --help > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Claude CLI测试通过${NC}"
else
    echo -e "${YELLOW}⚠️  Claude CLI可能需要额外配置${NC}"
fi

# 10. 完成
echo ""
echo -e "${GREEN}🎉 AI分身部署完成！${NC}"
echo ""
echo -e "${YELLOW}使用方法：${NC}"
echo "1. 重新加载shell: source ~/.bashrc"
echo "2. 启动AI分身: ai-clone"
echo "3. 记录经验: ai-clone-remember"
echo "4. 查询知识: ai-clone-query"
echo ""
echo -e "${YELLOW}或者在Claude Code中直接使用：${NC}"
echo "/ai-clone remember [type]"
echo "/ai-clone query [关键词]"
echo ""
echo -e "${GREEN}开始记录你的第一个经验吧！${NC}"