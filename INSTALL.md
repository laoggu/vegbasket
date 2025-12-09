# 安装指南

## 系统要求
- Python ≥ 3.10  
- Node.js ≥ 18  
- MySQL 8.0+（或 MariaDB 10.6+）  
- npm ≥ 9  

## 安装步骤

### 1. 克隆或下载项目
```bash
git clone https://github.com/your-org/vegbasket-testsystem.git
cd vegbasket-testsystem
```

### 2. 创建数据库
```bash
mysql -u root -p < scripts/create_database.sql
# 或手动执行：
# CREATE DATABASE db_vegbasket CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. 配置连接
```bash
cd backend
cp .env.example .env
# 编辑 .env 修改数据库账号密码
```

### 4. 一键安装（推荐）
```bash
# Windows
scripts\setup.bat

# Linux / macOS
chmod +x scripts/setup.sh && ./scripts/setup.sh
```

### 5. 手动安装（备用）
```bash
# 后端
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate
pip install -r requirements.txt
python scripts/generator.py   # 自动生成模型 & GraphQL & gRPC

# 前端
cd ../frontend
npm install
```

## 6. 启动服务
```bash
# 后端（新终端）
cd backend
python main.py
#  → GraphQL : http://localhost:5000/graphql
#  → gRPC    : localhost:50051

# 前端（新终端）
cd frontend
npm run dev
#  → http://localhost:8081
```

## 7. 首次验证
浏览器打开 http://localhost:8081 → 点击「问卷查询」→ 能看到企业数据即成功。

---

## 常见问题

| 问题 | 解决 |
| --- | --- |
| 数据库连接失败 | 确认 MySQL 运行且 `.env` 账号密码正确 |
| `generator.py` 报错 | 确保数据库已创建且表存在，再运行一次 |
| 端口被占用 | 改 `backend/.env` 或 `frontend/vite.config.js` 端口 |
| 前端代理 404 | 确认 `vite.config.js` 里 `/graphql` 代理到 5000 |

---

## 生产部署（可选）
1. 后端：`gunicorn -w 4 -b 0.0.0.0:5000 backend.main:app`  
2. 前端：`npm run build` → nginx 指向 `dist/`  
3. 代理：nginx 把 `/graphql` → 5000 即可。