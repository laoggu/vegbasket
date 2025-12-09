# 测试系统

一个现代化的测试系统，采用先进的技术栈构建，支持gRPC和GraphQL双API接口。

## ✨ 特性

- 🚀 **gRPC API** - 高性能RPC服务，支持多种编程语言
- 🔍 **GraphQL API** - 灵活的查询语言，按需获取数据
- 💾 **MySQL数据库** - 可靠的关系型数据库存储
- ⚡ **Vue.js前端** - 现代化的响应式用户界面
- 📦 **可安装程序** - 支持打包为可执行文件
- 📚 **完整文档** - 详细的API文档和使用指南

## 🛠 技术栈

### 后端
- **gRPC** - 高性能RPC框架（端口 50051）
- **GraphQL** - 灵活的查询语言（端口 5000）
- **MySQL** - 关系型数据库
- **Python 3.8+** - 后端开发语言
- **SQLAlchemy** - ORM框架
- **Flask** - Web框架

### 前端
- **Vue.js 3** - 渐进式JavaScript框架
- **Vue Router** - 路由管理
- **GraphQL Request** - GraphQL客户端
- **Axios** - HTTP客户端

## 📁 项目结构

```
test-system/
├── backend/              # 后端服务
│   ├── grpc/            # gRPC服务实现
│   ├── graphql/         # GraphQL服务实现
│   ├── models/          # 数据模型
│   ├── config/          # 配置文件
│   ├── proto/           # Protocol Buffers定义
│   ├── scripts/         # 工具脚本
│   └── main.py          # 主程序入口
├── frontend/            # 前端应用
│   ├── src/
│   │   ├── views/       # 页面组件
│   │   ├── router/      # 路由配置
│   │   └── App.vue      # 根组件
│   └── package.json     # 依赖配置
├── docs/                # 文档
│   └── API.md          # API文档
├── scripts/             # 安装和部署脚本
│   ├── setup.sh        # Linux/Mac安装脚本
│   ├── setup.bat       # Windows安装脚本
│   ├── start.sh        # Linux/Mac启动脚本
│   └── start.bat       # Windows启动脚本
├── README.md           # 项目说明
├── QUICKSTART.md       # 快速开始指南
└── INSTALL.md          # 安装指南
```

## 🚀 快速开始

### 1. 前置要求

- Python ≥ 3.10  
- Node.js ≥ 18  
- MySQL 8.0+（或 MariaDB 10.6+）  
- npm ≥ 9  

### 2. 创建数据库

```sql
CREATE DATABASE db_vegbasket CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. 配置数据库

复制 `backend/.env.example` 为 `backend/.env` 并修改配置：

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=db_vegbasket
```

### 4. 安装依赖

**Windows:**
```bash
scripts\setup.bat
```

**Linux/Mac:**
```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

### 5. 启动服务

**Windows:**
```bash
scripts\start.bat
```

**Linux/Mac:**
```bash
chmod +x scripts/start.sh
./scripts/start.sh
```

### 6. 访问应用

- 🌐 **前端界面**: http://localhost:8081
- 🔍 **GraphQL界面**: http://localhost:5000/graphql
- ⚡ **gRPC服务**: localhost:50051

## 📚 文档

- [快速开始指南](QUICKSTART.md) - 5分钟快速启动
- [安装指南](INSTALL.md) - 详细安装说明
- [API文档](docs/API.md) - 完整的API接口文档

## 🎯 功能演示

### GraphQL查询示例

### 1. 列表 + 分页 + 模糊搜索
**模板**：所有表均提供  
```graphql
{
  SurveyEnterprise(limit: 20, offset: 0, search: "清美") {
    survey_id
    enterprise_name
    revenue_2025          # 如已从黑名单移除
    contact_name
    vehicle_plan_3y
  }
}
```
- `limit`：页大小（默认 10）  
- `offset`：偏移（默认 0）  
- `search`：对 **主键 id** 或 **企业名称** 模糊匹配（生成器已自动选最优列）

### 2. 单条查询
```graphql
{
  SurveyEnterpriseById(id: 1) {
    survey_id
    enterprise_name
    submit_time
    suggestion
  }
}
```

## 🔧 开发

### 后端开发

```bash
cd backend
python main.py
```

### 前端开发

```bash
cd frontend
npm run serve
```

### 生成gRPC代码

```bash
cd backend
python scripts/generate_proto.py
```

## 📦 打包

### 后端打包

```bash
cd backend
python scripts/build.py
```

### 前端打包

```bash
cd frontend
npm run build
```

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

