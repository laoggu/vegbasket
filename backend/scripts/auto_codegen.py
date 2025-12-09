#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
增强版自动生成脚本 - 正确处理空间类型
"""
import subprocess
import sys
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
DB_URL = "mysql+pymysql://root:111111@localhost:3306/db_vegbasket"


def gen_sqla_with_geo():
    """生成支持地理空间类型的SQLAlchemy模型"""
    out = ROOT / "models" / "auto_models.py"

    # 1. 先生成基础模型
    subprocess.run([
        sys.executable, "-m", "sqlacodegen",
        "--outfile", str(out),
        "--generator", "declarative",
        DB_URL
    ], check=True)

    # 2. 修复geom字段，使用Geometry类型
    fix_geom_with_geoalchemy(out)
    print("✅ SQLAlchemy 模型（带地理空间支持）→", out)


def fix_geom_with_geoalchemy(model_file: Path):
    """用geoalchemy2的Geometry类型替换NullType"""
    with open(model_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 添加geoalchemy2导入
    if "from geoalchemy2 import Geometry" not in content:
        # 找到import部分
        import_match = re.search(r'from sqlalchemy\..*?import.*?\n', content, re.DOTALL)
        if import_match:
            import_end = import_match.end()
            content = content[:import_end] + "\nfrom geoalchemy2 import Geometry\n" + content[import_end:]

    # 修复geom字段定义
    # 查找所有geom字段的定义
    geom_patterns = [
        r"geom: Mapped\[Any\] = mapped_column\([^)]*NullType[^)]*\)",
        r"geom = mapped_column\([^)]*NullType[^)]*\)",
        r"geom = Column\([^)]*NullType[^)]*\)"
    ]

    for pattern in geom_patterns:
        content = re.sub(
            pattern,
            "geom = Column(Geometry(geometry_type='POINT', srid=4326))",
            content
        )

    with open(model_file, 'w', encoding='utf-8') as f:
        f.write(content)


def gen_graphql_with_exclude():
    """生成GraphQL Schema，排除包含geom的表"""
    out = ROOT / "graphql_api" / "auto_schema.py"

    # 动态导入模型
    import importlib.util
    spec = importlib.util.spec_from_file_location("auto_models", ROOT / "models" / "auto_models.py")
    auto_models = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(auto_models)

    # 生成GraphQL Schema
    generate_graphql_schema(out, auto_models)
    print("✅ GraphQL Schema →", out)


def generate_graphql_schema(out: Path, auto_models):
    """生成GraphQL Schema的具体实现"""
    schema_parts = []
    resolver_parts = []

    # 1. 导入部分
    schema_parts.append("from ariadne import QueryType, make_executable_schema, gql")
    schema_parts.append("from models.auto_models import SessionLocal")

    # 2. 遍历模型类，而不是metadata.tables
    schema_parts.append("\nquery = QueryType()")
    schema_parts.append("\ntype_defs = '''")
    schema_parts.append("type Query {")

    # 收集所有模型类
    for attr_name in dir(auto_models):
        attr = getattr(auto_models, attr_name)
        if hasattr(attr, '__tablename__') and hasattr(attr, '__table__'):
            table_name = attr.__tablename__

            # 检查是否包含geom字段
            has_geom = False
            for column in attr.__table__.columns:
                if column.name == 'geom':
                    has_geom = True
                    break

            if has_geom:
                print(f"⏭️  跳过包含geom字段的表: {table_name}")
                continue

            # 添加查询字段
            schema_parts.append(f"  {table_name}(limit: Int = 10, offset: Int = 0): [{attr_name}!]!")

            # 添加类型定义
            schema_parts.append(f"\ntype {attr_name} {{")
            for column in attr.__table__.columns:
                # 映射SQL类型到GraphQL类型
                graphql_type = map_sql_to_graphql_type(column.type)
                schema_parts.append(f"  {column.name}: {graphql_type}")
            schema_parts.append("}")

            # 添加解析器
            resolver_parts.append(f"""
@query.field("{table_name}")
def resolve_{table_name}(obj, info, limit: int = 10, offset: int = 0):
    \"\"\"查询{table_name}表数据\"\"\"
    with SessionLocal() as db:
        return db.query(auto_models.{attr_name}).limit(limit).offset(offset).all()
""")

    schema_parts.append("}")
    schema_parts.append("'''")

    # 3. 创建可执行schema
    schema_parts.append("\nschema = make_executable_schema(gql(type_defs), query)")

    # 4. 写入文件
    final_content = "\n".join(schema_parts) + "\n" + "\n".join(resolver_parts)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(final_content, encoding='utf-8')


def map_sql_to_graphql_type(sql_type):
    """将SQL类型映射到GraphQL类型"""
    type_str = str(sql_type).upper()

    if 'INT' in type_str or 'TINYINT' in type_str or 'SMALLINT' in type_str or 'BIGINT' in type_str:
        return 'Int'
    elif 'DECIMAL' in type_str or 'NUMERIC' in type_str or 'FLOAT' in type_str or 'DOUBLE' in type_str:
        return 'Float'
    elif 'BOOLEAN' in type_str or 'BOOL' in type_str:
        return 'Boolean'
    elif 'DATETIME' in type_str or 'TIMESTAMP' in type_str or 'DATE' in type_str or 'TIME' in type_str:
        return 'String'  # GraphQL没有原生的DateTime类型
    else:
        return 'String'


if __name__ == "__main__":
    try:
        print("🔧 开始生成SQLAlchemy模型...")
        gen_sqla_with_geo()

        print("\n🔧 开始生成GraphQL Schema...")
        gen_graphql_with_exclude()

        print("\n🔧 开始生成gRPC代码...")
        proto_script = ROOT / "scripts" / "generate_proto.py"
        if proto_script.exists():
            subprocess.run([sys.executable, str(proto_script)], check=True, cwd=ROOT)
            print("✅ gRPC 代码生成完成")
        else:
            print("⚠️  gRPC生成脚本不存在，跳过...")

        print("\n🎉 全部自动生成完成！")
        print("\n📋 使用说明：")
        print("1. 已自动处理空间类型，geom字段使用Geometry类型")
        print("2. GraphQL Schema自动排除了包含geom字段的表")
        print("3. 如需包含这些表，请修改生成逻辑")

    except Exception as e:
        print(f"❌ 生成过程中发生错误: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)