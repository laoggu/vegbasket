#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
菜篮子工程车 - 全自动裸 CRUD 生成器
生成：
  - SQLAlchemy 模型（含 Geometry）
  - GraphQL 全字段 Query/Mutation + 空间圈选
"""
import subprocess, sys, re, json
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parent.parent
DB_URL = "mysql+pymysql://root:111111@localhost:3306/db_vegbasket"

# 1️⃣ 敏感字段黑名单（数据字典里不想暴露的列）
BLACK_FIELD = {
    "legal_mobile",
    #"revenue_2025",   # 金额裸字段
    "contact_mobile",
    "old_row",        # 审计痕迹
    "new_row",
}

# 2️⃣ 不生成 GraphQL 的表（审计类）
BLACK_TABLE = {"log_revision"}

# ---------- 1. 生成 SQLAlchemy 模型（含 Geometry） ----------
def gen_sqla():
    out = ROOT / "models" / "auto_models.py"
    subprocess.run([
        sys.executable, "-m", "sqlacodegen",
        "--outfile", str(out),
        "--generator", "declarative",
        DB_URL
    ], check=True)

    txt = out.read_text(encoding="utf-8")

    # 插入统一导入
    import_line = "from backend.config.database import Base, SessionLocal"
    if import_line not in txt:
        lines = txt.splitlines()
        for i, line in enumerate(lines):
            stripped = line.strip()
            if stripped and not stripped.startswith('#') and not stripped.startswith('"""') and not stripped.startswith("'''"):
                lines.insert(i, import_line)
                txt = '\n'.join(lines)
                break

    geo_import = "from geoalchemy2 import Geometry"
    if geo_import not in txt:
        txt = txt.replace(
            "from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship",
            "from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship\n" + geo_import
        )

    # geom 字段修正
    txt = re.sub(
        r"geom\s*:?\s*=.*mapped_column\([^)]*NullType[^)]*\)",
        "geom: Mapped[Any] = mapped_column(Geometry('POINT', 4326))",
        txt
    )

    # 删除多余 Base
    txt = re.sub(r'class Base\(DeclarativeBase\):\s*pass\s*\n', '', txt)
    out.write_text(txt, encoding="utf-8")
    print("✅ SQLAlchemy（含 Geometry）→", out)


# ---------- 2. SQL → GraphQL 类型映射（数据字典对齐） ----------
def sql2gql(col):
    """按数据字典规则返回 GraphQL 标量类型"""
    t = str(col.type).upper()
    name = str(col.name).lower()

    # 金额类统一转 BigInt（分）
    if any(k in t for k in ("DECIMAL", "NUMERIC")) and "fee" in name:
        return "BigInt"
    # 普通数字
    if any(k in t for k in ("INT", "TINYINT", "SMALLINT", "BIGINT")):
        return "BigInt" if "BIGINT" in t else "Int"
    if any(k in t for k in ("FLOAT", "DOUBLE")):
        return "Float"
    if "BOOL" in t or "TINYINT(1)" in t:
        return "Boolean"
    if any(k in t for k in ("DATETIME", "TIMESTAMP", "DATE")):
        return "String"
    if "JSON" in t:
        return "[Int!]" if name in {"customer_type", "difficulty_json"} else "String"
    if "SET" in t:
        return "[String!]"
    return "String"


