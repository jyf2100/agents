# Verdaccio 内网 npm 仓库部署指南

## 文档信息

| 项目 | 内容 |
|------|------|
| **文档版本** | v1.0 |
| **创建日期** | 2025-12-26 |
| **适用环境** | 内网环境，需要访问外网 npm registry |
| **目标读者** | DevOps 工程师、系统管理员 |

---

## 目录

1. [架构说明](#1-架构说明)
2. [环境要求](#2-环境要求)
3. [安装方式一：npm 全局安装](#3-安装方式一npm-全局安装)
4. [安装方式二：Docker 部署（推荐）](#4-安装方式二docker-部署推荐)
5. [配置说明](#5-配置说明)
6. [内网机器配置](#6-内网机器配置)
7. [验证测试](#7-验证测试)
8. [高级配置](#8-高级配置)
9. [日常运维](#9-日常运维)
10. [故障排查](#10-故障排查)

---

## 1. 架构说明

### 1.1 工作原理

```
┌─────────────────────────────────────────────────────────────┐
│                        内网环境                              │
│                                                             │
│   ┌──────────────┐         ┌─────────────────┐             │
│   │  内网开发机   │────────▶│   Verdaccio     │             │
│   │  (npm/npx)   │         │   (4873端口)    │             │
│   └──────────────┘         └────────┬────────┘             │
│                                      │                      │
│                              命中缓存?                       │
│                               │     │                       │
│                              是    否                       │
│                               │     │                       │
│                               │     ▼                       │
│                               │  ┌─────────────┐           │
│                               │  │  外网 Proxy  │           │
│                               │  │ (npmjs.org)  │           │
│                               │  └─────────────┘           │
│                               │     │                      │
│                               ▼     ▼                      │
│                        ┌────────────────┐                  │
│                        │  返回包给用户   │                  │
│                        └────────────────┘                  │
└─────────────────────────────────────────────────────────────┘
```

### 1.2 核心特性

| 特性 | 说明 |
|------|------|
| **智能缓存** | 首次从外网拉取，后续直接返回缓存 |
| **透明代理** | 用户无感知，就像使用官方 registry |
| **访问控制** | 可配置读写权限，支持用户认证 |
| **Web UI** | 提供包管理的可视化界面 |
| **轻量部署** | 资源占用少，易于维护 |

---

## 2. 环境要求

### 2.1 硬件要求

| 资源 | 最低配置 | 推荐配置 |
|------|----------|----------|
| CPU | 2 核 | 4 核+ |
| 内存 | 2 GB | 4 GB+ |
| 磁盘 | 50 GB | 200 GB+（根据包量） |

### 2.2 软件要求

| 软件 | 版本要求 |
|------|----------|
| Node.js | >= 14.x |
| npm | >= 6.x |
| Docker | >= 20.x（Docker 部署） |
| Docker Compose | >= 2.x（Docker 部署） |

### 2.3 网络要求

- **Verdaccio 服务器**：需要能访问外网 `https://registry.npmjs.org/`
- **内网客户端**：需要能访问 Verdaccio 服务器 `http://verdaccio-server:4873`
- **防火墙规则**：开放 4873 端口

---

## 3. 安装方式一：npm 全局安装

### 3.1 安装 Node.js 和 npm

```bash
# CentOS/RHEL
sudo yum install -y nodejs npm

# Ubuntu/Debian
sudo apt-get update
sudo apt-get install -y nodejs npm

# 验证安装
node --version
npm --version
```

### 3.2 全局安装 Verdaccio

```bash
# 安装 Verdaccio
npm install -g verdaccio

# 验证安装
verdaccio --version
```

### 3.3 创建配置文件

```bash
# 创建配置目录
mkdir -p ~/.config/verdaccio

# 创建配置文件（参考第 5 节配置说明）
vim ~/.config/verdaccio/config.yaml
```

### 3.4 启动 Verdaccio

```bash
# 直接启动（前台运行）
verdaccio

# 后台运行
nohup verdaccio > /var/log/verdaccio.log 2>&1 &

# 使用 PM2 管理（推荐）
npm install -g pm2
pm2 start verdaccio --name npm-registry
pm2 save
pm2 startup
```

### 3.5 配置系统服务（可选）

```bash
# 创建 systemd 服务文件
sudo vim /etc/systemd/system/verdaccio.service
```

```ini
[Unit]
Description=Verdaccio npm registry
After=network.target

[Service]
Type=simple
User=your-user
WorkingDirectory=/home/your-user
ExecStart=/usr/bin/verdaccio
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# 启动服务
sudo systemctl daemon-reload
sudo systemctl enable verdaccio
sudo systemctl start verdaccio
sudo systemctl status verdaccio
```

---

## 4. 安装方式二：Docker 部署（推荐）

### 4.1 安装 Docker

```bash
# CentOS/RHEL
sudo yum install -y docker
sudo systemctl start docker
sudo systemctl enable docker

# Ubuntu/Debian
curl -fsSL https://get.docker.com | bash

# 验证安装
docker --version
```

### 4.2 创建工作目录

```bash
# 创建项目目录
mkdir -p /opt/verdaccio
cd /opt/verdaccio

# 创建配置文件目录
mkdir -p config

# 创建配置文件
vim config/config.yaml
```

### 4.3 准备配置文件

**配置文件内容**：参考第 5 节完整配置

```bash
# 复制第 5 节的配置内容到 config/config.yaml
```

### 4.4 使用 Docker Compose 部署

创建 `docker-compose.yml`：

```yaml
version: '3.8'

services:
  verdaccio:
    image: verdaccio/verdaccio:5.29.0
    container_name: npm-registry
    ports:
      - "4873:4873"
    volumes:
      - ./config/config.yaml:/verdaccio/config/config.yaml:ro
      - verdaccio-storage:/verdaccio/storage
      - verdaccio-plugins:/verdaccio/plugins
    environment:
      - VERDACCIO_PORT=4873
      - NODE_ENV=production
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "wget", "--spider", "-q", "http://localhost:4873/-/ping"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"

volumes:
  verdaccio-storage:
    driver: local
  verdaccio-plugins:
    driver: local
```

### 4.5 启动服务

```bash
# 启动
docker-compose up -d

# 查看日志
docker-compose logs -f verdaccio

# 查看状态
docker-compose ps

# 停止
docker-compose down

# 重启
docker-compose restart
```

### 4.6 验证容器运行

```bash
# 检查容器状态
docker ps | grep verdaccio

# 进入容器
docker exec -it npm-registry sh

# 查看日志
docker logs -f npm-registry
```

---

## 5. 配置说明

### 5.1 完整配置文件

**文件位置**：`/opt/verdaccio/config/config.yaml`

```yaml
# ==================== 基础配置 ====================

# 存储路径（Docker 部署时映射到 volume）
storage: /verdaccio/storage

# Web UI 配置
web:
  enable: true
  title: "公司内部 npm 仓库"
  logo: logo.png
  sort_packages: asc

# 监听配置
listen: 0.0.0.0:4873

# ==================== 外网代理配置 ====================

uplinks:
  npmjs:
    url: https://registry.npmjs.org/
    timeout: 60s
    maxage: 30d
    cache: true
    strict_ssl: true
    maxsockets: 40
    failover: false

  npmmirror:
    url: https://registry.npmmirror.com/
    timeout: 60s
    maxage: 30d
    cache: true
    strict_ssl: true
    maxsockets: 20
    failover: true

# ==================== 包权限配置 ====================

packages:
  # 公司内部作用域包
  '@your-company/*':
    access: $all
    publish: $authenticated
    unpublish: $authenticated
    proxy: npmjs npmmirror

  # 所有其他包
  '**':
    access: $all
    publish: $authenticated
    unpublish: $authenticated
    proxy: npmjs npmmirror

# ==================== 认证配置 ====================

auth:
  htpasswd:
    file: /verdaccio/htpasswd
    max_users: -1
    # 禁止自助注册，需管理员创建用户

# ==================== 安全配置 ====================

security:
  api:
    legacy: true
  webhook:
    type: none

# ==================== 日志配置 ====================

log:
  type: stdout
  format: pretty
  level: http

# ==================== 性能配置 ====================

# 请求体大小限制
max_body_size: 10mb

# 并发请求数
i18n:
  locales:
    - zh-CN
    - en-US

# ==================== 插件配置（可选）====================

# plugins:
#   - verdaccio-audit
#   - verdaccio-aws-s3-storage
```

### 5.2 配置项详解

#### uplinks 配置

| 参数 | 说明 | 推荐值 |
|------|------|--------|
| `url` | 外网 registry 地址 | 官方或镜像源 |
| `timeout` | 请求超时时间 | 60s |
| `maxage` | 缓存有效期 | 30d（30天） |
| `cache` | 是否缓存 | true |
| `maxsockets` | 最大并发连接数 | 40 |
| `failover` | 是否作为备用源 | true/false |

#### packages 配置

| 参数 | 说明 | 可选值 |
|------|------|--------|
| `access` | 访问权限 | `$all`, `$authenticated`, `$anonymous` |
| `publish` | 发布权限 | `$authenticated`, `具体用户名` |
| `unpublish` | 删除权限 | `$authenticated`, `具体用户名` |
| `proxy` | 代理源 | uplinks 名称 |

---

## 6. 内网机器配置

### 6.1 配置 npm registry

```bash
# 方式一：命令行配置
npm config set registry http://verdaccio-server:4873/

# 方式二：使用 .npmrc 文件（推荐）
cat > ~/.npmrc << 'EOF'
registry=http://verdaccio-server:4873/
strict-ssl=false
fetch-retries=3
fetch-retry-mintimeout=10000
fetch-retry-maxtimeout=60000
EOF
```

### 6.2 全局配置（所有用户）

```bash
# 创建全局配置文件
sudo vim /etc/npmrc
```

```
registry=http://verdaccio-server:4873/
strict-ssl=false
```

### 6.3 验证配置

```bash
# 查看 registry 配置
npm config get registry

# 测试连通性
npm ping
# 预期输出：Ping success: http://verdaccio-server:4873/

# 查看配置
npm config list
```

### 6.4 配置企业内部包作用域

```bash
# 配置公司作用域包使用内网 registry
npm config set @your-company:registry http://verdaccio-server:4873/
```

---

## 7. 验证测试

### 7.1 基础功能测试

```bash
# 1. 测试安装公共包（首次会从外网拉取）
npm install lodash
time npm install express

# 2. 测试安装作用域包
npm install @types/node

# 3. 测试 npx（核心功能）
npx create-react-app my-test-app
npx typescript --version

# 4. 测试搜索
npm search lodash
```

### 7.2 性能测试

```bash
# 测试缓存命中速度（第二次安装应该很快）
time npm install lodash

# 测试并发安装
npm install lodash express react vue --save
```

### 7.3 访问 Web UI

```
浏览器访问：http://verdaccio-server:4873/
```

Web UI 功能：
- 浏览已缓存的包
- 查看包的详细信息
- 搜索包
- 管理用户和权限

---

## 8. 高级配置

### 8.1 配置用户认证

```bash
# 添加用户
npm adduser --registry http://verdaccio-server:4873/

# 按提示输入：
# Username: admin
# Password: ******
# Email: admin@your-company.com

# 验证登录
npm whoami --registry http://verdaccio-server:4873/
```

### 8.2 配置 HTTPS（可选）

```bash
# 使用 Nginx 反向代理
sudo vim /etc/nginx/conf.d/verdaccio.conf
```

```nginx
server {
    listen 443 ssl;
    server_name npm.your-company.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    location / {
        proxy_pass http://localhost:4873;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### 8.3 配置备份

```bash
# 创建备份脚本
vim /opt/verdaccio/backup.sh
```

```bash
#!/bin/bash
BACKUP_DIR="/backup/verdaccio"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# 备份存储数据
tar czf $BACKUP_DIR/verdaccio-storage-$DATE.tar.gz \
  /var/lib/docker/volumes/verdaccio-verdaccio-storage/_data

# 备份配置文件
cp /opt/verdaccio/config/config.yaml $BACKUP_DIR/config-$DATE.yaml

# 保留最近 30 天的备份
find $BACKUP_DIR -name "*.tar.gz" -mtime +30 -delete
```

```bash
# 添加定时任务
crontab -e

# 每天凌晨 2 点备份
0 2 * * * /opt/verdaccio/backup.sh
```

---

## 9. 日常运维

### 9.1 监控命令

```bash
# 查看容器状态
docker-compose ps

# 查看日志
docker-compose logs -f verdaccio

# 查看资源占用
docker stats npm-registry

# 查看存储使用
du -sh /var/lib/docker/volumes/verdaccio-verdaccio-storage/_data

# 查看缓存的包数量
find /var/lib/docker/volumes/verdaccio-verdaccio-storage/_data -type d | wc -l
```

### 9.2 清理缓存（谨慎）

```bash
# 清理 30 天前未访问的包
find /verdaccio/storage -type d -atime +30 -exec rm -rf {} +

# 或重新创建 volume（完全清空）
docker-compose down
docker volume rm verdaccio_verdaccio-storage
docker-compose up -d
```

### 9.3 升级 Verdaccio

```bash
# 拉取最新镜像
docker pull verdaccio/verdaccio:latest

# 重新创建容器
docker-compose down
docker-compose up -d

# 验证版本
docker exec npm-registry verdaccio --version
```

### 9.4 数据迁移

```bash
# 导出现有数据
docker run --rm \
  -v verdaccio_verdaccio-storage:/data \
  -v $(pwd):/backup \
  alpine tar czf /backup/verdaccio-backup.tar.gz /data

# 导入到新服务器
docker run --rm \
  -v verdaccio_verdaccio-storage:/data \
  -v $(pwd):/backup \
  alpine tar xzf /backup/verdaccio-backup.tar.gz
```

---

## 10. 故障排查

### 10.1 常见问题

#### 问题1：无法连接到 registry

```bash
# 检查 Verdaccio 服务状态
docker-compose ps

# 检查端口监听
netstat -tlnp | grep 4873

# 检查防火墙
sudo firewall-cmd --list-all
sudo firewall-cmd --add-port=4873/tcp --permanent
sudo firewall-cmd --reload
```

#### 问题2：包下载失败

```bash
# 检查外网连通性（在 Verdaccio 服务器上）
curl -I https://registry.npmjs.org/

# 检查代理配置
docker exec npm-registry cat /verdaccio/config/config.yaml

# 查看详细日志
docker-compose logs verdaccio | grep ERROR
```

#### 问题3：认证失败

```bash
# 重置密码
npm login --registry http://verdaccio-server:4873/

# 检查 htpasswd 文件
docker exec npm-registry cat /verdaccio/htpasswd
```

### 10.2 日志分析

```bash
# 实时日志
docker-compose logs -f verdaccio

# 错误日志
docker-compose logs verdaccio | grep -i error

# 访问日志
docker-compose logs verdaccio | grep http

# 导出日志
docker-compose logs verdaccio > verdaccio.log
```

### 10.3 性能调优

```yaml
# config.yaml 性能优化配置

# 增加并发
uplinks:
  npmjs:
    maxsockets: 100

# 延长缓存
    maxage: 90d

# 调整日志级别
log:
  level: warn
```

---

## 附录

### A. 配置文件模板

```bash
# 最小化配置模板
cat > config.yaml << 'EOF'
storage: /verdaccio/storage
uplinks:
  npmjs:
    url: https://registry.npmjs.org/
packages:
  '@*/*':
    access: $all
    proxy: npmjs
  '**':
    access: $all
    proxy: npmjs
log:
  type: stdout
  format: pretty
EOF
```

### B. 快速部署脚本

```bash
#!/bin/bash
# quick-deploy.sh

VERDACCIO_DIR="/opt/verdaccio"
REGISTRY_SERVER="your-verdaccio-server"

# 创建目录
mkdir -p $VERDACCIO_DIR/config
cd $VERDACCIO_DIR

# 创建配置文件
cat > config/config.yaml << 'EOF'
storage: /verdaccio/storage
uplinks:
  npmjs:
    url: https://registry.npmjs.org/
packages:
  '**':
    access: $all
    proxy: npmjs
EOF

# 创建 docker-compose.yml
cat > docker-compose.yml << 'EOF'
version: '3.8'
services:
  verdaccio:
    image: verdaccio/verdaccio:5.29.0
    container_name: npm-registry
    ports:
      - "4873:4873"
    volumes:
      - ./config/config.yaml:/verdaccio/config/config.yaml:ro
      - verdaccio-storage:/verdaccio/storage
    restart: unless-stopped

volumes:
  verdaccio-storage:
EOF

# 启动
docker-compose up -d

echo "Verdaccio 部署完成！"
echo "Registry 地址: http://$REGISTRY_SERVER:4873/"
```

### C. 内网客户端配置脚本

```bash
#!/bin/bash
# client-config.sh

REGISTRY_SERVER="your-verdaccio-server"

# 配置 npm
npm config set registry http://$REGISTRY_SERVER:4873/
npm config set strict-ssl=false

# 验证
echo "=== 配置完成 ==="
npm config get registry
npm ping
```

---

## 变更记录

| 版本 | 日期 | 变更内容 | 作者 |
|------|------|----------|------|
| v1.0 | 2025-12-26 | 初始版本 | - |

---

## 参考资料

- [Verdaccio 官方文档](https://verdaccio.org/docs/)
- [Docker Hub - Verdaccio](https://hub.docker.com/r/verdaccio/verdaccio)
- [npm 配置文档](https://docs.npmjs.com/cli/v9/using-npm/config)
