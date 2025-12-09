#!/bin/bash
# 安装脚本

echo "开始安装测试系统..."

# 检查Python
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3，请先安装Python3"
    exit 1
fi

# 检查Node.js
if ! command -v node &> /dev/null; then
    echo "错误: 未找到Node.js，请先安装Node.js"
    exit 1
fi

# 安装后端依赖
echo "安装后端依赖..."
cd backend
python3 -m pip install -r requirements.txt

# 生成gRPC代码
echo "生成gRPC代码..."
python3 scripts/generate_proto.py

# 安装前端依赖
echo "安装前端依赖..."
cd ../frontend
npm install

echo "安装完成！"
echo ""
echo "下一步："
echo "1. 配置数据库连接信息 (backend/.env)"
echo "2. 启动后端服务: cd backend && python3 main.py"
echo "3. 启动前端服务: cd frontend && npm run serve"


