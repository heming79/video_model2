# 视频模型对比系统 (PostgreSQL 版本)

本项目是一个视频模型对比系统，使用 PostgreSQL 作为数据库，提供视频模型的排行榜和对比功能。

## 功能特性

- 支持文生视频和图生视频模型的排行榜
- 支持带音频和不带音频的模型分类
- 支持模型对比功能
- 多语言支持（中文/英文）
- 响应式设计，支持多种设备

## 技术栈

- **后端**: Flask, SQLAlchemy, PostgreSQL
- **前端**: HTML, CSS, JavaScript
- **容器化**: Docker

## 快速开始

### 1. 环境要求

- Docker
- Python 3.8+
- pip

### 2. 启动 PostgreSQL 容器

```bash
# 启动 PostgreSQL 容器
docker-compose up -d

# 查看容器状态
docker ps
```

PostgreSQL 容器会在端口 5433 上运行，使用以下配置：
- **用户**: model_analyze
- **密码**: model_anal2026yze
- **数据库**: model_analyze

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 导入数据

```bash
# 导入示例数据
python import_to_postgres.py
```

### 5. 启动服务器

```bash
# 启动开发服务器
python run.py

# 服务器会在 http://127.0.0.1:5000 上运行
```

### 6. 访问系统

- **首页**: http://127.0.0.1:5000/
- **文生视频排行榜**: http://127.0.0.1:5000/leaderboard/t2v
- **图生视频排行榜**: http://127.0.0.1:5000/leaderboard/i2v
- **模型对比**: http://127.0.0.1:5000/compare
- **管理后台**: http://127.0.0.1:5000/admin/login

### 7. 管理后台登录

- **用户名**: admin
- **密码**: admin123

## 数据库配置

系统使用环境变量进行数据库配置，默认配置如下：

```env
# 数据库配置
DB_TYPE=postgresql
DB_HOST=localhost
DB_PORT=5433
DB_USER=model_analyze
DB_PASSWORD=model_anal2026yze
DB_NAME=model_analyze

# 应用配置
SECRET_KEY=video_model_analyze_secret_key

# 浏览器配置
SCRAPE_TIMEOUT=30
SELENIUM_HEADLESS=true
```

## 数据结构

### 主要数据表

1. **users** - 用户表
2. **providers** - 模型提供商表
3. **models** - 模型表
4. **leaderboard_entries** - 排行榜条目表
5. **compare_data** - 对比数据表

### 数据关系

- **providers** 与 **models** 是一对多关系
- **models** 与 **leaderboard_entries** 是一对多关系
- **models** 与 **compare_data** 是一对多关系

## 自动化测试

```bash
# 运行自动化测试
python test_postgres_migration.py
```

测试会验证以下内容：
- 数据库连接
- 数据完整性
- API 接口
- 页面加载
- 数据一致性

## 部署到生产环境

1. 修改 `config.py` 中的配置，设置 `DEBUG = False`
2. 使用 WSGI 服务器（如 Gunicorn）运行应用
3. 配置反向代理（如 Nginx）
4. 设置环境变量管理敏感信息

## 常见问题

### 端口 5433 被占用

如果端口 5433 被占用，可以修改 `docker-compose.yml` 文件中的端口映射：

```yaml
ports:
  - "5434:5432"  # 修改为其他端口
```

同时修改 `.env` 文件中的 `DB_PORT` 配置。

### 数据库连接失败

1. 检查 PostgreSQL 容器是否正在运行
2. 检查网络连接
3. 检查数据库配置是否正确

### 页面加载缓慢

1. 检查服务器资源使用情况
2. 优化数据库查询
3. 考虑使用缓存

## 许可证

MIT License

## 联系方式

如有问题，请联系项目维护者。