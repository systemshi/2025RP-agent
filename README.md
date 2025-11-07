# 智能客服系统

一个基于多智能体架构的现代化客服系统，支持智能对话、订单处理、知识库管理等功能。

## 🚀 功能特性

### 核心功能
- **多智能体协作**: 支持接待、销售、订单、知识、搭配等多个专业智能体
- **智能路由**: 基于意图识别的精确智能体路由
- **智能对话**: 基于大语言模型的自然语言理解和生成
- **知识库管理**: 支持FAQ、产品信息、政策文档等知识管理
- **订单处理**: 完整的订单生命周期管理
- **客户管理**: 客户信息、画像、交互历史管理
- **搭配建议**: 专业的服装搭配和风格推荐

### 技术特性
- **异步架构**: 基于FastAPI的高性能异步Web框架
- **微服务设计**: 模块化的智能体架构，易于扩展
- **实时通信**: WebSocket支持实时对话
- **数据分析**: 完整的性能监控和业务分析
- **多渠道接入**: 支持Web、移动端、微信等多种渠道
- **智能协作**: 支持多智能体并行、串行、咨询等多种协作模式

## 🏗️ 系统架构

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web前端界面   │    │   移动端应用    │    │   第三方集成    │
└─────────┬───────┘    └─────────┬───────┘    └─────────┬───────┘
          │                      │                      │
          └──────────────────────┼──────────────────────┘
                                 │
                    ┌─────────────┴─────────────┐
                    │      API网关层           │
                    └─────────────┬─────────────┘
                                 │
                    ┌─────────────┴─────────────┐
                    │    智能体编排器          │
                    └─────────────┬─────────────┘
                                 │
        ┌────────────────────────┼────────────────────────┐
        │                       │                        │
┌───────┴───────┐    ┌──────────┴──────────┐    ┌───────┴───────┐
│  客服智能体   │    │    销售智能体       │    │ 订单处理智能体 │
└───────────────┘    └─────────────────────┘    └───────────────┘
        │                       │                        │
        └────────────────────────┼────────────────────────┘
                                 │
                    ┌─────────────┴─────────────┐
                    │      数据存储层          │
                    │  ┌─────────┐ ┌─────────┐ │
                    │  │ 数据库  │ │ 缓存层  │ │
                    │  └─────────┘ └─────────┘ │
                    └───────────────────────────┘
```

## 📦 项目结构

```
客服系统/
├── agents/                 # 智能体模块
│   ├── base_agent.py      # 基础智能体类
│   ├── reception_agent.py  # 接待智能体（意图识别和路由）
│   ├── sales_agent.py     # 销售智能体
│   ├── order_agent.py     # 订单处理智能体
│   ├── knowledge_agent.py # 知识智能体
│   ├── styling_agent.py   # 搭配智能体
│   ├── agent_dispatcher.py # 智能体调度器
│   └── smart_collaboration.py # 智能协作系统
├── api/                   # API接口层
│   ├── routers/          # 路由模块
│   │   ├── chat.py       # 对话接口
│   │   ├── agents.py     # 智能体管理
│   │   ├── analytics.py  # 分析统计
│   │   ├── health.py     # 健康检查
│   │   ├── sessions.py   # 会话管理
│   │   └── products.py   # 产品管理
│   └── middleware/       # 中间件
├── models/               # 数据模型
│   ├── customer.py       # 客户模型
│   ├── order.py          # 订单模型
│   ├── knowledge.py      # 知识库模型
│   ├── session.py        # 会话模型
│   ├── analytics.py      # 分析模型
│   ├── product.py        # 产品模型
│   └── database.py       # 数据库配置
├── config/               # 配置文件
│   └── settings.py       # 系统配置
├── services/             # 服务层
│   ├── llm_service.py    # LLM服务
│   ├── context_service.py # 上下文服务
│   └── product_search_service.py # 产品搜索服务
├── utils/                # 工具模块
│   ├── logger.py         # 日志工具
│   └── dependencies.py   # 依赖注入
├── data/                 # 数据文件
│   ├── knowledge_base/   # 知识库数据
│   └── product_catalog/  # 产品目录
├── main.py               # 应用入口
└── requirements.txt      # 依赖包
```

## 🛠️ 安装部署

### 环境要求
- Python 3.8+
- PostgreSQL 12+ (可选，默认使用SQLite)
- Redis 6+ (可选，用于缓存)

### 快速开始

1. **克隆项目**
```bash
git clone <repository-url>
cd 客服系统
```

2. **创建虚拟环境**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **配置环境变量**
```bash
cp .env.example .env
# 编辑 .env 文件，配置数据库连接等信息
```

5. **初始化数据库**
```bash
python -c "from models.database import init_db; init_db()"
```

6. **启动服务**
```bash
python main.py
# 或使用uvicorn
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

