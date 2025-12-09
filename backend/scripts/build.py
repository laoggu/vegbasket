#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一键构建单文件 exe（版本锁定）
依赖：PyInstaller + 锁定的 requirements.txt
"""
import os
import sys
import subprocess
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT / "main.py"
PROTO = ROOT / "proto"
DIST = ROOT / "dist"
EXE_NAME = "test-system-backend"

def build():
    # 1. 确保依赖已装
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", ROOT / "requirements.txt"], check=True)
    subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"], check=True)

    # 2. 清理旧构建
    for item in ("build", "dist", f"{EXE_NAME}.spec"):
        path = ROOT / item
        if path.exists():
            shutil.rmtree(path) if path.is_dir() else path.unlink()

    # 3. 构建命令（版本锁定）
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        f"--name={EXE_NAME}",
        f"--add-data={PROTO}{os.pathsep}proto",
        "--hidden-import=grpcio",
        "--hidden-import=sqlalchemy",
        "--hidden-import=pymysql",
        "--hidden-import=ariadne",
        "--hidden-import=graphql_api",
        "--hidden-import=models.auto_models",
        "--clean",
        str(MAIN),
    ]
    subprocess.run(cmd, check=True)
    size = (DIST / f"{EXE_NAME}.exe").stat().st_size // 1024 / 1024
    print(f"✅ 构建完成！大小：{size:.1f} MB → {DIST / EXE_NAME}.exe")

if __name__ == "__main__":
    build()