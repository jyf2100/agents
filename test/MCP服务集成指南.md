# MCP服务集成指南

> 详细介绍如何为Claude Code添加和配置MCP（Model Context Protocol）服务

## 🎯 MCP概述

### 什么是MCP？
MCP（Model Context Protocol）是一个开放协议，允许AI模型（如Claude）安全地连接外部数据源和工具。通过MCP，Claude可以：

- 🔗 连接外部API和服务
- 🛠️ 使用专用工具和插件
- 📊 访问实时数据和数据库
- 🔄 与外部系统进行双向通信

### MCP服务类型

#### 1. 数据源型MCP
- 数据库连接器（PostgreSQL, MongoDB, Redis）
- 文件系统访问
- 云存储服务（AWS S3, Google Drive）
- API数据获取器

#### 2. 工具型MCP
- 代码执行环境
- 文本处理工具
- 图像处理服务
- 代码质量检查器

#### 3. 通信型MCP
- 邮件客户端（Exchange, Gmail）
- 即时通讯（Slack, Teams）
- 项目管理工具（Jira, GitHub）
- 日志聚合器

## 🔧 安装MCP服务

### 方法1：通过Claude Code安装MCP服务器

```bash
# 安装MCP服务器包
claude code mcp install <server-name>

# 列出可用的MCP服务器
claude code mcp list

# 查看已安装的MCP服务器
claude code mcp list --installed
```

### 方法2：手动配置MCP服务器

#### 步骤1：安装MCP服务器

```bash
# 安装Node.js类型的MCP服务器
npm install -g @modelcontextprotocol/server-filesystem
npm install -g @modelcontextprotocol/server-github
npm install -g @modelcontextprotocol/server-postgres

# 安装Python类型的MCP服务器
pip install mcp-server-sqlite
pip install mcp-server-git
```

#### 步骤2：配置MCP服务器

编辑Claude Code配置文件（通常位于 `~/.claude/config.json`）：

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"],
      "description": "文件系统访问服务"
    },
    "github": {
      "command": "npx",
      "args": ["@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "your_github_token_here"
      },
      "description": "GitHub集成服务"
    },
    "postgres": {
      "command": "npx",
      "args": ["@modelcontextprotocol/server-postgres", "postgresql://user:password@localhost:5432/database"],
      "description": "PostgreSQL数据库服务"
    },
    "slack": {
      "command": "python",
      "args": ["-m", "mcp_server_slack"],
      "env": {
        "SLACK_BOT_TOKEN": "xoxb-your-slack-bot-token",
        "SLACK_APP_TOKEN": "xapp-your-slack-app-token"
      },
      "description": "Slack集成服务"
    }
  }
}
```

## 📋 常用MCP服务器配置

### 1. 文件系统MCP服务器

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["@modelcontextprotocol/server-filesystem", "/home/user/projects"],
      "description": "安全文件系统访问",
      "capabilities": ["read", "write", "list", "search"]
    }
  }
}
```

### 2. GitHub MCP服务器

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_your_personal_access_token"
      },
      "description": "GitHub仓库管理",
      "capabilities": ["repos", "issues", "pulls", "actions"]
    }
  }
}
```

### 3. 数据库MCP服务器

#### PostgreSQL配置
```json
{
  "mcpServers": {
    "postgres": {
      "command": "npx",
      "args": ["@modelcontextprotocol/server-postgres", "postgresql://user:password@localhost:5432/mydb"],
      "description": "PostgreSQL数据库查询",
      "capabilities": ["query", "schema", "tables"]
    }
  }
}
```

#### SQLite配置
```json
{
  "mcpServers": {
    "sqlite": {
      "command": "python",
      "args": ["-m", "mcp_server_sqlite", "/path/to/database.sqlite"],
      "description": "SQLite数据库访问",
      "capabilities": ["query", "schema", "tables"]
    }
  }
}
```

### 4. 邮件MCP服务器

#### Exchange服务器配置
```json
{
  "mcpServers": {
    "exchange": {
      "command": "python",
      "args": ["-m", "mcp_server_exchange"],
      "env": {
        "EXCHANGE_EMAIL": "your-email@company.com",
        "EXCHANGE_PASSWORD": "your-app-password",
        "EXCHANGE_SERVER": "outlook.office365.com"
      },
      "description": "Microsoft Exchange邮件服务",
      "capabilities": ["read", "send", "search", "folders"]
    }
  }
}
```

### 5. 云存储MCP服务器

#### AWS S3配置
```json
{
  "mcpServers": {
    "s3": {
      "command": "python",
      "args": ["-m", "mcp_server_s3"],
      "env": {
        "AWS_ACCESS_KEY_ID": "your_access_key",
        "AWS_SECRET_ACCESS_KEY": "your_secret_key",
        "AWS_DEFAULT_REGION": "us-east-1"
      },
      "description": "AWS S3存储服务",
      "capabilities": ["list", "upload", "download", "delete"]
    }
  }
}
```

## 🚀 开发自定义MCP服务器

### 创建TypeScript MCP服务器

#### 1. 初始化项目

```bash
mkdir my-mcp-server
cd my-mcp-server
npm init -y
npm install @modelcontextprotocol/sdk
npm install --save-dev @types/node typescript tsx
```

#### 2. 创建服务器代码

```typescript
// src/server.ts
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ErrorCode,
  ListToolsRequestSchema,
  McpError,
} from '@modelcontextprotocol/sdk/types.js';

