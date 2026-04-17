# Video Model Analysis Platform

一个复刻 Artificial Analysis 视频模型对比网站的完整项目，包含数据抓取、数据库存储、前后端展示和管理后台。

## 项目特性

- 一比一复刻原网站的 UI 布局和交互
- MySQL 8.0.35 数据库持久化存储
- 自动数据抓取模块（T2V、I2V、带音频数据）
- 完整的 RESTful API 接口
- 可视化数据对比图表
- 管理后台（CRUD 操作）
- 完整的自动化测试套件

## 技术栈

| 类别 | 技术 |
|------|------|
| 后端框架 | Flask 3.0 |
| 数据库 | MySQL 8.0.35 |
| ORM | SQLAlchemy 2.0 |
| 前端 | 原生 HTML/CSS/JavaScript |
| 数据抓取 | Selenium + BeautifulSoup |
| 容器化 | Docker + Docker Compose |
| 测试 | pytest |

## 项目结构

```
video_model/
├── app/                          # Flask 应用
│   ├── __init__.py              # 应用工厂
│   ├── models.py                # 数据库模型
│   ├── api/                     # API 蓝图
│   │   ├── __init__.py
│   │   └── routes.py            # API 路由
│   ├── admin/                   # 管理后台蓝图
│   │   ├── __init__.py
│   │   └── routes.py            # 管理后台路由
│   ├── main/                    # 主页面蓝图
│   │   ├── __init__.py
│   │   └── routes.py            # 页面路由
│   └── templates/               # HTML 模板
│       ├── base.html            # 基础模板
│       ├── index.html           # 首页
│       ├── leaderboard.html     # 排行榜页面
│       ├── compare.html         # 对比页面
│       └── admin/
│           └── index.html       # 管理后台
├── scraper/                     # 数据抓取模块
│   ├── __init__.py
│   └── scraper.py               # 爬虫实现
├── tests/                       # 测试套件
│   ├── __init__.py
│   ├── conftest.py              # pytest fixtures
│   ├── test_models.py           # 模型测试
│   ├── test_api.py              # API 测试
│   └── test_scraper.py          # 爬虫测试
├── docker/
│   └── mysql/
│       └── init/
│           └── 01_init.sql      # 数据库初始化脚本
├── docker-compose.yml           # Docker 编排
├── requirements.txt             # Python 依赖
├── config.py                    # 配置文件
├── .env                         # 环境变量
├── .gitignore                   # Git 忽略文件
├── run.py                       # 应用入口
└── import_data.py               # 数据导入脚本
```

## 快速开始

### 1. 环境准备

确保已安装：
- Docker
- Docker Compose
- Python 3.10+

### 2. 启动数据库

```bash
# 启动 MySQL 容器
docker-compose up -d
```

数据库配置：
- 容器名: `video_model_mysql`
- 端口: `3306`
- 数据库名: `model_analyze`
- 用户名: `model_analyze`
- 密码: `model_anal2026yze`

### 3. 安装 Python 依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

**注意事项**:
- 使用 `requirements.txt` 中的版本范围而不是固定版本，以确保 Python 3.13 兼容性
- `mysqlclient` 已被移除（Windows 上难以安装），改用纯 Python 的 `PyMySQL`
- 如果遇到 SQLAlchemy 相关错误，请确保升级到 2.0.30+: `pip install --upgrade SQLAlchemy`

### 4. 导入数据

#### 使用示例数据（推荐）

```bash
python import_data.py
```

这会导入预设的视频模型数据供测试使用。

#### 或从网站抓取

```bash
# 需要 Chrome 浏览器
python import_data.py --scrape

# 非无头模式抓取（可看到浏览器操作）
python import_data.py --scrape --no-headless
```

### 5. 启动应用

```bash
python run.py
```

应用将在 `http://localhost:5000` 启动。

### 6. 访问应用

