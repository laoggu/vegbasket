#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成 gRPC Python 代码（版本锁定：grpcio-tools==1.76.0）
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROTO_DIR = ROOT / "proto"
OUT_DIR = ROOT / "grpc_generated"

OUT_DIR.mkdir(exist_ok=True)
for proto in PROTO_DIR.glob("*.proto"):
    subprocess.run([
        "python", "-m", "grpc_tools.protoc",
        f"--proto_path={PROTO_DIR}",
        f"--python_out={OUT_DIR}",
        f"--grpc_python_out={OUT_DIR}",
        proto.name,
    ], check=True)
    print(f"✅ {proto.name} → grpc_generated")