const server = new Server(
  {
    name: 'my-custom-server',
    version: '1.0.0',
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// 定义工具列表
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: 'calculate',
        description: '执行数学计算',
        inputSchema: {
          type: 'object',
          properties: {
            expression: {
              type: 'string',
              description: '要计算的数学表达式',
            },
          },
          required: ['expression'],
        },
      },
      {
        name: 'get_time',
        description: '获取当前时间',
        inputSchema: {
          type: 'object',
          properties: {
            timezone: {
              type: 'string',
              description: '时区（可选）',
            },
          },
        },
      },
    ],
  };
});

// 处理工具调用
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  try {
    if (name === 'calculate') {
      const { expression } = args as { expression: string };

      // 安全的数学表达式计算
      const result = Function('"use strict"; return (' + expression + ')')();

      return {
        content: [
          {
            type: 'text',
            text: `计算结果: ${expression} = ${result}`,
          },
        ],
      };
    }

    if (name === 'get_time') {
      const { timezone } = args as { timezone?: string };
      const now = new Date();

      let timeStr = now.toISOString();
      if (timezone) {
        timeStr = new Intl.DateTimeFormat('en-US', {
          timeZone: timezone,
          dateStyle: 'full',
          timeStyle: 'long',
        }).format(now);
      }

      return {
        content: [
          {
            type: 'text',
            text: `当前时间: ${timeStr}`,
          },
        ],
      };
    }

    throw new McpError(
      ErrorCode.MethodNotFound,
      `Unknown tool: ${name}`
    );
  } catch (error) {
    throw new McpError(
      ErrorCode.InternalError,
      `Tool execution failed: ${error instanceof Error ? error.message : String(error)}`
    );
  }
});

// 启动服务器
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('My MCP Server running on stdio');
}

main().catch((error) => {
  console.error('Server error:', error);
  process.exit(1);
});
```

#### 3. 配置TypeScript

```json
// tsconfig.json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "node",
    "esModuleInterop": true,
    "allowSyntheticDefaultImports": true,
    "strict": true,
    "outDir": "dist"
  }
}
```

#### 4. 添加运行脚本

```json
// package.json
{
  "scripts": {
    "build": "tsc",
    "start": "tsx src/server.ts"
  }
}
```

### 创建Python MCP服务器

#### 1. 初始化项目

```bash
mkdir my-mcp-server
cd my-mcp-server
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install mcp
```

#### 2. 创建服务器代码

```python
# server.py
import asyncio
import json
from datetime import datetime
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# 创建服务器实例
server = Server("my-custom-server")

