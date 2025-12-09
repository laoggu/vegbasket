@echo off
REM Windows安装脚本

echo 开始安装测试系统...

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python
    exit /b 1
)

REM 检查Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Node.js，请先安装Node.js
    exit /b 1
)

REM 安装后端依赖
echo 安装后端依赖...
cd backend
pip install -r requirements.txt

REM 生成gRPC代码
echo 生成gRPC代码...
python scripts\generate_proto.py

REM 安装前端依赖
echo 安装前端依赖...
cd ..\frontend
call npm install

echo 安装完成！
echo.
echo 下一步：
echo 1. 配置数据库连接信息 (backend\.env)
echo 2. 启动后端服务: cd backend ^&^& python main.py
echo 3. 启动前端服务: cd frontend ^&^& npm run serve

pause


