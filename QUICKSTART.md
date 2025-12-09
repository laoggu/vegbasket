# 快速开始指南（5 分钟跑通）

## 前置要求
- Python ≥ 3.10  
- Node.js ≥ 18  
- MySQL 8.0+（或 MariaDB 10.6+）

---

## ① 创建数据库
```sql
CREATE DATABASE db_vegbasket CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## ② 配置连接
```bash
cd backend
cp .env.example .env
# 编辑 .env 修改数据库账号密码
```

## ③ 一键安装
```bash
# Windows
scripts\setup.bat

# Linux / macOS
chmod +x scripts/setup.sh && ./scripts/setup.sh
```

## ④ 启动服务
```bash
# 终端 1 - 后端
cd backend
python main.py
# → GraphQL : http://localhost:5000/graphql
# → gRPC    : localhost:50051

# 终端 2 - 前端
cd frontend
npm run dev
# → http://localhost:8081
```

## ⑤ 验证
浏览器打开 http://localhost:8081 → 点击「问卷查询」→ 看到企业列表即成功。

---

## 60 秒测试
```graphql
# 查企业
{
  SurveyEnterprise(limit: 3, search: "清美") {
    survey_id
    enterprise_name
    revenue_2025
  }
}
```

---

## 常见问题
| 问题 | 一键解决 |
| --- | --- |
| 数据库连接失败 | 确认 MySQL 运行且 `.env` 账号密码正确 |
| 端口被占用 | 改 `backend/.env` 或 `frontend/vite.config.js` 端口 |
| 表结构变动 | `python backend/generator.py` → 重启后端 |

---

## 下一步
- [安装细节](install.md)  
- [API 速查](api.md)  
- [项目简介](README.md)
```