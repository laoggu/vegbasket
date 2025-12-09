# -*- coding: utf-8 -*-
"""
Ariadne Schema-First 版：用户 CRUD
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from ariadne import make_executable_schema, QueryType, MutationType
from config.database import SessionLocal
from models.user import User

# ---------- 1. SDL ----------
type_defs = """
type Query {
    user(id: Int!): User
    users(limit: Int = 10, offset: Int = 0): [User!]!
    userByUsername(username: String!): User
}

type Mutation {
    createUser(username: String!, email: String!, fullName: String): UserPayload!
    updateUser(id: Int!, username: String, email: String, fullName: String, isActive: Boolean): UserPayload!
    deleteUser(id: Int!): DeletePayload!
}

type User {
    id: Int!
    username: String!
    email: String!
    fullName: String
    isActive: Boolean!
    createdAt: String
    updatedAt: String
}

type UserPayload {
    user: User
    success: Boolean!
    message: String!
}

type DeletePayload {
    success: Boolean!
    message: String!
}
"""

# ---------- 2. Resolver ----------
query = QueryType()
mutation = MutationType()

db = SessionLocal()

@query.field("user")
def resolve_user(_, info, id: int):
    return db.query(User).filter(User.id == id).first()

@query.field("users")
def resolve_users(_, info, limit=10, offset=0):
    return db.query(User).limit(limit).offset(offset).all()

@query.field("userByUsername")
def resolve_user_by_username(_, info, username: str):
    return db.query(User).filter(User.username == username).first()

@mutation.field("createUser")
def resolve_create_user(_, info, username: str, email: str, fullName: str = None):
    if db.query(User).filter((User.username == username) | (User.email == email)).first():
        return {"user": None, "success": False, "message": "用户名或邮箱已存在"}
    user = User(username=username, email=email, full_name=fullName)
    db.add(user); db.commit(); db.refresh(user)
    return {"user": user, "success": True, "message": "用户创建成功"}

@mutation.field("updateUser")
def resolve_update_user(_, info, id: int, **kwargs):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        return {"user": None, "success": False, "message": "用户不存在"}
    for k, v in kwargs.items():
        if v is not None:
            setattr(user, k.lower(), v)   # fullName -> full_name
    db.commit(); db.refresh(user)
    return {"user": user, "success": True, "message": "用户更新成功"}

@mutation.field("deleteUser")
def resolve_delete_user(_, info, id: int):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        return {"success": False, "message": "用户不存在"}
    db.delete(user); db.commit()
    return {"success": True, "message": "用户删除成功"}

# ---------- 3. 导出 ----------
schema = make_executable_schema(type_defs, query, mutation)