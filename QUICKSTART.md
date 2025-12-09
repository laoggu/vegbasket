# 快速开始指南

## 前置要求

1. **Python 3.8+** - [下载地址](https://www.python.org/downloads/)
2. **Node.js 14+** - [下载地址](https://nodejs.org/)
3. **MySQL 5.7+** - [下载地址](https://dev.mysql.com/downloads/mysql/)

## 5分钟快速启动

### 步骤1: 创建数据库

```sql
CREATE DATABASE test_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 步骤2: 配置数据库连接

编辑 `backend/.env` 文件（如果不存在，复制 `.env.example`）：

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=test_system
```

### 步骤3: 安装依赖

**Windows:**
```bash
scripts\setup.bat
```

**Linux/Mac:**
```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

### 步骤4: 启动服务

**Windows:**
```bash
scripts\start.bat
```

**Linux/Mac:**
```bash
chmod +x scripts/start.sh
./scripts/start.sh
```

或者手动启动：

**终端1 - 后端:**
```bash
cd backend
python main.py
```

**终端2 - 前端:**
```bash
cd frontend
npm run serve
```

### 步骤5: 访问应用

- 🌐 **前端界面**: http://localhost:8080
- 🔍 **GraphQL界面**: http://localhost:5000/graphql
- ⚡ **gRPC服务**: localhost:50051

## 测试功能

### 1. 使用GraphQL创建用户

访问 http://localhost:5000/graphql，执行：

```graphql
mutation {
  createUser(input: {
    username: "testuser"
    email: "test@example.com"
    fullName: "测试用户"
  }) {
    user {
      id
      username
      email
    }
    success
    message
  }
}
```

### 2. 查询用户列表

```graphql
query {
  users {
    edges {
      node {
        id
        username
        email
        fullName
        isActive
      }
    }
  }
}
```

### 3. 使用前端界面

访问 http://localhost:8080，使用用户管理界面进行CRUD操作。

## 常见问题

### Q: 数据库连接失败？
A: 检查MySQL服务是否运行，确认`.env`文件中的配置正确。

### Q: gRPC代码未找到？
A: 运行 `python backend/scripts/generate_proto.py` 生成代码。

### Q: 端口被占用？
A: 修改相应配置文件中的端口号。

## 下一步

- 查看 [API文档](docs/API.md) 了解完整的API接口
- 查看 [安装指南](INSTALL.md) 了解详细配置
- 查看 [README](README.md) 了解项目结构