@server.list_tools()
async def list_tools() -> list[Tool]:
    """返回可用工具列表"""
    return [
        Tool(
            name="calculate",
            description="执行数学计算",
            inputSchema={
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "要计算的数学表达式"
                    }
                },
                "required": ["expression"]
            }
        ),
        Tool(
            name="get_time",
            description="获取当前时间",
            inputSchema={
                "type": "object",
                "properties": {
                    "timezone": {
                        "type": "string",
                        "description": "时区（可选）"
                    }
                }
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """处理工具调用"""
    try:
        if name == "calculate":
            expression = arguments.get("expression")
            if not expression:
                raise ValueError("缺少表达式参数")

            # 安全的数学表达式计算
            allowed_names = {}
            result = eval(expression, {"__builtins__": {}}, allowed_names)

            return [TextContent(type="text", text=f"计算结果: {expression} = {result}")]

        elif name == "get_time":
            timezone = arguments.get("timezone")
            now = datetime.now()

            if timezone:
                import pytz
                tz = pytz.timezone(timezone)
                localized_time = now.astimezone(tz)
                time_str = localized_time.strftime("%Y-%m-%d %H:%M:%S %Z")
            else:
                time_str = now.isoformat()

            return [TextContent(type="text", text=f"当前时间: {time_str}")]

        else:
            raise ValueError(f"未知工具: {name}")

    except Exception as e:
        return [TextContent(type="text", text=f"错误: {str(e)}")]

async def main():
    """启动MCP服务器"""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream)

if __name__ == "__main__":
    asyncio.run(main())
```

## 🔗 集成MCP到Claude Code

### 1. 配置MCP服务器

将自定义MCP服务器添加到Claude Code配置：

```json
{
  "mcpServers": {
    "my-custom-server": {
      "command": "node",
      "args": ["dist/server.js"],
      "cwd": "/path/to/my-mcp-server",
      "description": "自定义MCP服务"
    }
  }
}
```

### 2. 测试MCP连接

```bash
# 重启Claude Code以加载新的MCP服务器
claude code restart

# 检查MCP服务器状态
claude code mcp status

# 测试MCP工具调用
claude code mcp test my-custom-server
```

## 🛠️ MCP最佳实践

### 1. 安全性考虑

```json
{
  "mcpServers": {
    "secure-filesystem": {
      "command": "npx",
      "args": ["@modelcontextprotocol/server-filesystem", "/allowed/path/only"],
      "permissions": {
        "allowedPaths": ["/allowed/path/only"],
        "readOnly": false,
        "maxFileSize": "10MB"
      }
    }
  }
}
```

### 2. 错误处理

```typescript
// 在MCP服务器中实现健壮的错误处理
try {
  const result = await someOperation();
  return { content: [{ type: 'text', text: result }] };
} catch (error) {
  if (error instanceof ValidationError) {
    throw new McpError(ErrorCode.InvalidParams, error.message);
  }
  if (error instanceof AuthenticationError) {
    throw new McpError(ErrorCode.Unauthorized, error.message);
  }
  throw new McpError(ErrorCode.InternalError, '内部服务器错误');
}
```

### 3. 性能优化

```typescript
// 实现缓存机制
const cache = new Map<string, any>();

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const cacheKey = `${request.params.name}:${JSON.stringify(request.params.arguments)}`;

  if (cache.has(cacheKey)) {
    return cache.get(cacheKey);
  }

  const result = await performExpensiveOperation(request);
  cache.set(cacheKey, result);

  // 设置缓存过期
  setTimeout(() => cache.delete(cacheKey), 5 * 60 * 1000); // 5分钟后过期

  return result;
});
```

## 📚 常用MCP服务器资源

### 官方MCP服务器
- [@modelcontextprotocol/server-filesystem](https://github.com/modelcontextprotocol/servers) - 文件系统访问
- [@modelcontextprotocol/server-github](https://github.com/modelcontextprotocol/servers) - GitHub集成
- [@modelcontextprotocol/server-postgres](https://github.com/modelcontextprotocol/servers) - PostgreSQL数据库
- [@modelcontextprotocol/server-sqlite](https://github.com/modelcontextprotocol/servers) - SQLite数据库

### 社区MCP服务器
- [mcp-server-slack](https://github.com/example/mcp-server-slack) - Slack集成
- [mcp-server-jira](https://github.com/example/mcp-server-jira) - Jira项目管理
- [mcp-server-aws](https://github.com/example/mcp-server-aws) - AWS服务集成

## 🔍 故障排除

### 常见问题

1. **MCP服务器启动失败**
   ```bash
   # 检查服务器配置
   claude code mcp validate

   # 查看详细错误日志
   claude code mcp logs my-server-name
   ```

2. **权限错误**
   ```bash
   # 检查文件权限
   ls -la ~/.claude/config.json

   # 修复权限
   chmod 600 ~/.claude/config.json
   ```

3. **环境变量问题**
   ```bash
   # 测试环境变量
   echo $GITHUB_PERSONAL_ACCESS_TOKEN

   # 在配置中明确设置环境变量
   ```

### 调试技巧

```bash
# 启用详细日志
export DEBUG=mcp:*
claude code start

# 测试MCP服务器连接
claude code mcp test

# 查看MCP服务器状态
claude code mcp status --verbose
```

通过以上指南，您可以为Claude Code添加各种MCP服务，大幅扩展其能力和应用场景。