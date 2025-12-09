#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
菜篮子工程车 - 统一 AutoCrud gRPC 服务
一张表一份标准 CRUD，业务插件可插拔
"""
from __future__ import annotations
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grpc
from concurrent import futures
from datetime import datetime
from google.protobuf.struct_pb2 import Struct
from models.auto_models import Base
from config.database import SessionLocal
import auto_crud_pb2 as pb
import auto_crud_pb2_grpc as pb_grpc

# ---------- 插件注册 ----------
# 如果某张表需要额外逻辑，写一个小函数，返回 bool/message 即可
BUSINESS_HOOK = {
    "survey_enterprise": {
        "before_create": lambda db, data: (
            False, "当月已提交问卷"
        ) if db.query(Base.registry.map["survey_enterprise"].class_)
                   .filter_by(enterprise_id=data["enterprise_id"])
                   .first() else (True, ""),
    }
}

# ---------- 工具 ----------
def get_class(table: str):
    """根据表名拿到 ORM 类"""
    for mapper in Base.registry.mappers:
        if mapper.persist_selectable.name == table:
            return mapper.class_
    return None

def struct_to_dict(struct: Struct) -> dict:
    return dict(struct.fields) if struct else {}

# ---------- 服务实现 ----------
class AutoCrudService(pb_grpc.AutoCrudServiceServicer):

    def List(self, request, context):
        cls = get_class(request.table)
        if not cls:
            context.abort(grpc.StatusCode.NOT_FOUND, "表不存在")
        with SessionLocal() as db:
            q = db.query(cls)
            if request.search:
                q = q.filter(cls.id.contains(request.search))
            if request.filter:
                q = q.filter_by(**struct_to_dict(request.filter))
            total = q.count()
            records = q.limit(request.limit).offset(request.offset).all()
            return pb.ListResponse(
                records=[pb.Record(id=r.id, table=request.table,
                                   data=Struct(fields={c: getattr(r, c) for c in r.__table__.columns.keys()}))
                         for r in records],
                total=total
            )

    def Get(self, request, context):
        cls = get_class(request.table)
        if not cls:
            context.abort(grpc.StatusCode.NOT_FOUND, "表不存在")
        with SessionLocal() as db:
            obj = db.query(cls).filter(cls.id == request.id).first()
            if not obj:
                context.abort(grpc.StatusCode.NOT_FOUND, "记录不存在")
            return pb.Record(id=obj.id, table=request.table,
                             data=Struct(fields={c: getattr(obj, c) for c in obj.__table__.columns.keys()}))

    def Create(self, request, context):
        cls = get_class(request.table)
        if not cls:
            context.abort(grpc.StatusCode.NOT_FOUND, "表不存在")
        data = struct_to_dict(request.data)
        # 业务插件
        hook = BUSINESS_HOOK.get(request.table, {})
        with SessionLocal() as db:
            if "before_create" in hook:
                ok, msg = hook["before_create"](db, data)
                if not ok:
                    context.abort(grpc.StatusCode.ALREADY_EXISTS, msg)
            obj = cls(**data)
            db.add(obj); db.commit(); db.refresh(obj)
            return pb.Record(id=obj.id, table=request.table,
                             data=Struct(fields={c: getattr(obj, c) for c in obj.__table__.columns.keys()}))

    def Update(self, request, context):
        cls = get_class(request.table)
        if not cls:
            context.abort(grpc.StatusCode.NOT_FOUND, "表不存在")
        data = struct_to_dict(request.data)
        with SessionLocal() as db:
            obj = db.query(cls).filter(cls.id == request.id).first()
            if not obj:
                context.abort(grpc.StatusCode.NOT_FOUND, "记录不存在")
            for k, v in data.items():
                setattr(obj, k, v)
            db.commit(); db.refresh(obj)
            return pb.Record(id=obj.id, table=request.table,
                             data=Struct(fields={c: getattr(obj, c) for c in obj.__table__.columns.keys()}))

    def Delete(self, request, context):
        cls = get_class(request.table)
        if not cls:
            context.abort(grpc.StatusCode.NOT_FOUND, "表不存在")
        with SessionLocal() as db:
            obj = db.query(cls).filter(cls.id == request.id).first()
            if not obj:
                return pb.DeleteResponse(success=False, message="记录不存在")
            db.delete(obj); db.commit()
            return pb.DeleteResponse(success=True, message="删除成功")


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    pb_grpc.add_AutoCrudServiceServicer_to_server(AutoCrudService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("🚛 菜篮子工程车 AutoCrud gRPC 服务启动在端口 50051")
    server.wait_for_termination()


if __name__ == '__main__':
    serve()