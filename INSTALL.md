# 安装指南

## 系统要求

- Python 3.8+
- Node.js 14+
- MySQL 5.7+ 或 MySQL 8.0+
- npm 或 yarn

## 安装步骤

### 1. 克隆或下载项目

```bash
cd test-system
```

### 2. 配置数据库

#### 创建数据库

使用MySQL客户端执行：

```bash
mysql -u root -p < scripts/create_database.sql
```

或者手动创建：

```sql
CREATE DATABASE test_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

#### 配置数据库连接

复制 `.env.example` 为 `.env` 并修改配置：

```bash
cd backend
cp .env.example .env
```

编辑 `backend/.env` 文件：

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=test_system
```

### 3. 安装依赖

#### Windows

```bash
scripts\setup.bat
```

#### Linux/Mac

```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

#### 手动安装

**后端依赖：**

```bash
cd backend
pip install -r requirements.txt
python scripts/generate_proto.py
```

**前端依赖：**

```bash
cd frontend
npm install
```

### 4. 启动服务

#### 启动后端

```bash
cd backend
python main.py
```

后端将启动：
- gRPC服务：端口 50051
- GraphQL服务：端口 5000

#### 启动前端

在新的终端窗口：

```bash
cd frontend
npm run serve
```

前端将启动在：http://localhost:8080

### 5. 访问应用

- 前端界面：http://localhost:8080
- GraphQL界面：http://localhost:5000/graphql
- gRPC服务：localhost:50051

## 打包为可执行程序

### 后端打包（使用PyInstaller）

```bash
cd backend
pip install pyinstaller
pyinstaller --onefile --name test-system-backend main.py
```

### 前端打包

```bash
cd frontend
npm run build
```

构建后的文件在 `frontend/dist` 目录。

### 使用Electron打包桌面应用（可选）

```bash
cd frontend
npm install electron --save-dev
# 配置electron并打包
```

## 故障排除

### 数据库连接失败

1. 检查MySQL服务是否运行
2. 检查 `.env` 文件中的数据库配置
3. 确认数据库用户有足够权限

### gRPC代码生成失败

确保已安装 `grpcio-tools`：

```bash
pip install grpcio-tools
```

然后手动生成：

```bash
cd backend
python -m grpc_tools.protoc --proto_path=proto --python_out=grpc_generated --grpc_python_out=grpc_generated proto/user.proto
```

### 端口被占用

修改端口配置：
- GraphQL端口：编辑 `backend/graphql/app.py`
- gRPC端口：编辑 `backend/grpc/user_service.py`
- 前端端口：编辑 `frontend/vue.config.js`

## 开发模式

### 后端开发

后端支持热重载（需要安装watchdog）：

```bash
pip install watchdog
```

### 前端开发

前端已配置热重载，修改代码后自动刷新。

## 生产部署

### 使用Docker（推荐）

创建 `Dockerfile` 和 `docker-compose.yml` 进行容器化部署。

### 使用Nginx

配置Nginx反向代理前端和后端服务。