7. **访问服务**
- API文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/health

## 🔧 配置说明

### 环境变量配置

创建 `.env` 文件并配置以下变量：

```env
# 应用配置
APP_NAME=智能客服系统
APP_VERSION=1.0.0
DEBUG=true
SECRET_KEY=your-secret-key

# 数据库配置
DATABASE_URL=sqlite:///./customer_service.db
# 或使用PostgreSQL
# DATABASE_URL=postgresql://user:password@localhost/dbname

# Redis配置
REDIS_URL=redis://localhost:6379/0

# AI模型配置
OPENAI_API_KEY=your-openai-api-key
OPENAI_BASE_URL=https://api.openai.com/v1

# 日志配置
LOG_LEVEL=INFO
LOG_FILE=logs/app.log
```

### 智能体配置

在 `config/settings.py` 中可以配置各个智能体的参数：

```python
AGENT_CONFIG = {
    "reception_agent": {
        "model": "gpt-4o",
        "temperature": 0.3,
        "max_tokens": 1000
    },
    "sales_agent": {
        "model": "gpt-4o",
        "temperature": 0.7,
        "max_tokens": 1500
    },
    "order_agent": {
        "model": "gpt-4o",
        "temperature": 0.2,
        "max_tokens": 1200
    },
    "knowledge_agent": {
        "model": "gpt-4o",
        "temperature": 0.4,
        "max_tokens": 2000
    },
    "styling_agent": {
        "model": "gpt-4o",
        "temperature": 0.8,
        "max_tokens": 1800
    }
}
```

## 📚 API文档

### 主要接口

#### 对话接口
- `POST /api/chat/send` - 发送消息
- `GET /api/chat/sessions` - 获取会话列表
- `GET /api/chat/sessions/{session_id}` - 获取特定会话详情
- `WebSocket /api/chat/stream` - 实时对话
- `GET /api/chat/suggestions` - 获取对话建议

#### 智能体管理
- `GET /api/agents` - 获取智能体列表
- `GET /api/agents/{agent_id}` - 获取智能体详情
- `GET /api/agents/{agent_id}/stats` - 获取智能体性能统计
- `POST /api/agents/{agent_id}/restart` - 重启智能体

#### 会话管理
- `GET /api/sessions` - 获取所有会话
- `GET /api/sessions/{session_id}` - 获取会话详情
- `PUT /api/sessions/{session_id}` - 更新会话状态
- `DELETE /api/sessions/{session_id}` - 删除会话

#### 分析统计
- `GET /api/analytics/overview` - 获取概览数据
- `GET /api/analytics/performance` - 获取性能分析
- `GET /api/analytics/business` - 获取业务分析
- `GET /api/analytics/collaboration` - 获取协作分析

#### 产品管理
- `GET /api/products` - 获取产品列表
- `GET /api/products/{product_id}` - 获取产品详情
- `GET /api/products/search` - 搜索产品

详细API文档请访问: http://localhost:8000/docs

详细API文档请访问: http://localhost:8000/docs

## 🧪 测试

### 运行测试
```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest tests/test_agents.py

# 运行测试并生成覆盖率报告
pytest --cov=. --cov-report=html
```

### 测试覆盖率
测试覆盖率报告将生成在 `htmlcov/` 目录中。

## 📊 监控和日志

### 日志配置
系统使用 `loguru` 进行日志记录，支持：
- 结构化日志输出
- 日志轮转和压缩
- 多级别日志过滤
- 性能监控日志

### 性能监控
- Prometheus指标导出
- 系统资源监控
- 业务指标统计
- 告警规则配置

### 健康检查
访问 `/health` 端点获取系统健康状态：
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00Z",
  "version": "1.0.0",
  "uptime": 3600,
  "agents": {
    "customer_service": "active",
    "sales_agent": "active",
    "order_agent": "active"
  }
}
```