| 页面 | URL | 说明 |
|------|-----|------|
| 首页 | http://localhost:5000 | 模型对比展示 |
| 排行榜 | http://localhost:5000/leaderboard/t2v | T2V 排行榜 |
| 对比页面 | http://localhost:5000/compare | 模型对比 |
| 管理后台 | http://localhost:5000/admin | 数据管理 |

## 数据库设计

### 数据表结构

#### 1. providers (提供商)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INT (PK) | 主键 |
| name | VARCHAR(100) | 系统名称（唯一） |
| display_name | VARCHAR(100) | 显示名称 |
| logo_url | VARCHAR(500) | Logo URL |
| website | VARCHAR(500) | 官网地址 |
| description | TEXT | 描述 |
| created_at | DATETIME | 创建时间 |
| updated_at | DATETIME | 更新时间 |

#### 2. models (模型)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INT (PK) | 主键 |
| provider_id | INT (FK) | 提供商 ID |
| name | VARCHAR(100) | 系统名称 |
| display_name | VARCHAR(200) | 显示名称 |
| version | VARCHAR(50) | 版本号 |
| model_type | VARCHAR(50) | 类型 (t2v/i2v) |
| is_open_weight | BOOLEAN | 是否开源 |
| supports_audio | BOOLEAN | 是否支持音频 |
| thumbnail_url | VARCHAR(500) | 缩略图 URL |
| description | TEXT | 描述 |
| created_at | DATETIME | 创建时间 |
| updated_at | DATETIME | 更新时间 |

#### 3. leaderboard_entries (排行榜条目)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INT (PK) | 主键 |
| model_id | INT (FK) | 模型 ID |
| category | VARCHAR(50) | 类别 (t2v/i2v) |
| with_audio | BOOLEAN | 是否带音频 |
| elo_score | INT | ELO 分数 |
| elo_rank | INT | 排名 |
| generation_time | FLOAT | 生成时间（秒） |
| price_per_minute | FLOAT | 每分钟价格（美元） |
| sample_config | JSON | 采样配置 |
| scraped_at | DATETIME | 抓取时间 |
| created_at | DATETIME | 创建时间 |
| updated_at | DATETIME | 更新时间 |

**唯一约束**: `(model_id, category, with_audio)`

#### 4. compare_data (对比数据)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INT (PK) | 主键 |
| model_id | INT (FK) | 模型 ID |
| category | VARCHAR(50) | 类别 |
| with_audio | BOOLEAN | 是否带音频 |
| data_type | VARCHAR(50) | 数据类型 |
| value | FLOAT | 值 |
| metadata | JSON | 元数据 |
| scraped_at | DATETIME | 抓取时间 |
| created_at | DATETIME | 创建时间 |

## API 文档

### 公共 API

#### 获取所有提供商
```
GET /api/providers
```

#### 获取单个提供商
```
GET /api/providers/<id>
```

#### 获取所有模型
```
GET /api/models
```

查询参数：
- `provider_id`: 按提供商过滤
- `model_type`: 按类型过滤 (t2v/i2v)
- `is_open_weight`: 是否开源 (true/false)
- `supports_audio`: 是否支持音频 (true/false)

#### 获取单个模型
```
GET /api/models/<id>
```

#### 获取排行榜数据
```
GET /api/leaderboard
GET /api/leaderboard/<category>
```

查询参数：
- `category`: 类别 (t2v/i2v)
- `with_audio`: 是否带音频 (true/false)
- `model_id`: 按模型过滤

#### 获取统计数据
```
GET /api/stats
```

返回示例：
```json
{
    "total_providers": 17,
    "total_models": 30,
    "t2v_models": 30,
    "open_weight_models": 8,
    "audio_supported_models": 10,
    "highest_elo": 1361,
    "best_model_name": "HappyHorse-1.0"
}
```

### 管理 API

#### 提供商 CRUD

```
POST   /admin/providers          # 创建
PUT    /admin/providers/<id>     # 更新
DELETE /admin/providers/<id>     # 删除
```

#### 模型 CRUD

