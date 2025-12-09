# -*- coding: utf-8 -*- user_service.py
"""
gRPC用户服务实现
"""
import grpc
from concurrent import futures
from datetime import datetime
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.user import User
from config.database import SessionLocal

# 导入生成的gRPC代码（需要先运行generate_proto.py）
# 添加grpc目录到路径以便导入生成的代码
grpc_dir = os.path.dirname(os.path.abspath(__file__))
if grpc_dir not in sys.path:
    sys.path.insert(0, grpc_dir)

try:
    import user_pb2
    import user_pb2_grpc
except ImportError as e:
    print(f"错误: 未找到gRPC生成的代码: {e}")
    print("请先运行: python scripts/generate_proto.py")
    sys.exit(1)


class UserService(user_pb2_grpc.UserServiceServicer):
    """用户服务实现类"""

    def GetUser(self, request, context):
        """获取单个用户"""
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == request.id).first()
            if not user:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details('用户不存在')
                return user_pb2.UserResponse()
            
            return user_pb2.UserResponse(
                id=user.id,
                username=user.username,
                email=user.email,
                full_name=user.full_name or "",
                is_active=user.is_active,
                created_at=user.created_at.isoformat() if user.created_at else ""
            )
        finally:
            db.close()

    def CreateUser(self, request, context):
        """创建用户"""
        db = SessionLocal()
        try:
            # 检查用户名和邮箱是否已存在
            existing_user = db.query(User).filter(
                (User.username == request.username) | (User.email == request.email)
            ).first()
            
            if existing_user:
                context.set_code(grpc.StatusCode.ALREADY_EXISTS)
                context.set_details('用户名或邮箱已存在')
                return user_pb2.UserResponse()
            
            user = User(
                username=request.username,
                email=request.email,
                full_name=request.full_name
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            
            return user_pb2.UserResponse(
                id=user.id,
                username=user.username,
                email=user.email,
                full_name=user.full_name or "",
                is_active=user.is_active,
                created_at=user.created_at.isoformat() if user.created_at else ""
            )
        except Exception as e:
            db.rollback()
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            return user_pb2.UserResponse()
        finally:
            db.close()

    def ListUsers(self, request, context):
        """列出用户"""
        db = SessionLocal()
        try:
            page = request.page if request.page > 0 else 1
            page_size = request.page_size if request.page_size > 0 else 10
            
            offset = (page - 1) * page_size
            users = db.query(User).offset(offset).limit(page_size).all()
            total = db.query(User).count()
            
            user_list = []
            for user in users:
                user_list.append(user_pb2.UserResponse(
                    id=user.id,
                    username=user.username,
                    email=user.email,
                    full_name=user.full_name or "",
                    is_active=user.is_active,
                    created_at=user.created_at.isoformat() if user.created_at else ""
                ))
            
            return user_pb2.ListUsersResponse(
                users=user_list,
                total=total,
                page=page,
                page_size=page_size
            )
        finally:
            db.close()

    def UpdateUser(self, request, context):
        """更新用户"""
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == request.id).first()
            if not user:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details('用户不存在')
                return user_pb2.UserResponse()
            
            if request.username:
                user.username = request.username
            if request.email:
                user.email = request.email
            if request.full_name:
                user.full_name = request.full_name
            if request.HasField('is_active'):
                user.is_active = request.is_active
            
            db.commit()
            db.refresh(user)
            
            return user_pb2.UserResponse(
                id=user.id,
                username=user.username,
                email=user.email,
                full_name=user.full_name or "",
                is_active=user.is_active,
                created_at=user.created_at.isoformat() if user.created_at else ""
            )
        except Exception as e:
            db.rollback()
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            return user_pb2.UserResponse()
        finally:
            db.close()

    def DeleteUser(self, request, context):
        """删除用户"""
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == request.id).first()
            if not user:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details('用户不存在')
                return user_pb2.DeleteUserResponse(success=False, message='用户不存在')
            
            db.delete(user)
            db.commit()
            
            return user_pb2.DeleteUserResponse(success=True, message='用户删除成功')
        except Exception as e:
            db.rollback()
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
            return user_pb2.DeleteUserResponse(success=False, message=str(e))
        finally:
            db.close()


def serve():
    """启动gRPC服务器"""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("gRPC服务器启动在端口 50051")
    server.wait_for_termination()


if __name__ == '__main__':
    serve()

