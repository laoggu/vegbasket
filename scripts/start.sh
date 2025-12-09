#!/bin/bash
# Linux/Mac启动脚本

echo "启动测试系统..."

# 检查后端是否已安装
if [ ! -d "backend/venv" ]; then
    echo "正在创建虚拟环境..."
    cd backend
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python3 scripts/generate_proto.py
    cd ..
fi

# 启动后端
echo "启动后端服务..."
cd backend
source venv/bin/activate
python main.py &
BACKEND_PID=$!
cd ..

# 等待后端启动
sleep 3

# 启动前端
echo "启动前端服务..."
cd frontend
npm run serve &
FRONTEND_PID=$!
cd ..

echo ""
echo "服务已启动！"
echo "前端: http://localhost:8081"
echo "GraphQL: http://localhost:5000/graphql"
echo "gRPC: localhost:50051"
echo ""
echo "按 Ctrl+C 停止所有服务"

# 等待中断信号
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT TERM
wait