```
POST   /admin/models             # 创建
PUT    /admin/models/<id>        # 更新
DELETE /admin/models/<id>        # 删除
```

#### 排行榜 CRUD

```
POST   /admin/leaderboard        # 创建
PUT    /admin/leaderboard/<id>   # 更新
DELETE /admin/leaderboard/<id>   # 删除
```

## 数据抓取模块

### 使用方法

```python
from scraper import VideoModelScraper

# 创建爬虫实例
scraper = VideoModelScraper(headless=True, timeout=30)

# 抓取所有数据
results = scraper.scrape_all()

# 关闭浏览器
scraper.close()

# 查看结果
print("Providers:", len(results['providers']))
print("Models:", len(results['models']))
print("T2V No Audio:", len(results['leaderboard']['t2v_no_audio']))
print("T2V With Audio:", len(results['leaderboard']['t2v_with_audio']))
```

### 抓取的数据源

| 数据类型 | URL |
|----------|-----|
| T2V 排行榜 | `/video/leaderboard/text-to-video` |
| I2V 排行榜 | `/video/leaderboard/image-to-video` |
| 模型对比 | `/video/models` |

### 主要功能

- **提供商识别**: 通过关键词匹配识别模型所属提供商
- **模型名称提取**: 使用正则表达式提取标准模型名称
- **ELO 分数解析**: 从页面提取排名和分数数据
- **多类别支持**: T2V/I2V，带音频/不带音频

## 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest tests/test_api.py

# 运行带覆盖率
pytest --cov=app --cov=scraper

# 详细输出
pytest -v
```

### 测试覆盖

| 测试文件 | 覆盖内容 |
|----------|----------|
| `test_models.py` | 数据库模型、关系、约束 |
| `test_api.py` | 公共 API、管理 API |
| `test_scraper.py` | 数据解析、提供商识别 |

## 管理后台功能

访问 `http://localhost:5000/admin`

### Dashboard
- 统计概览
- 快速操作按钮
- 数据导入入口

### Providers
- 提供商列表
- 添加/编辑/删除提供商
- 显示关联模型数量

### Models
- 模型列表
- 添加/编辑/删除模型
- 支持批量筛选
- 显示提供商、类型等信息

### Leaderboard
- 按类别筛选（T2V/I2V、是否带音频）
- 排名展示
- ELO 分数、价格、生成时间管理

### Tools
- 数据导入指引
- 数据库操作说明

## Docker 配置

### 手动运行 MySQL

```bash
# 拉取镜像
docker pull mysql:8.0.35

# 运行容器
docker run -d \
  --name video_model_mysql \
  --network host \
  -e MYSQL_ROOT_PASSWORD=root_password_2026 \
  -e MYSQL_DATABASE=model_analyze \
  -e MYSQL_USER=model_analyze \
  -e MYSQL_PASSWORD=model_anal2026yze \
  -v mysql_data:/var/lib/mysql \
  mysql:8.0.35 \
  --default-authentication-plugin=mysql_native_password \
  --character-set-server=utf8mb4 \
  --collation-server=utf8mb4_unicode_ci
```

### Docker Compose 命令

```bash
# 启动服务
docker-compose up -d

# 查看状态
docker-compose ps

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down

# 停止并删除数据卷
docker-compose down -v
```

## 配置说明

### 环境变量 (.env)

```env
SECRET_KEY=your_secret_key
DB_HOST=localhost
DB_PORT=3306
DB_USER=model_analyze
DB_PASSWORD=model_anal2026yze
DB_NAME=model_analyze
SCRAPE_TIMEOUT=30
SELENIUM_HEADLESS=true
```

### 配置环境

在 `config.py` 中定义了三种环境：

- **Development**: 开发环境（默认），启用调试和 SQL 日志
- **Testing**: 测试环境，使用内存 SQLite
- **Production**: 生产环境，关闭调试

## 页面功能说明

### 首页 (/)

