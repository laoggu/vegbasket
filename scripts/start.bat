@echo off
REM Windows启动脚本

echo 启动测试系统...

REM 检查后端是否已安装
if not exist "backend\venv\" (
    echo 正在创建虚拟环境...
    cd backend
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
    python scripts\generate_proto.py
    cd ..
)

REM 启动后端
echo 启动后端服务...
start "测试系统-后端" cmd /k "cd backend && python main.py"

REM 等待后端启动
timeout /t 3 /nobreak >nul

REM 启动前端
echo 启动前端服务...
start "测试系统-前端" cmd /k "cd frontend && npm run serve"

echo.
echo 服务已启动！
echo 前端: http://localhost:8080
echo GraphQL: http://localhost:5000/graphql
echo gRPC: localhost:50051
echo.
pause