# ---------- 3. 生成 GraphQL Schema（顶格 resolver + PascalCase 字段名） ----------
def gen_graphql():
    graphql_dir = ROOT / "graphql_api"
    graphql_dir.mkdir(exist_ok=True)
    out = graphql_dir / "auto_schema.py"

    spec = importlib.util.spec_from_file_location("auto_models", ROOT / "models" / "auto_models.py")
    auto = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(auto)

    queries, mutations, resolvers, types, inputs = [], [], [], [], []

    # 下拉字典
    queries.append("  dictByType(dictType: String!): [DictItem!]!")
    resolvers.append("""\
@query.field("dictByType")
def resolve_dict_by_type(obj, info, dictType: str):
    with SessionLocal() as db:
        return db.query(auto.DictItem).filter(auto.DictItem.dict_type == dictType).all()
""")

    # 空间圈选
    queries.append("  routeWithin5km(lat: Float!, lon: Float!): [FactRoute!]!")
    resolvers.append("""\
from geoalchemy2.functions import ST_Distance_Sphere
@query.field("routeWithin5km")
def resolve_route_within_5km(obj, info, lat: float, lon: float):
    with SessionLocal() as db:
        pt = f"POINT({lon} {lat})"
        return db.query(auto.FactRoute).filter(
            ST_Distance_Sphere(auto.FactRoute.geom, pt) <= 5000
        ).all()
""")

    # 遍历每张表
    for mapper in auto.Base.registry.mappers:
        tbl = mapper.persist_selectable.name
        if tbl in BLACK_TABLE:
            continue
        cls = mapper.class_
        cls_name = cls.__name__

        # 字段
        columns = []
        for col in cls.__table__.columns:
            if col.name in BLACK_FIELD:
                continue
            columns.append(f"  {col.name}: {sql2gql(col)}")

        # 表名转 PascalCase
        camel_name = "".join(word.capitalize() for word in tbl.split("_"))
        queries.append(f"  {camel_name}(limit: Int=10, offset: Int=0, search: String=\"\"): [{cls_name}!]!")
        queries.append(f"  {camel_name}ById(id: BigInt!): {cls_name}")
        mutations.extend([
            f"  create{cls_name}(data: {cls_name}Input!): {cls_name}!",
            f"  update{cls_name}(id: BigInt!, data: {cls_name}Input!): {cls_name}!",
            f"  delete{cls_name}(id: BigInt!): Boolean!"
        ])
        types.append(f"type {cls_name} {{\n" + "\n".join(columns) + "\n}")
        inputs.append(f"input {cls_name}Input {{\n" + "\n".join(columns) + "\n}")

        # 顶格 resolver 模板（字段名 = PascalCase）
        resolvers.append(f"""\
@query.field("{camel_name}")
def resolve_{tbl}(obj, info, limit=10, offset=0, search=""):
    with SessionLocal() as db:
        q = db.query(auto.{cls_name})
        if search:
            pk_col = auto.{cls_name}.__table__.primary_key.columns[0]
            q = q.filter(pk_col.contains(search))
        rows = q.limit(limit).offset(offset).all()
        return rows or []   # 永不返回 None


@query.field("{camel_name}ById")
def resolve_{tbl}_by_id(obj, info, id: int):
    with SessionLocal() as db:
        return db.query(auto.{cls_name}).get(id)


@mutation.field("create{cls_name}")
def resolve_create_{cls_name}(obj, info, data):
    with SessionLocal() as db:
        obj_new = auto.{cls_name}(**data)
        db.add(obj_new)
        db.commit()
        db.refresh(obj_new)
        return obj_new


@mutation.field("update{cls_name}")
def resolve_update_{cls_name}(obj, info, id, data):
    with SessionLocal() as db:
        obj_db = db.query(auto.{cls_name}).get(id)
        if not obj_db:
            return None
        for k, v in data.items():
            setattr(obj_db, k, v)
        db.commit()
        return obj_db


@mutation.field("delete{cls_name}")
def resolve_delete_{cls_name}(obj, info, id):
    with SessionLocal() as db:
        obj_db = db.query(auto.{cls_name}).get(id)
        if obj_db:
            db.delete(obj_db)
            db.commit()
            return True
        return False
""")

    # 文件骨架（顶格版）
    schema_content = "\n".join([
        "# -*- coding: utf-8 -*-",
        "\"\"\"自动生成的 GraphQL Schema\"\"\"",
        "from ariadne import QueryType, MutationType, make_executable_schema, gql, ScalarType",
        "from backend.config.database import SessionLocal",
        "import models.auto_models as auto",
        "",
        "BigInt = ScalarType('BigInt')",
        "@BigInt.serializer",
        "def serialize_bigint(value): return int(value)",
        "@BigInt.value_parser",
        "def parse_bigint(value): return int(value)",
        "",
        "query = QueryType()",
        "mutation = MutationType()",
        "type_defs = gql('''",
        "scalar BigInt",
        "type Query {", *queries, "}",
        "type Mutation {", *mutations, "}",
        *types, *inputs,
        "''')",
        *resolvers,
        "schema = make_executable_schema(type_defs, query, mutation, BigInt)"
    ])

    out.write_text(schema_content, encoding="utf-8")
    print("✅ GraphQL Schema →", out)


# ---------- 4. 一键入口 ----------
if __name__ == "__main__":
    try:
        print("🚀 开始自动生成代码...")
        print("=" * 50)
        gen_sqla()
        gen_graphql()
        print("=" * 50)
        print("\n🎉 代码生成完成！重启 Flask 即可。")
    except Exception as e:
        print("❌ 生成失败:", e)
        import traceback
        traceback.print_exc()
        sys.exit(1)