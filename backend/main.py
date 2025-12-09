# -*- coding: utf-8 -*- main.py
"""
主程序入口
启动gRPC和GraphQL服务
"""
import threading
import time
import sys
import os
import sys, os, importlib.util
print(">>> 调试：准备 import grpc_generated")
spec = importlib.util.find_spec("grpc_generated")
print(">>> grpc_generated 模块位置:", spec.origin if spec else "未找到")
print(">>> grpc_generated 搜索路径:", spec.submodule_search_locations if spec else "无")

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from grpc_generated.auto_crud_service import serve as serve_grpc
from graphql_api.app import app as graphql_app
from config.database import init_db


def start_grpc_server():
    """在单独线程中启动gRPC服务器"""
    serve_grpc()


def start_graphql_server():
    """启动GraphQL服务器"""
    graphql_app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)


if __name__ == '__main__':
    print("正在初始化数据库...")
    init_db()
    print("数据库初始化完成")
    
    print("正在启动gRPC服务器...")
    grpc_thread = threading.Thread(target=start_grpc_server, daemon=True)
    grpc_thread.start()
    time.sleep(1)  # 等待gRPC服务器启动
    
    print("gRPC服务器运行在端口 50051")
    print("正在启动GraphQL服务器...")
    print("GraphQL服务器运行在端口 5000")
    print("访问 http://localhost:5000/graphql 使用GraphiQL界面")
    
    # 启动GraphQL服务器（主线程）
    start_graphql_server()

