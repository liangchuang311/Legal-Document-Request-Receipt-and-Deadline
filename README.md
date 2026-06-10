# 法务文档请求收件与截止日期业务链路看板

## 项目概述

本项目是一个前后端分离的法务文档管理系统，采用 React + TypeScript + Vite + MUI 作为前端技术栈，Python + FastAPI + PostgreSQL 作为后端技术栈。系统专注于法务文档请求收件与截止日期的协同运营，帮助法务助理、业务申请人、合同管理员完成从文档请求创建到结果归档的完整业务链路。

## 核心功能

### 前端核心页面 (8个)

1. **驾驶舱概览** (`/dashboard`) - 准时完成率统计驾驶舱，实时监控业务链路运行状态
2. **文档请求管理** (`/document-requests`) - 文档请求创建与批次入口
3. **材料清单管理** (`/materials`) - 材料清单配置和截止日期关联
4. **截止日期复核** (`/deadlines`) - 截止日期排布与版本快照管理
5. **异常处理看板** (`/exceptions`) - 材料缺失、截止期冲突异常处理
6. **结果归档** (`/archive`) - 法务意见归档和证据链接生成
7. **接口调试** (`/debug`) - API联调状态与Seed数据浏览

### 后端核心 API (12+)

- **文档请求** (`/document-requests`) - CRUD + 状态变更
- **截止日期** (`/deadlines`) - CRUD + 状态变更 + 快照查询
- **材料清单** (`/material-lists`) - CRUD + 状态变更
- **业务背景** (`/business-backgrounds`) - CRUD + 状态变更
- **法务意见** (`/legal-opinions`) - CRUD + 状态变更
- **补件任务** (`/supplement-tasks`) - CRUD + 状态变更
- **流转记录** (`/transfer-records`) - CRUD + 状态变更
- **归档目录** (`/archive-directories`) - CRUD + 状态变更
- **准时完成率** (`/calculate/completion-rate`) - 领域计算
- **材料异常检查** (`/calculate/material-exception`) - 异常判定
- **统计汇总** (`/calculate/summary`) - 报告生成
- **审计日志** (`/audit-logs`) - 日志查询

### 核心数据实体 (8个)

1. **文档请求** - 编号、名称、状态、负责人、批次、影响范围、截止时间
2. **截止日期** - 编号、名称、状态、负责人、影响范围、截止时间、来源渠道
3. **材料清单** - 编号、名称、状态、负责人、截止时间、来源渠道、金额/数量
4. **业务背景** - 编号、名称、状态、负责人、来源渠道、金额/数量、版本号
5. **法务意见** - 编号、名称、状态、负责人、金额/数量、版本号、风险等级
6. **补件任务** - 编号、名称、状态、负责人、版本号、风险等级、处理结论
7. **流转记录** - 编号、名称、状态、负责人、风险等级、处理结论、复核意见
8. **归档目录** - 编号、名称、状态、负责人、处理结论、复核意见、证据链接别名

### 领域专属业务规则 (5条)

1. **准时完成率计算** - 综合文档请求状态、截止日期覆盖、材料清单完成度和历史异常次数计算
2. **异常阻止归档** - 材料缺失或截止期冲突时阻止最终归档，生成责任人、影响对象和建议下一步
3. **截止日期版本快照** - 排布截止日期不能直接覆盖历史，必须生成版本快照保留旧值、新值、原因和复核人
4. **批次冲突检测** - 同一批次内业务背景与法务意见存在时间窗口、额度、容量或状态冲突时进入异常队列
5. **优先级队列** - 根据补件次数、请求积压量和关闭时长计算优先级，用于队列排序和看板颜色

## 环境要求

- Node.js >= 18
- Python >= 3.10

## 安装和启动

### 1. 启动 PostgreSQL 数据库

### 2. 初始化后端

```bash
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 初始化数据库表
python -m src.db.init_db

# 导入种子数据
python -m src.seed.seed_data
```

### 3. 启动后端服务

```bash
cd backend
source venv/bin/activate
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 http://localhost:8000 启动，Swagger文档: http://localhost:8000/docs

### 4. 启动前端

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端将在 http://localhost:5173 启动

### 5. 运行测试

**后端测试:**
```bash
cd backend
source venv/bin/activate
pip install pytest
pytest tests/ -v
```

**前端测试:**

## 示例数据

- 8 个用户（法务助理、业务申请人、合同管理员等角色）
- 5 个批次
- 10 个文档请求（涵盖各种状态）
- 12 个截止日期
- 12 个材料清单
- 8 个业务背景
- 8 个法务意见
- 8 个补件任务
- 8 个流转记录
- 6 个归档目录

## 刷新页面数据持久化

前端使用 Zustand 进行状态管理，页面刷新后数据从后端 API 重新加载，确保:
- 数据不丢失
- 与后端状态同步
- 统计计算实时准确

## 技术栈

### 前端
- React 18
- TypeScript 5
- Vite 5
- MUI 5
- React Router 6
- TanStack Query
- Zustand

### 后端
- Python 3.10+
- FastAPI
- SQLAlchemy 2.0
- Pydantic 2.0
- PostgreSQL
- Uvicorn