- 统计概览卡片
- 分类标签切换（T2V/I2V、是否带音频）
- ELO 分数柱状图
- 价格对比图
- 质量 vs 价格散点图
- API 性能数据
- 详细分析图表

### 排行榜页面 (/leaderboard/<category>)

- 数据表格展示
- 音频筛选
- 开源权重筛选
- 搜索功能
- FAQ 折叠面板
- 排名徽章（金银铜色）

### 对比页面 (/compare)

- 多维度图表对比
- 散点图可视化
- 历史趋势展示
- 方差分析

## 示例数据包含的模型

项目预置了 30+ 个主流视频模型数据：

| 提供商 | 模型 |
|--------|------|
| Alibaba | HappyHorse-1.0, Wan 2.1/2.2/2.5 系列 |
| ByteDance | Dreamina Seedance 2.0, Seedance 1.x 系列 |
| KlingAI | Kling 3.0 全系列（Pro/Standard/Omni） |
| Skywork AI | SkyReels V4 |
| xAI | grok-imagine-video |
| Vidu | Vidu Q2, Vidu Q3 Pro |
| Google | Veo 2 |
| PixVerse | PixVerse V6, P-Video |
| Runway | Gen 系列 |
| Lightricks | LTX-2/2.3 Fast/Pro 系列 |
| OpenAI | Sora 2 系列 |
| Tencent | HunyuanVideo-1.5 |
| MiniMax | Hailuo 2.3 |

## 常见问题

### 1. 数据库连接失败

检查：
- MySQL 容器是否运行: `docker ps`
- 端口 3306 是否被占用
- 防火墙设置

### 2. 数据抓取失败

检查：
- Chrome 浏览器是否安装
- 网络连接是否正常
- 目标网站是否可访问

### 3. 页面显示"无数据"

运行数据导入脚本：
```bash
python import_data.py
```

### 4. 测试失败

确保：
- 已安装所有依赖
- 测试使用独立的内存数据库，不需要 MySQL

### 5. Python 3.13 兼容性问题

本项目已针对 Python 3.13 进行了以下修复：

1. **SQLAlchemy 版本**: 使用 `SQLAlchemy>=2.0.30`（2.0.23 及以下版本不兼容 Python 3.13）
2. **移除 mysqlclient**: Windows 上 mysqlclient 安装需要 Visual C++ 编译环境，已改用纯 Python 实现的 `PyMySQL`
3. **metadata 字段名**: SQLAlchemy 2.x 中 `metadata` 是保留关键字，`CompareData` 模型中已将 `metadata` 字段映射为 `data_metadata`

### 6. Docker 网络模式

**重要**: 已从 `host` 网络模式改为 `bridge` 桥接模式：

- 原配置: `network_mode: "host"` (Windows Docker 不推荐使用，且会忽略 ports 配置)
- 新配置: 使用标准端口映射 `3306:3306`

这是因为：
1. Windows 上 Docker Desktop 的 host 网络模式有很多限制
2. 原配置会出现警告: "Published ports are discarded when using host network mode"

## 开发指南

### 添加新模型

1. 通过管理后台 `/admin` 添加
2. 或直接在 `import_data.py` 的 `SAMPLE_DATA` 中添加
3. 运行 `python import_data.py`

### 扩展数据抓取

编辑 `scraper/scraper.py`：
- `PROVIDER_LOGOS`: 添加提供商映射
- `_identify_provider()`: 添加识别规则
- `_extract_model_name()`: 添加模型名称模式

### 扩展 API 端点

编辑 `app/api/routes.py` 添加新路由，然后在 `app/api/__init__.py` 中确保正确导入。

## 许可证

本项目仅供学习和研究使用。

## 贡献

1. Fork 项目
2. 创建特性分支
3. 提交更改
4. 创建 Pull Request

## 更新日志

### v1.0.0 (2026-04-17)
- 初始版本发布
- 完整复刻原网站 UI
- MySQL 数据库集成
- 数据抓取模块
- 管理后台
- 完整测试套件
